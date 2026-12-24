import numpy as np,wave
SR=48000;DUR=47.4;N=int(SR*DUR);t=np.arange(N)/SR
bpm=100;beat=60/bpm;bar=4*beat
out=np.zeros((N,2))
rng=np.random.default_rng(7)
def lp(x,a):
    y=np.zeros_like(x);s=0.0
    for i in range(len(x)):s+=a*(x[i]-s);y[i]=s
    return y
def lpf(x,fc):  # fast one-pole via FFT approx
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X/= (1+ (f/fc)**4)**0.5;return np.fft.irfft(X,len(x))
def hpf(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*= 1/(1+(fc/np.maximum(f,1))**4)**0.5;return np.fft.irfft(X,len(x))
def add(sig,start,gain=1.0,pan=0.0):
    i=int(start*SR);j=min(N,i+len(sig))
    if i>=N:return
    s=sig[:j-i]*gain;out[i:j,0]+=s*(1-pan)**0.5*1.0;out[i:j,1]+=s*(1+pan)**0.5*1.0
def note(m):return 440*2**((m-69)/12)
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
roots=[45,41,48,43]
DROP=5.58
# pad (whole song, softer in intro)
for k in range(int(DUR/bar)+1):
    st=k*bar;c=chords[k%4];L=int(bar*SR)+SR//2;tt=np.arange(L)/SR
    p=np.zeros(L)
    for m in c+[c[0]+12]:
        for dt in (-0.12,0.12):
            f=note(m)*2**(dt/12);p+=2*((tt*f)%1)-1
    env=np.minimum(1,tt/0.6)*np.minimum(1,np.maximum(0,(L/SR-tt)/0.5))
    p=lpf(p*env,1400 if st<DROP else 2200)/10
    add(p,st,0.18 if st<DROP else 0.24,pan=0.0)
# pluck arp after drop
for k in range(int(DUR/(beat/2))):
    st=k*beat/2
    if st<DROP-0.01:continue
    c=chords[int(st/bar)%4];m=(c+[c[0]+12])[k%4]+12
    L=int(0.35*SR);tt=np.arange(L)/SR;f=note(m)
    s=(np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt))*np.exp(-tt*9)
    add(s,st,0.10,pan=0.4 if k%2 else -0.4)
# sub bass
for k in range(int(DUR/bar)+1):
    st=k*bar
    if st+bar<DROP:continue
    r=roots[k%4];f=note(r-12)
    for b in range(4):
        s0=st+b*beat
        if s0<DROP:continue
        L=int(beat*0.9*SR);tt=np.arange(L)/SR;s=np.tanh(1.5*np.sin(2*np.pi*f*tt))*np.minimum(1,tt/0.01)*np.exp(-tt*1.5)
        add(s,s0,0.22)
# drums
def kick():
    L=int(0.45*SR);tt=np.arange(L)/SR;f=45+120*np.exp(-tt*25);ph=2*np.pi*np.cumsum(f)/SR;return np.sin(ph)*np.exp(-tt*6)
def snare():
    L=int(0.25*SR);tt=np.arange(L)/SR;n=hpf(rng.standard_normal(L),1500)*np.exp(-tt*18);return n*0.6+np.sin(2*np.pi*190*tt)*np.exp(-tt*25)*0.5
def hat():
    L=int(0.06*SR);tt=np.arange(L)/SR;return hpf(rng.standard_normal(L),7000)*np.exp(-tt*60)
K,S,H=kick(),snare(),hat()
nb=int(DUR/beat)+1
for b in range(nb):
    st=b*beat
    if st<DROP-0.01 or st>43.45:continue
    add(K,st,0.55) if b%4 in (0,) or b%8==6 else None
    if b%4==2:add(K,st+beat*0.5,0.35)
    if b%4 in (1,3):add(S,st,0.30)
    for h in range(2):add(H,st+h*beat/2,0.10 if h else 0.06,pan=0.3)
# riser into drop
L=int(1.8*SR);tt=np.arange(L)/SR;r=hpf(rng.standard_normal(L),800)*(tt/1.8)**2
add(r,DROP-1.8,0.12)
# impact at drop and at endcard
for at in (DROP,43.45):
    L=int(1.5*SR);tt=np.arange(L)/SR;f=55*np.exp(-tt*0.5)+30;s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*2.5);add(s,at,0.5)
    add(lpf(rng.standard_normal(L)*np.exp(-tt*3),3000),at,0.15)
# outro: fade out at end
fade=np.ones(N);fs=int(46.0*SR);fade[fs:]=np.linspace(1,0,N-fs);out*=fade[:,None]
fi=np.minimum(1,t/1.0);out*=fi[:,None]
out/=np.abs(out).max()*1.12
w=wave.open('music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((out*32767).astype(np.int16).tobytes());w.close();print('ok')
