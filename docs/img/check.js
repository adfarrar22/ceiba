const svg=document.querySelector("svg");const out=[];
const T=[...svg.querySelectorAll("text")].map(t=>{const b=t.getBBox();return {t:t.textContent.trim().slice(0,45),x:b.x,y:b.y,w:b.width,h:b.height}});
T.forEach(b=>{if(b.x+b.w>1276||b.x<0)out.push("OFFCANVAS "+b.t)});
for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){const a=T[i],c=T[j];
 if(Math.min(a.x+a.w,c.x+c.w)-Math.max(a.x,c.x)>1&&Math.min(a.y+a.h,c.y+c.h)-Math.max(a.y,c.y)>2)out.push("TEXT/TEXT '"+a.t+"' & '"+c.t+"'");}
// segments from lines and paths (M/H/V only) and rect borders
const segs=[];
svg.querySelectorAll("line").forEach(l=>segs.push({k:"line",x1:+l.getAttribute("x1"),y1:+l.getAttribute("y1"),x2:+l.getAttribute("x2"),y2:+l.getAttribute("y2")}));
svg.querySelectorAll("path").forEach(p=>{if(p.closest("marker"))return;const d=p.getAttribute("d");const tk=d.match(/[MHVL]|-?[\d.]+/g);let x=0,y=0,c=null,i=0;
 while(i<tk.length){const t=tk[i];if(/[MHVL]/.test(t)){c=t;i++;continue}
  if(c=="M"){x=+tk[i];y=+tk[i+1];i+=2;c="L";continue}
  if(c=="H"){const nx=+tk[i];segs.push({k:"path",x1:x,y1:y,x2:nx,y2:y});x=nx;i++;continue}
  if(c=="V"){const ny=+tk[i];segs.push({k:"path",x1:x,y1:y,x2:x,y2:ny});y=ny;i++;continue}
  if(c=="L"){const nx=+tk[i],ny=+tk[i+1];segs.push({k:"path",x1:x,y1:y,x2:nx,y2:ny});x=nx;y=ny;i+=2;continue}}});
const rects=[...svg.querySelectorAll("rect")].filter(r=>r.getAttribute("width")!="1280").map(r=>({x:+r.getAttribute("x"),y:+r.getAttribute("y"),w:+r.getAttribute("width"),h:+r.getAttribute("height")}));
rects.forEach(r=>{segs.push({k:"box",x1:r.x,y1:r.y,x2:r.x+r.w,y2:r.y},{k:"box",x1:r.x,y1:r.y+r.h,x2:r.x+r.w,y2:r.y+r.h},{k:"box",x1:r.x,y1:r.y,x2:r.x,y2:r.y+r.h},{k:"box",x1:r.x+r.w,y1:r.y,x2:r.x+r.w,y2:r.y+r.h})});
T.forEach(b=>{const x0=b.x+0.5,x1=b.x+b.w-0.5,y0=b.y+2,y1=b.y+b.h-2;
 segs.forEach(s=>{if(s.x1==s.x2){const sx=s.x1,lo=Math.min(s.y1,s.y2),hi=Math.max(s.y1,s.y2);if(sx>x0&&sx<x1&&hi>y0&&lo<y1)out.push("LINE-THRU("+s.k+") '"+b.t+"' at x="+sx)}
  else if(s.y1==s.y2){const sy=s.y1,lo=Math.min(s.x1,s.x2),hi=Math.max(s.x1,s.x2);if(sy>y0&&sy<y1&&hi>x0&&lo<x1)out.push("LINE-THRU("+s.k+") '"+b.t+"' at y="+sy)}})});
// arrow length
svg.querySelectorAll("path.edge,path.loop").forEach(p=>{const L=p.getTotalLength();if(L<28)out.push("STUBBY arrow len "+L.toFixed(0)+" d="+p.getAttribute("d"))});
document.getElementById("res").textContent="RESULT:"+(out.join("\n")||"CLEAN");
