// المشي حول السيارات المارة
function offCars(x,y){if(ERA||RF)return null;for(const c of TR.cars)if(inCar(c,x,y,.38)){const k=Math.cos(c.a),s=Math.sin(c.a),u=(x-c.x)*k+(y-c.y)*s,v=(y-c.y)*k-(x-c.x)*s;let U=u,W=v;if(2.83-Math.abs(u)<1.33-Math.abs(v))U=Math.sign(u||1)*2.84;else W=Math.sign(v||1)*1.34;return [c.x+U*k-W*s,c.y+U*s+W*k]}return null}
// تنحّي المارة عن السيارات
function dodge(f,x,y){for(const c of mov){const dx=x-c.x,dy=y-c.y;if(dx*dx+dy*dy>130)continue;const k=Math.cos(c.a),s=Math.sin(c.a),u=dx*k+dy*s,v=dy*k-dx*s;if(u>-3.2&&u<10&&Math.abs(v)<1.75){const sd=f.sd=f.sd&&Math.abs(v)<.8?f.sd:v>=0?1:-1;for(const q of[sd,-sd]){const e=q*2-v,X=x-s*e,Y=y+k*e;if(!blocked(X,Y))return [X,Y]}}}return null}
