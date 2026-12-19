import jpeg from "jpeg-js";
import fs from "fs";
// dHash 9x8 sur niveaux de gris, après réduction par moyenne de blocs (aire)
export function dhash(buf){
  const {data,width:W,height:H}=jpeg.decode(buf,{useTArray:true,maxResolutionInMP:20});
  const cols=9,rows=8,g=new Float64Array(cols*rows);
  for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){
    const x0=Math.floor(c*W/cols),x1=Math.max(x0+1,Math.floor((c+1)*W/cols)),y0=Math.floor(r*H/rows),y1=Math.max(y0+1,Math.floor((r+1)*H/rows));
    let s=0,n=0;for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){const i=(y*W+x)*4;s+=0.299*data[i]+0.587*data[i+1]+0.114*data[i+2];n++}
    g[r*cols+c]=s/n}
  let bits="";for(let r=0;r<rows;r++)for(let c=0;c<cols-1;c++)bits+=g[r*cols+c]>g[r*cols+c+1]?"1":"0";
  let hex="";for(let i=0;i<bits.length;i+=4)hex+=parseInt(bits.slice(i,i+4),2).toString(16);return hex}
export function ham(a,b){let d=0;for(let i=0;i<a.length;i++){let x=parseInt(a[i],16)^parseInt(b[i],16);while(x){d+=x&1;x>>=1}}return d}
if(process.argv[1].endsWith('dhash.mjs')){const base=dhash(fs.readFileSync('a.jpg'));
for(const f of ['a_small','a_bright','a_crop','a_blur','a_rot3','a_moved','b'])console.log(f,ham(base,dhash(fs.readFileSync(f+'.jpg'))))}
