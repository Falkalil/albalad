import sys;from say import *
import json,subprocess
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
from fractions import Fraction
rg=np.random.default_rng(7)
def pit(a,k):f=Fraction(1/k).limit_denominator(60);return resample_poly(a,f.numerator,f.denominator)
def flt(a,t,f,o=2):return sosfilt(butter(o,f,t,fs=SR,output='sos'),a)
def trim(a):
    e=np.convolve(abs(a),np.ones(300)/300,'same');i=np.where(e>.012)[0];a=a[max(0,i[0]-300):i[-1]+700].copy();n=200;a[:n]*=np.linspace(0,1,n);a[-600:]*=np.linspace(1,0,600);return a/np.sqrt((a**2).mean())*.13
# صوت: (الراوي، الدرجة، السرعة)
G=dict(
 shop=[('miro',1.12,1.05,'يا هَلا والله، تْفَضَّل يا غالي.'),('miro',1.0,1.0,'حَيَّاك الله، المَحَلّ مَحَلَّك.'),('miro',1.22,1.1,'قَرِّب، قَرِّب! البِضاعَة وَصَلَت اليوم.'),('miro',.94,1.0,'عود وبُخور، شُمّ الرّيحَة واحْكُم.'),('miro',1.18,1.1,'تَعال ذوق التَّمْر، سُكَّري طازَج.'),('miro',1.06,1.05,'ما نِخْتَلِف على السِّعر، تْفَضَّل.'),('miro',1.25,1.12,'بَليلَة حارَّة! بَليلَة بالخَلّ والكَمّون!'),('miro',.97,1.05,'أَقْمِشَة أَصْلِيَّة، شوف بنَفْسَك.')],
 talk=[('miro',1.1,1.1,'وَالله ما شُفْتَك من زَمان، كيف الأَهْل؟'),('miro',.95,1.05,'الحَمْدُ لله، كُلُّهُم بخير.'),('miro',1.2,1.12,'خَلّينا نَمُرّ على سوق العَلَوي أَوَّل.'),('miro',1.03,1.1,'هَذا البَيت عُمرُه أَكْثَر من مِئَة سَنَة.'),('dii',1.0,1.08,'شوفي الرّواشين، ما شاء الله!'),('dii',1.07,1.1,'تَعالي نِشْتَري بُخور من هِنا.'),('dii',.95,1.05,'كَم سِعْر هَذا لَو سَمَحْت؟'),('dii',1.04,1.1,'لا تِبْعِد يا وَلَدي، خَلّيك جَنْبي.'),('miro',.9,1.0,'أَيّام زَمان كانَت الحارَة كُلَّها بَيت واحِد.'),('miro',1.15,1.12,'المَغْرِب قَرَّب، يَلّا نِلْحَق.')],
 cafe=[('miro',1.12,1.02,'يا وَلَد، جَمْرَة الله يِعافيك.'),('miro',1.0,1.05,'واحِد شاي مُنَعْنَع لَو سَمَحْت.'),('miro',1.2,1.1,'أَبْشِر، جايَّك حالًا.'),('miro',.92,1.0,'والله الجَو اليوم حِلو على البَحَر.'),('miro',1.06,1.1,'مين بيلعَب بَلُوت؟ ناقِصْنا واحِد.'),('miro',.97,1.05,'صُبّ لِنا الشاي يا عَمّ.'),('miro',1.16,1.12,'شُفْت المُباراة أَمْس؟')],
 kid=[('dii',1.36,.92,'هاتْها! هاتْها هِنا!'),('dii',1.45,.95,'شوت! شوت!'),('dii',1.30,.9,'قول! قول! قول!'),('dii',1.42,.95,'دَوري، دَوري أَنا!'),('dii',1.34,.9,'اِلْحَقْني إذا تِقْدَر!'),('dii',1.48,.95,'مَسَكْتَك! مَسَكْتَك!'),('dii',1.38,.92,'بابا، أَبْغى آيسْكريم.'),('dii',1.33,.95,'لا لا، هَذي مو قول!'),('dii',1.44,.9,'اِسْتَنّوني!'),('dii',1.40,.95,'يا عَمّ، رَجِّع لِنا الكورَة!')],
 hi=[('miro',1.1,1.05,'وَعَلَيكُم السَّلام ورَحْمَة الله.'),('miro',.95,1.0,'يا هَلا فيك، آمِرْني.'),('dii',1.0,1.05,'وَعَلَيكُم السَّلام، أَهْلًا.'),('dii',1.4,.95,'هَلا يا عَمّ!')])
S={k:[trim(pit(say(v,t,sp*1.0/p if p>1.25 else sp),p)) for v,p,sp,t in L] for k,L in G.items()}
out=[];D={};pos=0;gap=np.zeros(int(.08*SR))
def put(name,a):
    global pos;D.setdefault(name,[]).append([round(pos/SR,3),round(len(a)/SR,3)]);out.extend([a,gap]);pos+=len(a)+len(gap)
for k,L in S.items():
    for a in L:put(k,a)
voc=np.concatenate(out)
# غرفة صدى الأزقة
ir=rg.normal(0,1,int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR/.20);ir=flt(ir,'lowpass',3200);ir/=np.sqrt((ir**2).sum())
def bed(src,sec,n,lo,g=1.):
    N=int(sec*SR);x=np.zeros(N)
    for i in range(n):
        v=src[rg.integers(len(src))];v=pit(v,rg.uniform(.88,1.14));o=rg.integers(N);d=rg.uniform(.18,1.)**1.6;ix=(o+np.arange(len(v)))%N;x[ix]+=flt(v,'lowpass',900+lo*d)*d
    w=np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(ir,N),N);x=x*.55+w*.75;return x/np.sqrt((x**2).mean())*.10*g
out=[];pos=0;B={};D0=D;D={}
put('bab',bed(S['talk']+S['shop']+S['cafe'],22,95,2600));put('kids',bed(S['kid'],14,24,4200,.8));put('cafe',bed([a for a in S['cafe']+S['talk'][:4]],14,22,3400,.8))
def loopf(N):   # ضجيج دائري
    return lambda f:np.fft.irfft(np.fft.rfft(rg.normal(0,1,N))*f(np.fft.rfftfreq(N,1/SR)+1e-3),N)
N=int(18*SR);nz=loopf(N);t=np.arange(N)/N*2*np.pi;br=nz(lambda f:1/np.sqrt(1+(f/180)**2)*(f>30));hs=nz(lambda f:(f/900)/(1+(f/900)**2)*np.exp(-f/5200));mid=nz(lambda f:np.exp(-((np.log(f/420))**2)/.5))
def env(ph,k,p):x=((k*t+ph)/(2*np.pi))%1;return np.clip(x/.35,0,1)**1.5*np.where(x<.35,1,np.exp(-(x-.35)/p))
e1,e2,e3=env(0,3,.22),env(2.2,2,.30),env(4,5,.15);n_=lambda a:a/a.std();sea=n_(br)*(.35+.65*e1+.4*e2)+n_(mid)*(.25*e1+.2*e2+.15*e3)+n_(hs)*(.9*np.roll(e1,int(.25*SR))**1.6+.6*np.roll(e2,int(.3*SR))**1.6+.3*e3)*.8;put('sea',sea/sea.std()*.12)
# قرقرة الشيشة
N=int(3.0*SR);x=np.zeros(N);T=.25
while T<2.45:
    f=rg.uniform(150,330);L=int(rg.uniform(.03,.065)*SR);q=np.arange(L)/SR;v=np.sin(2*np.pi*(f*q+f*3.2*q*q))*np.exp(-q*55)*np.minimum(1,q*900)*rg.uniform(.5,1);i=int(T*SR);x[i:i+L]+=v[:max(0,N-i)];T+=rg.uniform(.022,.055)
x+=flt(rg.normal(0,1,N),'bandpass',[400,1500])*.03*np.clip(np.sin(np.linspace(0,np.pi,N))*1.5,0,1);put('bub',flt(x,'lowpass',1800)/abs(x).max()*.5)
def clink():
    q=np.arange(int(.35*SR))/SR;return sum(np.sin(2*np.pi*f*q)*np.exp(-q*d)*a for f,d,a in((rg.uniform(3100,3500),26,.5),(rg.uniform(5200,5800),38,.35),(rg.uniform(7600,8300),55,.2)))*.22
put('clink',clink());a=np.zeros(int(.5*SR));c=clink();a[:len(c)]+=c;c=clink();a[int(.14*SR):int(.14*SR)+len(c)]+=c*.7;put('clink',a)
# ركلة الكرة
q=np.arange(int(.22*SR))/SR;k=np.sin(2*np.pi*(95*q-90*q*q))*np.exp(-q*22)+flt(rg.normal(0,1,len(q)),'bandpass',[300,1600])*np.exp(-q*60)*.5;put('kick',k/abs(k).max()*.6)
# نورس
for f0,n in((1250,4),(1050,3)):
    y=[]
    for i in range(n):
        L=rg.uniform(.28,.42);q=np.arange(int(L*SR))/SR;u=q/L;f=f0*(1+.38*np.sin(np.pi*u**.7))*(1+.012*np.sin(2*np.pi*38*q));p=2*np.pi*np.cumsum(f)/SR;y+=[(np.sin(p)+.6*np.sin(2*p)+.45*np.sin(3*p)+.2*np.sin(4*p))*np.sin(np.pi*u)**.7*(.75+.25*np.sin(2*np.pi*52*q)),np.zeros(int(rg.uniform(.05,.12)*SR))]
    y=np.concatenate(y);put('gull',flt(y,'bandpass',[700,6000])/abs(y).max()*.3)
# مدينة بعيدة وليل
N=int(12*SR);nz=loopf(N);t=np.arange(N)/N*2*np.pi;h=n_(nz(lambda f:1/(1+(f/110)**2)*(f>28)))*(1+.25*np.sin(2*t))+n_(nz(lambda f:np.exp(-((np.log(f/600))**2)/.6)))*.12*(1+.5*np.sin(3*t+1));put('city',h/h.std()*.09)
q=np.arange(N)/SR;cr=np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*31*q)>0)*(np.sin(2*np.pi*q*1.0)>.1)+.6*np.sin(2*np.pi*3850*q)*(np.sin(2*np.pi*27*q)>0)*(np.sin(2*np.pi*q*.75+1)>.2);put('cric',flt(cr,'bandpass',[3000,5200])*.05)
# خطوات على الحجر بنعال جلدية
for i in range(5):
    q=np.arange(int(.20*SR))/SR;s=flt(rg.normal(0,1,len(q)),'bandpass',[180,900])*np.exp(-q*46)*1.2+flt(rg.normal(0,1,len(q)),'bandpass',[1400,4600])*np.exp(-q*95)*.7+np.roll(flt(rg.normal(0,1,len(q)),'bandpass',[900,3800])*np.exp(-q*42),int(.055*SR))*.22+np.sin(2*np.pi*rg.uniform(70,95)*q)*np.exp(-q*38)*.5;s[:40]*=np.linspace(0,1,40);put('step',s/abs(s).max()*.4)
amb=np.concatenate(out);import soundfile as sf
for n,a,br_ in(('vo',voc,'48k'),('amb',amb,'64k')):
    sf.write(f'{n}.wav',np.clip(a,-1,1),SR);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{n}.wav','-ac','1','-b:a',br_,f'/home/claude/work/b5/t/{n}.mp3'])
json.dump(dict(vo=D0,amb=D),open('snd.json','w'));print(len(voc)/SR,len(amb)/SR,{k:len(v) for k,v in {**D0,**D}.items()})
