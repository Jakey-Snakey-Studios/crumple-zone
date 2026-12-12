// Meshy -> game-ready GLB: real-world size, sits on y=0, centred, cars face +Z, base colour only (WebP), far copy for cars.
import {NodeIO,Document} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';
import {MeshoptSimplifier} from 'meshoptimizer';import sharp from 'sharp';import fs from 'fs';
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS);await MeshoptSimplifier.ready;
const SRC='/home/claude/crumple-zone/tools/meshy/out/crumple-zone/',OUT=process.argv[2];fs.mkdirSync(OUT,{recursive:true});
// size: h = height (m) for props, L = length (m) for cars; tex = texture px
const ONLY=process.argv[3]?process.argv[3].split(','):null;
const SPEC={house_bungalow:{w:14,tex:512,keep:.6,far:.05},house_colonial:{w:17,tex:512,keep:.6,far:.05},house_cottage:{w:13,tex:512,keep:.6,far:.05},house_duplex:{w:14,tex:512,keep:.6,far:.05},house_modern:{w:14,tex:512,keep:.6,far:.05},house_ranch:{w:17,tex:512,keep:.6,far:.05},house_splitlevel:{w:13,tex:512,keep:.6,far:.05},house_townhouse:{w:17,tex:512,keep:.6,far:.05},cone:{h:.72,tex:256,keep:.3},barrel:{h:1.0,tex:256,keep:.25},trashbin:{h:1.0,tex:256,keep:.22},hydrant:{h:.8,tex:256,keep:.3},streetlight:{h:6.6,tex:256,keep:.16,far:.05},bench:{L:1.8,tex:256},
 busshelter:{L:4.2,tex:512},barrier:{L:3.0,tex:256},car_sedan:{L:4.8,tex:512,car:1,keep:.6,far:.12},car_hatch:{L:4.2,tex:512,car:1,keep:.5,far:.1},car_wagon:{L:4.75,tex:512,car:1,keep:.5,far:.1},car_suv:{L:4.7,tex:512,car:1,keep:.5,far:.1},car_pickup:{L:5.6,tex:512,car:1,keep:.5,far:.1}};
const report={};
for(const [k,S] of Object.entries(SPEC)){if(ONLY&&!ONLY.some(o=>k.startsWith(o)))continue;
 const d=await io.read(SRC+k+'/model.glb'),r=d.getRoot(),p=r.listMeshes()[0].listPrimitives()[0];
 const P=p.getAttribute('POSITION').getArray().slice(),UV=p.getAttribute('TEXCOORD_0').getArray().slice(),I=Uint32Array.from(p.getIndices().getArray());
 const tex=p.getMaterial().getBaseColorTexture(),img=await sharp(Buffer.from(tex.getImage())).raw().toBuffer({resolveWithObject:true});
 const px=(u,v)=>{const x=Math.min(img.info.width-1,Math.max(0,Math.floor(u*img.info.width))),y=Math.min(img.info.height-1,Math.max(0,Math.floor(v*img.info.height))),o=(y*img.info.width+x)*img.info.channels;return [img.data[o],img.data[o+1],img.data[o+2]]};
 const n=P.length/3;let mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];for(let i=0;i<n;i++)for(let j=0;j<3;j++){mn[j]=Math.min(mn[j],P[i*3+j]);mx[j]=Math.max(mx[j],P[i*3+j])}
 const sz=mx.map((v,j)=>v-mn[j]),long=sz[0]>=sz[2]?0:2;let rot=0;
 if(S.car||S.L){ // long axis -> Z
  if(long===0)rot=1;
  if(S.car){let a=0,b=0;for(let i=0;i<n;i++){const x=P[i*3+long],c=px(UV[i*2],UV[i*2+1]),red=c[0]>140&&c[1]<90&&c[2]<90;if(x>mx[long]-sz[long]*.12)a+=red;if(x<mn[long]+sz[long]*.12)b+=red}
   report[k]={redPlusEnd:a,redMinusEnd:b}; // tail lights are red: the red end is the back
   S.flip=a>b;}
 }
 // transform: rotate so long axis is Z (front +Z), scale, bottom on 0, centre
 const out=new Float32Array(P.length);for(let i=0;i<n;i++){let x=P[i*3],y=P[i*3+1],z=P[i*3+2];if(rot){const t=x;x=-z;z=t}if(S.car&&((rot&&!S.flip)||(!rot&&S.flip))){} out[i*3]=x;out[i*3+1]=y;out[i*3+2]=z}
 // after rotation (x,z)->(-z,x): old +x end is now +z. Car front must be +z: if the red (back) end was old +x, turn 180.
 if(S.car&&((long===0&&S.flip)||(long===2&&S.flip)))for(let i=0;i<n;i++){out[i*3]*=-1;out[i*3+2]*=-1}
 mn=[1e9,1e9,1e9];mx=[-1e9,-1e9,-1e9];for(let i=0;i<n;i++)for(let j=0;j<3;j++){mn[j]=Math.min(mn[j],out[i*3+j]);mx[j]=Math.max(mx[j],out[i*3+j])}
 const s=S.h?S.h/(mx[1]-mn[1]):S.w?S.w/(mx[0]-mn[0]):S.L/(mx[2]-mn[2]),cx=(mn[0]+mx[0])/2,cz=(mn[2]+mx[2])/2;
 for(let i=0;i<n;i++){out[i*3]=(out[i*3]-cx)*s;out[i*3+1]=(out[i*3+1]-mn[1])*s;out[i*3+2]=(out[i*3+2]-cz)*s}
 const dims=[(mx[0]-mn[0])*s,(mx[1]-mn[1])*s,(mx[2]-mn[2])*s].map(v=>+v.toFixed(2));
 const webp=await sharp(Buffer.from(tex.getImage())).resize(S.tex,S.tex).webp({quality:82}).toBuffer();
 const mk=(idx,name)=>{const D=new Document(),b=D.createBuffer(),T=D.createTexture('base').setImage(webp).setMimeType('image/webp'),M=D.createMaterial(name).setBaseColorTexture(T).setRoughnessFactor(.8).setMetallicFactor(0);
  const pr=D.createPrimitive().setAttribute('POSITION',D.createAccessor().setType('VEC3').setArray(out).setBuffer(b)).setAttribute('TEXCOORD_0',D.createAccessor().setType('VEC2').setArray(UV).setBuffer(b)).setIndices(D.createAccessor().setType('SCALAR').setArray(n<65535?Uint16Array.from(idx):idx).setBuffer(b)).setMaterial(M);
  D.createScene().addChild(D.createNode(name).setMesh(D.createMesh(name).addPrimitive(pr)));return D};
 const simp=(r,e)=>Uint32Array.from(MeshoptSimplifier.simplify(I,out,3,Math.floor(I.length*r/3)*3,e,[])[0]);
 const hi=S.keep?simp(S.keep,.01):I;await io.write(OUT+'/'+k+'.glb',mk(hi,k));const rec={src:I.length/3,tris:hi.length/3,dims,kb:Math.round(fs.statSync(OUT+'/'+k+'.glb').size/1024)};
 if(S.far){const lo=simp(S.far,.05);await io.write(OUT+'/'+k+'_far.glb',mk(lo,k+'_far'));rec.farTris=lo.length/3}
 report[k]={...report[k],...rec};
}
console.log(JSON.stringify(report,null,0));
