"""يجمع ملفات d/ في حزم قليلة g/ : أقل طلبات، وفتح أسرع"""
import json,os,hashlib,shutil
M=json.load(open('manifest.json'));shutil.rmtree('g',ignore_errors=True);os.makedirs('g')
T1=['w0','w1','w3','g0','g1','g2','ros','mA','mB','mC','mG'];E=['core.bin']+[f'p_{p}{x}' for p in('hero','red','white','old','bare','abaya') for x in('.bin','.webp','_n.webp')]
E+=[k+x+'.webp' for k in T1 for x in('','_n','_e')]+[k+'.webp' for k in 'sett sett_n asph asph_n pave pave_n conc conc_n grass grass_n sky0 sky1 sky2 mh skh veg palm2 leaf grain dCloth gia gib gic p_vend'.split()]
E+=['basis.wasm','stc.webp','w0_t.webp','w1_t.webp','w3_t.webp','g0_t.webp']+[f'k0{x}.ktx2' for x in('','_n','_e','_o')]
KX=lambda L:[q for k in L for q in(([k[:-5]+'.ktx2'] if k[:-5]+'.ktx2' in M else [k])+([k[:-5]+'_o.ktx2'] if k.endswith('.webp') and k[:-5]+'_o.ktx2' in M else []))]
E+=['hSett.webp','hPave.webp','hConc.webp','hCoral.webp'];E+=['dCoral.webp','dPlas.webp','dWood.webp'];E=KX(E)
L='lm_cafe.bin p_boy.bin p_boy.webp p_boy_n.webp p_sred.bin p_sbare.bin p_girl.bin p_girl.webp p_girl_n.webp lm_qazzaz.bin lm_bugshan.bin lm_kiosk.bin | p_swhite.bin p_sold.bin cat.bin cat0.webp cat1.webp cat2.webp cat3.webp p_scasual.bin p_casual.bin p_casual.webp p_casual_n.webp mP* mQ* mK* mS* | lm_souq.bin lm_gate.bin lm_mahmal.bin lm_balad.bin lm_queen.bin | lm_ittihad.bin lm_bay.bin lm_juffali.bin lm_falah.bin p_work.bin p_work.webp p_work_n.webp mO* mH* mJ* queen* | p_niqab.bin p_niqab.webp p_niqab_n.webp lm_museum.bin lm_ncb.bin lm_garage.bin lm_corniche.bin p_taupe.bin p_taupe.webp p_taupe_n.webp p_hood.bin p_hood.webp p_hood_n.webp | lm_era.bin p_ihram.bin p_ihram.webp p_ihram_n.webp'
G=[]
for g in L.split('|'):
    r=[]
    for w in g.split():r+=[w[:-1]+x+'.webp' for x in('','_n','_e')] if w[-1]=='*' else [w]
    G.append(KX(r))
var=lambda k:'s/'+k in M
P={};com=[k for k in E if not var(k)];tot=sum(M[k][0] for k in com);n=4;b=[[] for _ in range(n)];z=[0]*n
for k in sorted(com,key=lambda k:-M[k][0]):i=z.index(min(z));b[i].append(k);z[i]+=M[k][0]
for i in range(n):P[f'e{i}']=b[i]
ev=[k for k in E if var(k)];kx=[k for k in ev if k.endswith('.ktx2')];pw=[k for k in ev if k not in kx];P['eb']=pw;P['es']=['s/'+k for k in pw];P['ek']=['s/'+k for k in kx];P['u0']=kx[::2];P['u1']=kx[1::2]
for i,g in enumerate(G):P[f'l{i}']=[k for k in g if not var(k)]
lv=[k for g in G for k in g if var(k)];P['lb']=lv;P['ls']=['s/'+k for k in lv]
P['fb']=['f/'+k for k in sorted(os.listdir('d/f'))];P['rooms']=['lm_rooms.bin'];P['q0']=['lm_qin.bin'];P['h1']=['p_essam.bin'];hw=['p_essam.webp','p_essam_n.webp'];P['hb']=hw;P['hs']=['s/'+k for k in hw];P['h2']=['p_guard.bin'];gw=['p_guard.webp','p_guard_n.webp'];P['gb']=gw;P['gs']=['s/'+k for k in gw];P['n0']=['lm_nasif.bin'];P['c0']=['lm_corn.bin'];P['m0']=['lm_mall.bin'];P['z0']=['lm_zaman.bin']+[f'p_z{k}.bin' for k in('saq','ham','shk','sab','drv')];zw=[f'p_z{k}{x}.webp' for k in('saq','ham','shk','sab','drv') for x in('','_n')]+['p_zizr.webp'];P['zb']=zw;P['zs']=['s/'+k for k in zw];P['snd']=['amb.mp3','vo.mp3'];P['j0']=['ges.bin'];F={};K={}
for p,ks in P.items():
    o=8;buf=[b'BALADPK1']
    for k in ks:x=open('d/'+k,'rb').read();F[k]=[p,o,len(x)];o+=len(x);buf.append(x)
    x=b''.join(buf);open(f'g/{p}.bin','wb').write(x);K[p]=[len(x),hashlib.md5(x).hexdigest()[:6]];print(p,len(ks),round(len(x)/1e6,2))
json.dump(dict(K=K,F=F),open('bundle.json','w'),separators=(',',':'));print('early desk',sum(K[k][0] for k in('e0','e1','e2','e3','eb','ek'))/1e6,'mob',sum(K[k][0] for k in('e0','e1','e2','e3','es','ek'))/1e6,'all',sum(v[0] for v in K.values())/1e6)
