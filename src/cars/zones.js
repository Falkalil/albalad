// السيارات في الشوارع الكبيرة المحيطة فقط، والأزقة للمشاة
const BIG=['primary','secondary','tertiary'],LINKS=[['tertiary','ميدان باب شريف',9,[-25,-478,-15,-484,-13,-497,-17.5,-513]],['tertiary','ميدان باب مكة',6,[545,-82,549,-62,553,-44,553,-12,552,-2,545,2,528,2,500.5,4]]];let ZONE,zoneT=0,zoneHit=false;
function makeZone(R_){const [c,g]=cv(GW,GHt);g.fillStyle='#000';g.fillRect(0,0,GW,GHt);g.strokeStyle='#f00';g.lineCap=g.lineJoin='round';for(const [,,w,q] of R_){g.lineWidth=w+6;g.beginPath();for(let i=0;i<q.length;i+=2)g.lineTo(q[i]-GX,q[i+1]-GY);g.stroke()}const d=g.getImageData(0,0,GW,GHt).data;cvFree(c);ZONE=new Uint8Array(GW*GHt);for(let i=0;i<ZONE.length;i++)ZONE[i]=d[i*4]>90?1:0}
const inZone=(x,y)=>{const i=x-GX|0,j=y-GY|0;return i>=0&&j>=0&&i<GW&&j<GHt&&ZONE[j*GW+i]===1};
