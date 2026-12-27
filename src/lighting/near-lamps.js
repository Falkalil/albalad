/* أقرب المصابيح خارج حجم الإضاءة المحسوب */
let LXO=null;
function nearLights(){if(!LXO)LXO=LX;const x=P.x-Math.sin(P.yaw)*3,y=P.y+Math.cos(P.yaw)*3,a=[];for(const l of LXO){if(l.e&&l.e!==ERL)continue;const dx=l[0]-x,dy=l[1]-y,d=dx*dx+dy*dy;if(d<1600)a.push([(d+6)/l[3],l])}a.sort((p,q)=>p[0]-q[0]);for(let i=0;i<12;i++){const l=a[i]&&a[i][1];l?giL[i].set(l[0],l[2],-l[1],l[3]):giL[i].set(0,-99,0,0)}}

