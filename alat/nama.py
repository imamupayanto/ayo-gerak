"""Membuat rekaman panggilan nama untuk Gembul.
Pakai: tambahkan nama di alat/nama.txt, lalu dari folder utama jalankan
  pip install supertonic praat-parselmouth soundfile
  python3 alat/nama.py
Nama yang sudah punya rekaman di alat/.cache dilewati. Butuh ffmpeg.
Nama anak tidak perlu ditulis lengkap: cukup nama panggilan."""
import os, re, sys, json, subprocess, collections, numpy as np, soundfile as sf, parselmouth as pm
from parselmouth.praat import call
SR=44100; HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','suara','nama'); CACHE=os.path.join(HERE,'.cache')
# suara: gaya, forman, nada tengah Hz, pelebaran nada
VO={1:("F2",1.16,325,1.4),2:("F2",1.05,275,1.35),3:("F4",1.2,335,1.3),4:("M1",1.12,200,1.45)}
# ejaan bunyi untuk nama yang tulisannya beda dari pengucapannya
BUNYI=dict(xavier="Savier",queen="Kuin",queensha="Kuinsa",qiana="Kiana",zayn="Zein",khanza="Hanza",khansa="Hansa",khaira="Haira",khalid="Halid",khalisa="Halisa",khadijah="Hadijah",chika="Cika",icha="Ica",michelle="Misel",grace="Greis",celine="Selin",jasmine="Yasmin",yasmine="Yasmin",kenzie="Kenzi",kaesang="Kaesang",dzaki="Zaki",hafidz="Hafiz",nadhif="Nadif",ghani="Gani",mecca="Meka",lovely="Lafli",joshua="Yosua",jonathan="Yonatan",ryan="Rayen",brian="Brayen",bryan="Brayen",rizky="Rizki",freya="Freya",fathan="Fatan",athar="Atar",athaya="Ataya",sheila="Syeila",shaka="Syaka",shakila="Syakila",shanum="Syanum",shazia="Syazia",shafa="Syafa",alesha="Alesya",asha="Asya",aisha="Aisya",keisha="Keisya",danish="Danis",luthfi="Lutfi",ramadhan="Ramadan",yudha="Yuda",callista="Kalista",calista="Kalista",clara="Klara",oscar="Oskar",ikhsan="Ihsan",hannah="Hana",zidane="Zidan")
kunci=lambda s:re.sub(r'[^a-z]','',s.lower())
def trim(w):
    i=np.where(np.abs(w)>.012)[0]; return w[max(0,i[0]-1200):i[-1]+2600] if len(i) else w
def hidup(w):
    p=pm.Sound(w.astype(np.float64),SR).to_pitch(.01,75,600).selected_array['frequency'];v=p[p>0]
    if len(v)<8:return 0
    s=12*np.log2(v/np.median(v));return s[np.abs(s)<11].std()
def olah(c,f,hz,r):
    for w in sorted(c,key=hidup,reverse=True):
        try:
            z=np.zeros(2000,np.float32);o=call(pm.Sound(np.concatenate([z,w,z]).astype(np.float64),SR),"Change gender",75,600,f,hz,r,1.0).values[0].astype(np.float32)
            if np.isfinite(o).all() and np.abs(o).max()>.02:return trim(o)
        except Exception:pass
    return c[0]
def pulih():
    # isi cache dari rekaman yang sudah ada di suara/nama, supaya hanya nama baru yang dibuat
    f=f"{OUT}/daftar.json"
    if not os.path.exists(f):return
    for n,d in json.load(open(f)).items():
        os.makedirs(f"{CACHE}/{n}",exist_ok=True)
        for h in sorted({k[0] for k in d if not os.path.exists(f"{CACHE}/{n}/{k}.wav")}):
            subprocess.run(["ffmpeg","-v","error","-y","-i",f"{OUT}/{n}-{h}.mp3","-ar",str(SR),"/tmp/_p.wav"],check=True);w=sf.read("/tmp/_p.wav",dtype="float32")[0]
            for k,(a,b) in d.items():
                if k[0]==h and not os.path.exists(f"{CACHE}/{n}/{k}.wav"):sf.write(f"{CACHE}/{n}/{k}.wav",w[int(a*SR):int((a+b)*SR)],SR)
def main(voices):
    names=list(dict.fromkeys(kunci(n) for n in open(os.path.join(HERE,'nama.txt')).read().split())); t=None
    for n in voices:
        v,f,hz,r=VO[n];os.makedirs(f"{CACHE}/{n}",exist_ok=True)
        for k in names:
            p=f"{CACHE}/{n}/{k}.wav"
            if os.path.exists(p):continue
            if t is None:
                from supertonic import TTS;t=TTS(auto_download=True)
            st=t.get_voice_style(voice_name=v);x=BUNYI.get(k,k.capitalize())+"!"
            c=[trim(np.asarray(t.synthesize(x,voice_style=st,lang="id",speed=.92)[0]).squeeze().astype(np.float32)) for _ in range(3)]
            c=[w for w in c if .2<len(w)/SR<1.8] or c
            w=olah(c,f,hz,r);w=w*(.14/np.sqrt(np.mean(w[np.abs(w)>.02]**2)));sf.write(p,np.tanh(w*1.05)*.95,SR)
        print("suara",n,"selesai",flush=True)
def kemas():
    names=sorted(dict.fromkeys(kunci(n) for n in open(os.path.join(HERE,'nama.txt')).read().split()));os.makedirs(OUT,exist_ok=True);idx={}
    g=collections.defaultdict(list);[g[k[0]].append(k) for k in names]
    for n in VO:
        idx[n]={}
        for h,ks in g.items():
            buf=[];pos=0
            for k in ks:
                w=sf.read(f"{CACHE}/{n}/{k}.wav",dtype="float32")[0];z=np.zeros(int(.3*SR),np.float32);idx[n][k]=[round(pos/SR,2),round(len(w)/SR,2)];buf+=[w,z];pos+=len(w)+len(z)
            sf.write("/tmp/_n.wav",np.concatenate(buf),SR);subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/_n.wav","-ac","1","-b:a","64k",f"{OUT}/{n}-{h}.mp3"],check=True)
    json.dump(idx,open(f"{OUT}/daftar.json","w"),separators=(",",":"));print(len(names),"nama dikemas")
if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]!="kemas":main([int(a) for a in sys.argv[1:]])
    elif len(sys.argv)>1:kemas()
    else:pulih();main(list(VO));kemas()
