import fs from 'fs';import {MeshoptSimplifier as S} from '/tmp/npmx/meshoptimizer-1.3.0/package/meshopt_simplifier.js';await S.ready;
const D='/home/claude/work/b6/t/';for(const f of fs.readdirSync(D).filter(f=>/^p_ihram\.json$/.test(f))){const d=JSON.parse(fs.readFileSync(D+f)),u8=k=>Buffer.from(d[k],'base64'),u16=k=>{const b=u8(k);return new Uint16Array(b.buffer.slice(b.byteOffset,b.byteOffset+b.length))};
 const q=u16('pos'),ix=u16('idx'),uv=u16('uv'),v=d.v,rv=d.rv||0,N=v+rv,P=new Float32Array(N*3);for(let i=0;i<v*3;i++)P[i]=d.lo[i%3]+q[i]/65535*(d.hi[i%3]-d.lo[i%3]);
 if(rv){const R=u16('rpos');for(let i=0;i<rv;i++){const x=[0,1,2].map(c=>d.rlo[c]+R[i*3+c]/65535*(d.rhi[c]-d.rlo[c]));for(let c=0;c<3;c++)P[(v+i)*3+c]=d.rt[c*4]*x[0]+d.rt[c*4+1]*x[1]+d.rt[c*4+2]*x[2]+d.rt[c*4+3]}}
 const U=new Float32Array(N*2);for(let i=0;i<N*2;i++)U[i]=uv[i]/65535;const I=new Uint32Array(ix);
 const [o,e]=S.simplifyWithAttributes(I,P,3,U,2,[.6,.6],null,Math.floor(I.length/3*.17)*3,.06,['Prune','Permissive']);d.lidx=Buffer.from(new Uint16Array(o).buffer).toString('base64');fs.writeFileSync(D+f,JSON.stringify(d));console.log(f,I.length/3,o.length/3,e.toFixed(4),Math.max(...o)<N)}
