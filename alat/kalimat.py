"""Menambah atau mengganti kalimat Gembul di kedua suara.
Pakai, dari folder utama repo (butuh ffmpeg):
  pip install supertonic praat-parselmouth soundfile
  1. Tambah/ubah baris di alat/kalimat.json: "kunci": [kelompok, "teks"]
     kelompok 0 = inti, 1 = dengar/lompat/patung/misi/makan, 2 = huruf/pilih/sikat, 3 dan seterusnya bebas
  2. python3 alat/kalimat.py kunci1 kunci2   (hanya kunci itu yang dibuat ulang)
Skrip mengambil rekaman lama dari suara/*.mp3, membuat yang diminta, mengemas ulang,
lalu memperbarui VOICE di index.html. Naikkan angka ?v= di index.html sesudahnya.

Bunyi E: mesin sering salah. Taling (merah) bisa dipaksa dengan "é". Pepet di awal kata
(elang, enam, empat) tidak bisa: tulis "Selang!", "Senam!", "Sempat!" lalu potong S-nya.
Beri awalan "~" pada teks untuk pemotongan itu, misalnya "~Selang!"."""
import os,re,sys,json,subprocess,numpy as np,soundfile as sf,parselmouth as pm
from nama import SR,HERE,VO,trim,hidup,olah
ROOT=os.path.join(HERE,'..');HTML=f"{ROOT}/index.html";Z=lambda d:np.zeros(int(d*SR),np.float32)
def potong(w):
    p=pm.Sound(w.astype(np.float64),SR).to_pitch(.005,75,600);x=[q for q in p.xs() if p.get_value_at_time(q)>0]
    for a in x:
        if sum(1 for q in x if a<=q<a+.06)>=10:break
    w=w[int((a+.004)*SR):].copy();n=int(.012*SR);w[:n]*=np.linspace(0,1,n);return w
def main(keys):
    K=json.load(open(f"{HERE}/kalimat.json"));html=open(HTML).read();V=json.loads(re.search(r'const VOICE=(.*?);\n',html).group(1));t=None;baru={}
    for n,(v,f,hz,r) in VO.items():
        src={};klip={}
        for k,(a,b,g) in V[str(n)].items():
            if g not in src:
                subprocess.run(["ffmpeg","-v","error","-y","-i",f"{ROOT}/suara/{n}-{g}.mp3","-ar",str(SR),"/tmp/_k.wav"],check=True);src[g]=sf.read("/tmp/_k.wav",dtype="float32")[0]
            klip[k]=src[g][int(a*SR):int((a+b)*SR)]
        for k in keys:
            if t is None:
                from supertonic import TTS;t=TTS(auto_download=True)
            st=t.get_voice_style(voice_name=v);P=[]
            for q in re.findall(r'[^.!?]+[.!?]',K[k][1]):
                q=q.strip();cut=q[0]=="~";c=[trim(np.asarray(t.synthesize(q.lstrip("~"),voice_style=st,lang="id",speed=.95)[0]).squeeze().astype(np.float32)) for _ in range(3)]
                w=olah([potong(w) if cut else w for w in c],f,hz,r);P+=[w*(.14/np.sqrt(np.mean(w[np.abs(w)>.02]**2))),Z(.13)]
            klip[k]=np.tanh(np.concatenate(P[:-1])*1.05)*.95;print(n,k,flush=True)
        baru[str(n)]=kemas(n,{k:klip[k] for k in K if k in klip},K)
    tulis(html,baru)
def kemas(n,klip,K):
    m={}
    for g in sorted({K[k][0] for k in klip}):
        B=[];pos=0
        for k,w in klip.items():
            if K[k][0]!=g:continue
            m[k]=[round(pos/SR,3),round(len(w)/SR,3),g];B+=[w,Z(.35)];pos+=len(w)+int(.35*SR)
        sf.write("/tmp/_s.wav",np.concatenate(B),SR);subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/_s.wav","-ac","1","-b:a","64k",f"{ROOT}/suara/{n}-{g}.mp3"],check=True)
    return m
def tulis(html,baru):
    open(HTML,'w').write(re.sub(r'const VOICE=.*?;\n',lambda _:'const VOICE='+json.dumps(baru,separators=(",",":"))+';\n',html,count=1))
if __name__=="__main__":main(sys.argv[1:])
