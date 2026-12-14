import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io.wavfile import write
sr=48000
rng=np.random.default_rng(8705)
length=16
dry=np.zeros((length*sr,2))
def t(d):return np.arange(int(sr*d))/sr
def hz(n):return 440*2**((n-69)/12)
def st(q):return np.sin(np.pi*2*q)
def put(start,mono,pan=0):
 n=int(start*sr);seg=dry[n:n+len(mono)]
 seg+=mono[:len(seg),None]*np.sqrt([.5-pan*.5,.5+pan*.5])
def noise(v,low,high):
 return sosfilt(butter(2,[low,high],btype='bandpass',fs=sr,output="sos"),rng.normal(size=v.size))
def key(at,m,amp=.13,pan=0,duration=1,bright=.5):
 x=t(4*duration)
 f=hz(m);dec=np.exp(-x/(duration*.48))
 y=2*np.pi*f*x
 body=.75*np.sin(y+bright*1.6*np.sin(2*y)*np.exp(-x/.058))+.25*np.sin(y*1.002)+.2*np.sin(2.004*y+.15)*np.exp(-7*x)
 ring=.35*np.sin(3.01*y)*np.exp(-x/.16)+.23*np.sin(5.06*y)*np.exp(-x/.08)+.12*np.sin(8.5*y)*np.exp(-x/.033)
 put(at,amp*(body+bright*ring)*dec*(1-np.exp(-900*x)),pan)
def bass(at,m,amp=.17,len=.61):
 x=t(len);y=2*np.pi*hz(m)*x
 put(at,amp*(np.sin(y+.23*np.sin(y))+.25*np.sin(2*y)+.20*np.sin(3*y))*(1-np.exp(-115*x))*np.minimum(1,(len-x)/.16)**2*np.exp(-.73*x))
def bed(at,notes,d=2.02,amp=.036):
 x=t(d)
 gate=(1-np.exp(-4*x))*(1-np.exp(-7*(d-x)))
 for i,m in enumerate(notes):
  for side in [-1,1]:
   phi=rng.random();f=hz(m)*2**(side*.004)
   put(at,amp*.67*gate*(st(f*x+phi)+.19*st(2*f*x+phi)),side*.65)
def thud(at,amp=.16):
 x=t(.46);put(at,amp*(st(53*x+1.95*(1-np.exp(-48*x)))+.44*st(110*x+.36*(1-np.exp(-44*x))))*np.exp(-14*x)*(1-np.exp(-800*x)))
def click(at,pan=0,amp=.04,p=1):
 x=t(.1)
 put(at,amp*((.65*st(1118*x*p)+.4*st(1767*x*p)+1.4*noise(x,700,6400))*np.exp(-x/.009)+.12*st(545*x*p)*np.exp(-x/.017))*(1-np.exp(-x*3800)),pan)
def paper(at,d=.34,amp=.034,side=.35):
 x=t(d);shape=np.sin(x/d*np.pi)**2
 for p in range(2):
  n=noise(x,325,5600); n2=noise(x,300,1400)
  m=(1+.17*st(x*64)+.08*st(x*143))
  put(at+p*.014,amp*shape*m*(n+.9*n2),side if p==0 else -.6*side)
def wind(at,d,amp=.037,pan=0):
 x=t(d);y=np.sin(x/d*np.pi)**2
 put(at,amp*y*(noise(x,90,1450)*2+noise(x,1170,4600)*.43),pan)
# Original 8-bar cue: bright felt / short bass, a pause on the ink wipe and a four-note return.
for at,notes,d,amp in [
 (0,[54,58,61,68],2.18,.028),(2,[54,58,61,63],2.32,.04),(4,[51,54,58,61],2.15,.033),
 (6,[49,56,61,65],2.03,.031),(8.06,[54,58,61],1.37,.018),(9.4,[51,58,63,66],2.84,.04),
 (12.01,[54,58,61,68,73],3.47,.041)]:
 bed(at,notes,d,amp)
for at,n,d in [(0,42,.86),(1.46,49,.36),(2,35,.63),(2.77,42,.36),(3.53,47,.33),(4,39,.66),(4.76,46,.38),(5.5,51,.42),(6,37,.66),(6.74,44,.5),(7.43,37,.36),(8.18,35,.84),(9.5,39,.97),(10.47,46,.54),(11.46,37,.71),(12.38,42,2.11)]:bass(at,n,.159,d)
for at in [0,1.48,2.02,2.76,3.5,4.02,4.77,5.51,6,6.75,7.45,8.19,9.51,10.48,11.47,12.39]:thud(at,.13 if at%1>.25 else .22)
for i,(at,n,v,d) in enumerate([
 (0,54,.17,1.15),(.05,61,.14,1.2),(.4,68,.17,1.04),(.71,70,.104,.62),(1.01,73,.145,.97),(1.48,65,.084,.71),
 (2.09,63,.112,.66),(2.26,66,.14,.65),(2.52,70,.13,1.2),(3.07,78,.073,.33),(3.24,75,.079,.33),(3.41,73,.106,.78),
 (4.02,63,.134,1.14),(4.26,66,.08,.98),(4.78,70,.12,.6),(5.12,75,.11,.53),(5.41,78,.11,.56),(5.80,80,.117,.7),
 (6.02,73,.154,1.1),(6.48,68,.11,.7),(6.78,65,.077,.65),(7.43,61,.082,.88),
 (8.23,54,.113,.67),(8.58,61,.075,.79),(9.52,63,.132,1),(9.68,66,.13,1),(9.86,70,.105,1),(10.04,78,.154,1.75),
 (11.47,68,.069,.67),(11.72,73,.069,.7),(12.36,54,.169,1.5),(12.45,61,.153,1.32),(12.58,68,.15,1.4),
 (12.83,70,.113,1.41),(13.04,78,.132,1.75),(13.57,73,.09,1.5)]):
 key(at,n,v,.33*np.sin(i*1.63),d,.51)
for i in range(5):
 click(.035+i*.093,(i-2)*.22,.044,1+i*.09)
 click(12.3+i*.093,(i-2)*.22,.044,1+i*.09)
for at in [1.47,2.52,3.52,4.5,5.52,6.49,7.46,8.52,10.04]:
 click(at,-.25,.063,1.1)
 click(at+.017,.19,.036,.92)
for i in range(3):
 click(3.09+i*.17,(-1)**i*.5,.11,1.4-i*.15)
 paper(4.61+i*.075,.24,.037,.5)
for at,d,v in [(.23,.19,.026),(1.92,.67,.038),(2.42,.23,.022),(5.34,.22,.044),(5.73,.23,.039),(7.24,.58,.049),(8.26,.19,.029),(9.47,.19,.028),(12.27,.31,.028)]:paper(at,d,v)
for at,d,v in [(1.48,.94,.041),(4.23,.89,.038),(7.1,.86,.042),(7.88,.43,.063),(9.13,.61,.051),(11.37,1.21,.068)]:wind(at,d,v)
# Subtle stereo chamber
x=t(1.25)
for k in range(2):
 impulse=noise(x,240,6000)*np.exp(-x/.229)*(x>.023)
 impulse=impulse/np.linalg.norm(impulse)
 dry[:,k]+=.144*fftconvolve(dry[:,k],impulse,'full')[:len(dry)]
dry[:960]*=np.linspace(0,1,960)[:,None];dry[-45000:]*=np.linspace(1,0,45000)[:,None]
dry=np.tanh(2*dry);dry*=.82/np.max(np.abs(dry))
write('score.wav',sr,(dry*32767).astype('int16'))
