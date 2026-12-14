import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
from math import pi
sr=48000
rng=np.random.default_rng(493)
m=np.zeros((sr*14,2),float)
def hz(n):return 440*2**((n-69)/12)
def mix(s,x,p=0):
    n=round(s*sr)
    x=x[:len(m)-n]
    if n<0:x=x[-n:];n=0
    m[n:n+len(x)]+=np.column_stack((x*np.sqrt(1-p),x*np.sqrt(1+p)))
def time(d):return np.arange(round(d*sr))/sr
def env(t,a=.005,d=.27):return (1-np.exp(-t/a))*np.exp(-t/d)*np.minimum(1,(t[-1]-t)/.015)
def sn(t,f):return np.sin(2*pi*t*f)
def mallet(s,n,v=.26,p=0,d=.39):
    t=time(d*7)
    f=hz(n)
    wave=sn(t,f)+.12*sn(t,2.006*f)*np.exp(-t/.115)+.054*sn(t,f*3.982)*np.exp(-t/.07)+.041*sn(t,f*5.25)*np.exp(-t/.035)
    mix(s,wave*env(t,.0032,d)*v,p)
def bass(s,n,v=.3,d=.36):
    t=time(d*6)
    f=hz(n)
    x=sn(t,f)+.37*sn(t,f*2)+.16*sn(t,f*3)+.05*sn(t,f*4)
    mix(s,x*env(t,.015,d)*v)
def kick(s,v=.32):
    t=time(.58)
    x=np.sin(2*pi*(52*t+2.23*(1-np.exp(-t/.024))))
    mix(s,x*env(t,.002,.091)*v)
def noise(t,lo,hi):
    return sosfilt(butter(2,[lo,hi],btype='bandpass',fs=sr,output='sos'),rng.normal(size=len(t)))
def click(s,f=1046,v=.16,p=0):
    t=time(.09)
    x=noise(t,1400,5600)+sn(t,f)*.8+sn(t,2.02*f)*.4
    mix(s,x*env(t,.00048,.009)*v,p)
def air(s,d=.38,v=.12,p=0,lo=300,hi=6300):
    t=time(d)
    x=noise(t,lo,hi)
    mix(s,x*(np.sin(pi*t/d))**2*v,p)
def pad(s,ns,d,v=.033):
    t=time(d)
    y=np.sin(pi*t/d)**1.7*v
    for i,n in enumerate(ns):
        f=hz(n)
        mix(s+.007*i,y*(sn(t,f)+.3*sn(t,f*1.995)),(-1)**i*.51)
        mix(s+.007*i,y*(sn(t,f*1.003)+.2*sn(t,f*3.003))*.6,-(-1)**i*.6)
# soft precision, no stock or licensed track
for st,ns,d in [(0,[51,58,62,65],3.0),(2.69,[48,55,58,63,67],3.3),(5.38,[44,51,55,60,63],2.35),(6.74,[46,53,55,60,65],2.4),(8.57,[51,55,58,62,65],5.35)]:
    pad(st,ns,d,.043)
for s,n,v,d in [(0,39,.33,.4),(1.75,46,.16,.25),(2,39,.25,.33),(3,36,.32,.6),(4,43,.22,.42),(4.75,36,.26,.33),(5.25,43,.15,.27),(6,32,.34,.55),(7,34,.38,.69),(9,39,.38,.72),(10.5,46,.19,.34),(11,39,.3,.58)]:
    bass(s,n,v,d)
for s in [0,1.75,2,3,4,4.75,6,7,9,10.5,11]:kick(s,.29 if s%1==0 else .18)
for s,n,v,p,d in [(0.025,63,.21,0,.23),(.5,70,.19,-.3,.19),(1,74,.18,.24,.19),(1.5,79,.16,.06,.21),(2,77,.11,-.1,.24),(2.25,70,.095,-.22,.18),(3,67,.22,.1,.39),(3.25,75,.13,-.37,.23),(3.75,74,.14,.39,.29),(4,70,.12,.17,.3),(4.5,67,.12,-.12,.21),(4.75,63,.14,.1,.26),(5.25,58,.12,.22,.32),(6.01,63,.14,.16,.22),(7.01,65,.19,.14,.32),(7.51,70,.11,-.16,.22),(9.01,63,.21,0,.58),(9.45,70,.13,-.4,.21),(9.61,74,.1,-.21,.2),(9.77,75,.11,0,.24),(9.93,79,.13,.19,.26),(10.09,82,.13,.41,.41),(10.51,77,.09,-.14,.33),(11.01,67,.16,-.12,.78),(11.035,70,.1,.12,.68),(11.08,75,.14,.21,.69)]:
    mallet(s,n,v,p,d)
for i,s in enumerate([.52,1.02,1.52]):click(s,[725,895,1065][i],.19,i*.3-.3)
for i,s in enumerate([3.08,3.5,3.64,4.0,4.5,4.64,5.25,6.02,7.02,7.55,9.03,9.45,9.61,9.77,9.93,10.09]):click(s,1220+110*(i%4),.09 if s<9.4 else .062,(-1)**i*.2)
air(0,.36,.087,.1)
air(2.48,.65,.095,.39,410,4900);air(2.68,.5,.077,-.4,1400,9100)
air(3.06,.92,.029,-.24,1800,6400)
air(5.28,.78,.16,0,190,2100)
air(5.57,.48,.05,.21,650,6700)
air(6.7,.33,.056,-.4,700,4800)
air(8.51,.68,.14,0,340,2950)
air(8.69,.56,.06,.46,1600,5700)
# early room reflections plus sparse cross-delay tails
dry=m.copy()
for i,(ms,v) in enumerate([(19,.078),(37,.062),(61,.045),(89,.031),(127,.026),(250,.057),(375,.073),(500,.044),(750,.027)]):
    n=ms*48
    m[n:]+=dry[:-n,::(-1 if i%2==0 else 1)]*v
m[-24000:]*=np.linspace(1,0,24000)[:,None]
m=np.tanh(m*1.14)
m*=.855/np.max(abs(m))
write('score.wav',sr,(32767*m).astype('int16'))
