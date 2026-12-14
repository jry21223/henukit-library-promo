import numpy as np
from scipy import signal as sig
from scipy.io.wavfile import write
sr=48000
out=np.zeros((11*sr,2))
rng=np.random.default_rng(99311)
tau=2*np.pi
def put(start,arr,pan=0):
 b=int(start*sr);e=min(len(out),b+len(arr))
 db=np.array([np.sqrt(1-pan),np.sqrt(1+pan)])
 out[b:e]+=arr[:e-b,None]*db[None,:]
def f(key):return 440*2**((key-69)/12)
def axis(s):return np.arange(int(sr*s))/sr
def sweep(at,dur,v,pt=0,low=False):
 t=axis(dur)
 x=sig.sosfilt(sig.butter(2,[120,730] if low else [850,3800],btype='bandpass',fs=sr,output='sos'),rng.normal(size=len(t)))
 env=np.sin(np.pi*t/dur)**3
 x*=v*env/np.std(x)
 put(at,x,pt)
def key(at,k,v,p=.0,d=.55,base=False):
 t=axis(d*5);fq=f(k);env=np.exp(-t/d)*(1-np.exp(-t/.0045));env[-240:]*=np.linspace(1,0,240)
 ph=tau*(fq*t+.012*(1-np.exp(-65*t)))
 y=np.sin(ph)+.255*np.sin(ph*2.001)*np.exp(-1.5*t/d)+.145*np.sin(ph*3.004)*np.exp(-2.5*t/d)+.052*np.sin(ph*5.016)*np.exp(-7*t/d)
 if not base:y+=.24*np.sin(ph*1.0027)
 put(at,v*env*y,p)
def felt(at,vol=1,pan=0):
 t=axis(.09);x=sig.sosfilt(sig.butter(2,[710,7100],btype='bandpass',fs=sr,output='sos'),rng.normal(size=len(t)))
 env=np.exp(-t/.008)*(1-np.exp(-t/.0008))
 y=.13*x+.15*np.sin(tau*1220*t)+.18*np.sin(tau*480*t)
 put(at,vol*env*y,pan)
def kick(at,v):
 t=axis(.5)
 y=np.sin(tau*(55*t+3*(1-np.exp(-49*t))))*np.exp(-t/.111)*(1-np.exp(-t*680))
 put(at,y*v)
def cloud(at,chord,dur,vol=.022):
 t=axis(dur)
 env=np.sin(np.pi*t/dur)**1.55
 for i,k in enumerate(chord):
  for j in [-1,1]:
   pitch=f(k)*2**((2.3*j)/1200)
   x=np.sin(tau*pitch*t+.03*np.sin(tau*t*1.8)+i*.3)
   put(at,x*env*vol,j*.6)
cloud(.02,[50,57,61,66],3.10)
cloud(1.78,[47,54,62,69],2.47)
cloud(3.23,[43,50,59,66],2.11)
cloud(5.20,[45,52,59,64],2.32,.032)
cloud(7.18,[50,57,61,66,76],3.55,.032)
for at,k in [(0,38),(2,35),(4,43),(5.39,33),(7.27,38)]:
 key(at,k,.18,0,.56,True);kick(at,.245);key(at,k+12,.068,0,.65)
for i,k in enumerate([69,73,76,81]):
 at=.295+i*.25;p=[.15,-.40,.4,-.2][i]
 key(at,k,.085,p,.32);felt(at,.46,p)
for at in [0,.79,1.285,2.055,2.34,3.11,4.24,4.7,5.475,5.56,5.635,5.72,7.48]:
 felt(at,.32)
for a,k,v,p,d in [(1.54,76,.043,0,.28),(2.01,62,.103,-.1,.54),(2.265,69,.06,.15,.5),(2.51,73,.073,-.1,.45),(2.775,78,.08,-.2,.39),(3.055,81,.053,.16,.43),(3.3,78,.037,0,.32),(4.025,71,.081,0,.56),(4.72,78,.06,.15,.42),(5.39,64,.1,-.25,.48),(5.46,69,.083,.16,.45),(5.53,71,.071,-.12,.5),(5.60,76,.063,.23,.53),(6.27,73,.057,.18,.21),(6.52,71,.054,-.21,.31),(6.77,69,.053,0,.22),(7.28,62,.091,-.04,.84),(7.38,69,.088,.20,.77),(7.49,76,.076,-.25,.85),(7.75,78,.092,.17,.72),(8.25,81,.045,0,.64)]:key(a,k,v,p,d)
for a,d,v,p in [(0,.18,.025,-.2),(1.58,.52,.018,.14),(2.04,.38,.016,-.19),(3.63,.65,.021,0),(4.27,.47,.012,0),(5.10,.57,.027,0),(7.05,.46,.023,0)]:
 sweep(a,d,v*.38,p);sweep(a,d,v,-p,True)
for a in [1.8,2.20,3.90,4.06]:sweep(a,.09,.018,.12)
dry=out.copy()
for i,d in enumerate([.075,.122,.173,.273,.381,.533,.765]):
 n=int(sr*d)
 out[n:]+=dry[:-n,::-1 if i%2 else 1]*.11*np.exp(-d*2)
out[-sr:]*=np.linspace(1,0,sr)[:,None]**2
out=np.tanh(1.75*out);out/=max(np.max(abs(out))/.85,1)
write('score.wav',sr,np.round(out*32767).astype('int16'))
