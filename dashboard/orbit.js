"use strict";
// Pixel coordinates scale with the header, not the device pixel ratio.
const canvas = document.querySelector("header canvas");
function paint(){
const phone=innerWidth<740,w=canvas.width=Math.round(canvas.clientWidth/(phone?2:3)),h=canvas.height=phone?160:130,c=canvas.getContext('2d')
let seed=4379,rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
function rect(x,y,b,d,col){c.fillStyle=col;c.fillRect(Math.round(x),Math.round(y),b,d)}
function px(x,y,col){rect(x,y,1,1,col)}
function sky(y){
let stops=[[0,[24,30,123]],[.32,[43,67,213]],[.55,[45,131,249]],[.76,[109,216,255]],[1,[228,242,255]]],i=1
while(y>stops[i][0])i++
let [a,p]=stops[i-1],[b,q]=stops[i]
return 'rgb('+p.map((k,j)=>Math.round(k+(q[j]-k)*(y-a)/(b-a)))+')'
}
for(let y=0;y<h;y++){rect(0,y,w,1,sky(y/h));for(let x=0;x<w;x++)if(rand()<.09)px(x,y,'#93e6ff0d')}
for(let i=0;i<w*.67;i++)px(rand()*w,rand()*h*.75,rand()<.25?'#dfedff':'#b0cfff66')
const cx=phone?w*.797:w/2+Math.min(105,w*.228),cy=phone?59:49,r=phone?18:24
function sparkle(x,y,k,col){rect(x-k,y,k*2+1,1,col);rect(x,y-k-1,1,k*2+3,col);if(k>2)rect(x-1,y-1,3,3,col)}
for(let [x,y,k] of [[.046,.46,1],[.406,.26,1],[.477,.56,2],[.566,.38,1],[.862,.475,2],[.93,.28,1],[.974,.61,1],[.66,.22,1]])if(!phone||x>.6)sparkle(w*x,h*y,k,k===2?'#fff1bc':'#d3faff')
function streak(x,y,n){for(let j=0;j<n;j++){px(x+j,y-Math.floor(j*.46),'rgba(180,240,255,'+(1-j/n)+')')}rect(x-1,y,2,2,'#fffbd5')}
streak(cx-r*3.24,cy-4,phone?11:25);streak(cx+r*2.4,cy-16,16)
const bands=['#fff5cd','#ffe5b6','#ffc797','#ffa694','#f78591','#ef7599','#c274b8','#a26adc','#735be3','#5044c2','#4135a7','#37318e']
for(let y=-r*2;y<=r*2;y++)for(let x=-r*2.2;x<=r*2.2;x++){
let u=(x*.93969-y*.342)/r,v=(x*.342+y*.93969)/r,d=u*u+v*v,t=Math.sqrt(u*u+v*v*25),col
if(d<=1){
 let z=Math.sqrt(1-d),lat=v+z*.145+.018*Math.sin(u*8+v*12),sun=.78*z-.44*u-.53*v,dd=(x+y)%2===0
 let n=Math.floor(2.3+lat*2.35+Math.max(0,.71-sun)*6.3+(dd?.21:0))
 if((lat>-.55&&lat<-.42)||(lat>-.24&&lat<-.19)||(lat>.04&&lat<.21)||(lat>.52&&lat<.57))n+=1
 if((lat>-.11&&lat<-.03)||(lat>.235&&lat<.3))n-=1
 if(v>.19&&v<.32&&u>.02)n+=2
 if(d>.936)n=sun>.15?0:7
 col=bands[Math.max(0,Math.min(11,n))]
}
if((d>1||v>0)&&t>1.21&&t<2.03){
 let shade=u>.3&&u<1.05&&v<0
 if(t<1.32)col=shade?'#898ff4':'#a6d8ff'
 else if(t>1.37&&t<1.74)col=shade?'#c4acfc':t<1.52?'#ffd894':'#fff8d9'
 else if(t>1.78&&t<1.92)col=shade?'#947de5':'#ffe2b0'
 else if(t>1.98)col='#fcffff'
}
if(col)px(cx+x,cy+y,col)
}
sparkle(cx+r*1.49,cy-r*.67,2,'#fffef5')
for(let x=0;x<w;x++){
let y=Math.round(h*(phone?.604:.649)+Math.pow((x/w-.58),2)*h*.69)
rect(x,y,1,h-y,'#aceaff')
for(let i=0;i<14;i++)px(x,y-i,i<2?'#ffffff':i<4?'#dbfcff':i<7?'#89eaff':'rgba(162,244,255,'+((14-i)*.055)+')')
for(let i=3;i<35;i++)px(x,y+i,i<5?'#80dfff':i<8?'#64bcfc':'#559df9')
}
function bank(x0,y0,scale,mirror){
let cloud=[[0,13,25],[15,13,14],[27,19,14],[43,26,12],[52,26,7],[65,36,13],[75,34,7],[89,45,14],[107,45,9],[118,50,10]]
let dots=[]
for(let [a,b,q] of cloud){dots.push([a,b,q]);for(let i=0;i<10;i++){let f=rand()*Math.PI*2;dots.push([a+Math.cos(f)*q*.82,b+Math.sin(f)*q*.8,q*(.13+rand()*.24)])}}
for(let x=0;x<130*scale;x++){
let top=99,shade=99
for(let [a,b,q] of dots){let delta=x/scale-a;if(Math.abs(delta)>q)continue;let z=Math.sqrt(q*q-delta*delta);top=Math.min(top,b-z);shade=Math.min(shade,b-z*.53+q*.35)}
for(let y=Math.round(top*scale);y<64*scale;y++){
let t=y/scale,v=t-shade+Math.cos(x*.39)*1.2+rand(),k=t-top
let col=k<2?'#ffffff':v<-2?'#f4fdff':v<0?'#d6f1ff':v<3?'#b2dafa':v<7?'#88b8fa':'#739bf2'
if(k>10&&rand()<.03)col='#c3e6ff'
px(x0+x*mirror,y0+y,col)
}}}
bank(0,h*.62,phone?.48:1,1);bank(w-1,h*.564,phone?.44:1.16,-1)
bank(0,h*.81,1.5,1);bank(w-1,h*.807,1.6,-1)
let fade=c.createLinearGradient(0,h*.79,0,h);fade.addColorStop(0,'#eef5ff00');fade.addColorStop(1,'#eef5ff');c.fillStyle=fade;c.fillRect(0,h*.79,w,h)
}

new ResizeObserver(paint).observe(canvas);
