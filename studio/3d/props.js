// Biblioteca de objetos 3D da MELO. Cada função de PROPS devolve um THREE.Group
// apoiado no chão (y=0), cabendo num círculo de ~raio 1.8 (o pedestal tem raio 2.6).
// Para um tema novo: crie aqui uma função nova com os helpers abaixo (box, mesh, materiais)
// e use o nome dela em "obj" no spec. Paleta: verde, dourado, creme (identidade MELO).
import * as THREE from './three.js';
import {RoundedBoxGeometry} from './rbg.js';

export const M=(c,r=.55,m=.05,e)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,emissive:e||0x000000});
export const GOLD=M(0xE0B355,.22,.9),CREAM=M(0xF2EADC,.6),GREEN=M(0x1d5a40,.5),DGREEN=M(0x123528,.35,.4),GRASS=M(0x4f8f4a,.9),
 WOOD=M(0x8a5a35,.8),BRICK=M(0xC8734B,.85),RED=M(0xB3412F,.5),WIN=M(0xffe9b0,.3,0,0xffc060),DARK=M(0x1b1f1d,.6),
 GLASS=new THREE.MeshStandardMaterial({color:0xbfe8ff,roughness:.1,metalness:.2,transparent:true,opacity:.6}),
 OKGREEN=M(0x3fd07f,.35,.1,0x0a5a2a);
export const mesh=(g,m,x=0,y=0,z=0)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=true;o.receiveShadow=true;return o};
export const box=(w,h,d,m,x,y,z)=>mesh(new RoundedBoxGeometry(w,h,d,3,Math.min(w,h,d)*.08),m,x,y,z);
const cyl=(rt,rb,h,m,x,y,z,seg=32)=>mesh(new THREE.CylinderGeometry(rt,rb,h,seg),m,x,y,z);
const G=()=>new THREE.Group();

// ---------- peças ----------
export function house(s=1,roofM=GREEN){const g=G();g.add(box(1.9,1.3,1.5,CREAM,0,.65,0));
 const roof=mesh(new THREE.ConeGeometry(1.62,.95,4),roofM,0,1.77,0);roof.rotation.y=Math.PI/4;roof.scale.set(1,1,.82);g.add(roof);
 g.add(box(.42,.75,.08,WOOD,0,.38,.76));g.add(box(.38,.34,.06,WIN,-.6,.82,.76));g.add(box(.38,.34,.06,WIN,.6,.82,.76));
 g.add(box(.25,.55,.25,BRICK,.55,1.9,-.2));g.scale.setScalar(s);return g}
export function building(h=2.8,mat=CREAM){const g=G();g.add(box(1.1,h,1.1,mat,0,h/2,0));
 for(let y=.45;y<h-.2;y+=.5)for(const x of[-.25,.25]){g.add(box(.3,.26,.05,WIN,x,y,.56))}
 g.add(box(1.2,.12,1.2,GREEN,0,h+.06,0));return g}
export function tree(x,z,s=1){const g=G();g.add(cyl(.07,.1,.6,WOOD,0,.3,0,12));
 g.add(mesh(new THREE.SphereGeometry(.42,24,16),GRASS,0,.85,0));g.add(mesh(new THREE.SphereGeometry(.3,24,16),GRASS,.18,1.15,.05));g.position.set(x,0,z);g.scale.setScalar(s);return g}
export function fence(w,d){const g=G();const p=[];for(let i=0;i<=8;i++){const t=i/8;p.push([-w/2+w*t,-d/2],[-w/2+w*t,d/2]);}for(let i=1;i<6;i++){const t=i/6;p.push([-w/2,-d/2+d*t],[w/2,-d/2+d*t]);}
 p.forEach(([x,z])=>g.add(cyl(.04,.04,.35,WOOD,x,.18,z,8)));return g}
export function plot(w=3.4,d=2.6){const g=G();g.add(box(w,.14,d,GRASS,0,.07,0));return g}
export function crane(){const g=G();g.add(box(.14,3,.14,GOLD,0,1.5,0));g.add(box(1.9,.12,.12,GOLD,.6,2.95,0));g.add(box(.02,.9,.02,DGREEN,1.3,2.5,0));g.add(box(.3,.22,.3,DGREEN,1.3,2.0,0));return g}
export function coin(y=0){return cyl(.32,.32,.09,GOLD,0,y,0,48)}
export function coinStack(n,x,z){const g=G();for(let i=0;i<n;i++){const c=coin(.06+i*.1);c.position.x=x;c.position.z=z;g.add(c)}return g}
// selo flutuante (✓ verde ou ✗ vermelho). userData.badge faz ele girar de frente para a câmera.
export function badge(ok=true){const g=G();const b=ok?OKGREEN:M(0xd9534f,.35,.1,0x5a0a0a);g.add(mesh(new THREE.TorusGeometry(.5,.08,16,64),b));
 if(ok){const a1=box(.12,.36,.1,b,-.13,-.06,0);a1.rotation.z=.8;const a2=box(.12,.62,.1,b,.12,.05,0);a2.rotation.z=-.65;g.add(a1,a2)}
 else{const a1=box(.12,.62,.1,b,0,0,0);a1.rotation.z=.785;const a2=box(.12,.62,.1,b,0,0,0);a2.rotation.z=-.785;g.add(a1,a2)}return g}
function wheel(x,y,z,r=.26){const w=cyl(r,r,.18,DARK,x,y,z,32);w.rotation.x=Math.PI/2;const h=cyl(r*.45,r*.45,.2,GOLD,x,y,z,24);h.rotation.x=Math.PI/2;const g=G();g.add(w,h);return g}

// ---------- PROPS (use o nome em "obj" no spec) ----------
export const PROPS={
 // carta de crédito dourada com casinha (abertura/fechamento). float = balança suave
 carta:()=>{const g=G();g.add(box(3.2,2,.14,GOLD,0,1.9,0));g.add(box(3.22,.42,.15,DGREEN,0,2.35,0));g.add(box(.5,.38,.16,CREAM,-1.05,1.75,.01));
  const h=house(.42);h.position.set(.9,1.3,.12);g.add(h);g.rotation.x=-.12;g.userData.float=true;return g},
 // carta com carrinho (consórcio de veículo)
 carta_carro:()=>{const g=PROPS.carta();g.children.pop();const c=PROPS.carro();c.scale.setScalar(.38);c.position.set(.85,1.3,.12);g.add(c);return g},
 casa_predio:()=>{const g=G();const h=house(.95);h.position.set(-.85,0,.2);g.add(h);const b=building(2.9);b.position.set(1.05,0,-.3);g.add(b);return g},
 casa:()=>{const g=G();g.add(house(1.15));return g},
 predio:()=>{const g=G();const b=building(3.2);g.add(b);const b2=building(2.2);b2.position.set(1.3,0,.2);g.add(b2);return g},
 na_planta:()=>{const g=G();g.add(box(2.6,.08,2,M(0x2c6fa8,.6),0,.04,0));
  for(let i=0;i<5;i++){g.add(box(1.5,.08,1.2,GOLD,-.3,.4+i*.5,0));if(i<4)for(const[x,z]of[[-.95,-.5],[.35,-.5],[-.95,.5],[.35,.5]])g.add(box(.08,.5,.08,CREAM,x,.65+i*.5,z));}
  const c=crane();c.position.set(.9,0,-.6);g.add(c);return g},
 terreno:()=>{const g=G();g.add(plot());g.add(fence(3.2,2.4));g.add(box(.08,1.1,.08,WOOD,.9,.6,.6));g.add(box(.9,.55,.06,GOLD,.9,1.2,.62));return g},
 construir:()=>{const g=G();g.add(box(2.6,.16,2,M(0x9b9b93,.9),0,.08,0));
  for(let r=0;r<5;r++)for(let i=0;i<6;i++){if(r>2&&i>3)continue;g.add(box(.36,.18,.2,BRICK,-1.05+i*.4+(r%2)*.2,.27+r*.2,-.85));}
  for(let r=0;r<4;r++)for(let i=0;i<4;i++)g.add(box(.2,.18,.36,BRICK,-1.15,.27+r*.2,-.6+i*.4+(r%2)*.2));
  const c=crane();c.position.set(.8,0,.3);g.add(c);return g},
 reforma:()=>{const g=G();const h=house(.95);h.position.set(-.4,0,0);g.add(h);
  g.add(box(1,.9,1.2,CREAM,1.15,.45,0));g.add(box(1.05,.08,1.25,GOLD,1.15,.94,0));
  const roll=G();const rc=cyl(.16,.16,.7,GOLD,0,0,0,24);rc.rotation.z=Math.PI/2;roll.add(rc);roll.add(box(.06,.9,.06,DGREEN,0,-.5,0));roll.position.set(1.3,1.6,.7);roll.rotation.z=.5;g.add(roll);
  g.add(cyl(.28,.24,.45,M(0x2d7a55,.4),1.6,.23,.85));return g},
 quitar:()=>{const g=G();const h=house(.9);h.position.set(-.7,0,0);g.add(h);g.add(coinStack(7,1.1,.3),coinStack(4,1.6,-.3));
  const b=badge(true);b.position.set(.2,2.6,.3);g.add(b);g.userData.badge=b;return g},
 chacara:()=>{const g=G();g.add(plot(3.6,2.8));g.add(fence(3.4,2.6));const h=house(.7,M(0xA44A2E,.7));h.position.set(-.6,.14,-.3);g.add(h);
  [[1,-.6,1.1],[1.25,.6,.9],[.5,.8,.8],[-1.3,.8,.7],[-1.35,-.9,.75]].forEach(([x,z,s])=>{const t=tree(x,z,s);t.position.y=.14;g.add(t)});return g},
 carro:()=>{const g=G();g.add(box(2.8,.6,1.3,RED,0,.55,0));g.add(box(1.6,.55,1.2,RED,-.15,1.1,0));
  g.add(box(1.45,.42,1.22,GLASS,-.15,1.12,0));g.add(box(.12,.16,.3,WIN,1.38,.62,.4));g.add(box(.12,.16,.3,WIN,1.38,.62,-.4));
  for(const x of[-.9,.9])for(const z of[-.62,.62])g.add(wheel(x,.28,z));return g},
 moto:()=>{const g=G();g.add(wheel(-.8,.38,0,.38),wheel(.8,.38,0,.38));g.add(box(1.2,.32,.3,RED,0,.82,0));g.add(box(.55,.14,.34,DARK,-.25,1.02,0));
  g.add(box(.08,.7,.08,DARK,.75,.9,0));const gu=box(.08,.08,.8,DARK,.72,1.25,0);g.add(gu);g.add(box(.16,.16,.16,WIN,.9,1.05,0));return g},
 caminhao:()=>{const g=G();g.add(box(2.1,1.3,1.3,CREAM,-.45,1.0,0));g.add(box(.9,1.0,1.25,GREEN,1.15,.85,0));g.add(box(.1,.45,1.0,GLASS,1.6,1.05,0));
  g.add(box(2.1,.1,1.32,GOLD,-.45,1.66,0));for(const x of[-1.1,-.3,1.15])for(const z of[-.62,.62])g.add(wheel(x,.3,z,.3));return g},
 cofrinho:()=>{const g=G();const b=mesh(new THREE.SphereGeometry(1,40,28),M(0xE7A6A0,.45),0,1.1,0);b.scale.set(1.25,1,1);g.add(b);
  const sn=cyl(.32,.32,.25,M(0xD98E88,.45),1.3,1.1,0);sn.rotation.z=Math.PI/2;g.add(sn);
  for(const[x,z]of[[-.6,-.45],[.6,-.45],[-.6,.45],[.6,.45]])g.add(cyl(.17,.17,.4,M(0xD98E88,.45),x,.2,z));
  g.add(mesh(new THREE.ConeGeometry(.2,.3,16),M(0xD98E88,.45),.75,1.95,.35),mesh(new THREE.ConeGeometry(.2,.3,16),M(0xD98E88,.45),.75,1.95,-.35));
  g.add(box(.5,.06,.1,DARK,0,2.1,0));const c=coin(2.5);c.rotation.x=Math.PI/2;g.add(c);g.userData.dropCoin=c;return g},
 aviao:()=>{const g=G();const f=cyl(.32,.25,3,CREAM,0,1.6,0);f.rotation.z=Math.PI/2;g.add(f);
  g.add(box(.9,.08,3,CREAM,.1,1.6,0));g.add(box(.45,.6,.08,GREEN,-1.35,1.95,0));g.add(box(.4,.06,1.1,CREAM,-1.35,1.65,0));
  const n=mesh(new THREE.SphereGeometry(.3,24,16),GOLD,1.5,1.6,0);g.add(n);g.add(cyl(.05,.05,1.0,GOLD,0,.8,0));g.userData.float=true;return g},
 calendario:()=>{const g=G();g.add(box(2.4,2.2,.18,CREAM,0,1.3,0));g.add(box(2.42,.5,.2,GREEN,0,2.25,0));
  for(let r=0;r<4;r++)for(let c=0;c<5;c++)g.add(box(.3,.25,.05,(r===2&&c===3)?GOLD:M(0xd8cfbf,.7),-.84+c*.42,1.7-r*.38,.1));
  g.add(cyl(.06,.06,.3,GOLD,-.6,2.55,0),cyl(.06,.06,.3,GOLD,.6,2.55,0));return g},
 moedas:()=>{const g=G();[[0,0,9],[.8,.3,6],[-.8,.2,7],[.3,-.7,4],[-.4,.8,3]].forEach(([x,z,n])=>g.add(coinStack(n,x,z)));g.scale.setScalar(1.6);return g},
 dinheiro:()=>{const g=G();const NOTE=M(0x6fae7f,.7);for(let i=0;i<6;i++){const n=box(1.6,.06,.8,NOTE,0,.05+i*.07,0);n.rotation.y=i*.12;g.add(n)}
  g.add(box(.25,.08,.85,GOLD,0,.45,0));g.add(coinStack(5,1.3,.3));g.scale.setScalar(1.7);return g},
 sorteio:()=>{const g=G();const glob=mesh(new THREE.SphereGeometry(1.05,40,28),GLASS,0,1.55,0);g.add(glob);g.add(cyl(.5,.7,.5,GOLD,0,.25,0));
  const balls=G();for(let i=0;i<9;i++){const a=i*2.4;balls.add(mesh(new THREE.SphereGeometry(.2,20,14),i%3?CREAM:GOLD,Math.cos(a)*.5,1.2+((i*37)%5)*.12,Math.sin(a)*.5))}g.add(balls);g.userData.spin=balls;return g},
 ok:()=>{const g=G();const b=badge(true);b.scale.setScalar(2);b.position.y=1.6;g.add(b);g.userData.badge=b;return g},
 nao:()=>{const g=G();const b=badge(false);b.scale.setScalar(2);b.position.y=1.6;g.add(b);g.userData.badge=b;return g},
 trofeu:()=>{const g=G();g.add(box(1.1,.35,1.1,DGREEN,0,.18,0));g.add(cyl(.12,.18,.7,GOLD,0,.7,0));
  const cup=mesh(new THREE.CylinderGeometry(.75,.35,1,40,1,true),GOLD,0,1.55,0);cup.material.side=THREE.DoubleSide;g.add(cup);
  for(const s of[-1,1]){const h=mesh(new THREE.TorusGeometry(.3,.06,12,32,Math.PI),GOLD,s*.78,1.6,0);h.rotation.z=s*-Math.PI/2;g.add(h)}return g},
 // bolo de casamento/festa em 3 andares com alianças no topo
 bolo:()=>{const g=G();g.add(cyl(1.35,1.35,.12,GOLD,0,.06,0,48));
  [[1.15,.7,.47],[.85,.6,1.12],[.55,.5,1.67]].forEach(([r,h,y])=>{g.add(cyl(r,r,h,CREAM,0,y,0,48));g.add(mesh(new THREE.TorusGeometry(r,.05,10,48),GOLD,0,y-h/2+.05,0).rotateX(Math.PI/2))});
  for(let i=0;i<8;i++){const a=i/8*Math.PI*2;g.add(mesh(new THREE.SphereGeometry(.09,14,10),GREEN,Math.cos(a)*1.17,.85,Math.sin(a)*1.17))}
  const r1=mesh(new THREE.TorusGeometry(.26,.06,14,40),GOLD,-.2,2.25,0),r2=mesh(new THREE.TorusGeometry(.26,.06,14,40),GOLD,.2,2.25,.05);r1.rotation.y=-.35;r2.rotation.y=.35;g.add(r1,r2);return g},
 // capelo de formatura + diploma (faculdade, curso, pós)
 capelo:()=>{const g=G();for(let i=0;i<3;i++){const b=box(1.9,.28,1.3,[GREEN,CREAM,RED][i],0,.14+i*.29,0);b.rotation.y=i*.18-.15;g.add(b)}
  g.add(cyl(.55,.6,.45,DARK,0,1.12,0,32));const top=box(1.9,.08,1.9,DARK,0,1.38,0);top.rotation.y=Math.PI/4;g.add(top);
  g.add(cyl(.08,.08,.08,GOLD,0,1.45,0,16));g.add(box(.06,.75,.06,GOLD,.85,1.05,0));g.add(cyl(.1,.04,.22,GOLD,.85,.62,0,12));
  const dip=cyl(.18,.18,1.5,CREAM,-1.25,.2,.6,24);dip.rotation.z=Math.PI/2;dip.rotation.y=.4;g.add(dip);
  const lac=cyl(.2,.2,.12,RED,-1.25,.2,.6,24);lac.rotation.z=Math.PI/2;lac.rotation.y=.4;g.add(lac);g.userData.float=true;return g},
 // dente brilhante (saúde, dentista, estética)
 dente:()=>{const g=G();const W=M(0xFFFFFF,.25,.05);const c=mesh(new THREE.SphereGeometry(.95,40,28),W,0,2.0,0);c.scale.set(1.1,.85,.9);g.add(c);
  for(const x of[-.45,.45]){const r=mesh(new THREE.ConeGeometry(.38,1.5,28),W,x,.95,0);r.rotation.z=Math.PI+(x>0?-.15:.15);g.add(r)}
  for(const[x,y,s]of[[1.25,2.7,.22],[-1.2,2.9,.16],[1.0,3.2,.12]]){const sp=mesh(new THREE.OctahedronGeometry(s),GOLD,x,y,.3);g.add(sp)}
  g.userData.float=true;return g},
 // cadeado dourado (garantia / alienação / segurança)
 cadeado:()=>{const g=G();g.add(box(1.7,1.4,.7,GOLD,0,1.0,0));
  const arc=mesh(new THREE.TorusGeometry(.55,.13,18,48,Math.PI),M(0xC9CED0,.25,.9),0,1.7,0);g.add(arc);
  for(const x of[-.55,.55])g.add(cyl(.13,.13,.35,M(0xC9CED0,.25,.9),x,1.62,0,20));
  g.add(cyl(.16,.16,.1,DGREEN,0,1.12,.36,24).rotateX(Math.PI/2));g.add(box(.12,.34,.1,DGREEN,0,.9,.36));
  g.userData.float=true;return g},
 // troca de carro: carro antigo (creme) -> seta dourada -> carro novo (vermelho) com cadeado em cima
 troca:()=>{const g=G();const mk=(mat)=>{const c=PROPS.carro();c.traverse(o=>{if(o.material===RED)o.material=mat});c.scale.setScalar(.5);return c};
  const a=mk(M(0x9aa39c,.7));a.position.set(-1.05,0,.2);a.rotation.y=.35;g.add(a);
  const b=mk(RED);b.position.set(1.05,0,.2);b.rotation.y=-.35;g.add(b);
  g.add(box(.7,.14,.14,GOLD,0,1.05,.3));const tip=mesh(new THREE.ConeGeometry(.2,.35,24),GOLD,.45,1.05,.3);tip.rotation.z=-Math.PI/2;g.add(tip);
  const l=PROPS.cadeado();l.scale.setScalar(.38);l.position.set(1.05,1.05,.2);g.add(l);return g},
 // fachada de loja / concessionária com toldo listrado
 loja:()=>{const g=G();g.add(box(3.2,1.9,1.3,CREAM,0,.95,0));
  for(let i=0;i<8;i++)g.add(box(.4,.22,.5,i%2?CREAM:GREEN,-1.4+i*.4,1.95,.75));
  g.add(box(1.6,.38,.1,GOLD,0,2.35,.66));g.add(box(1.0,1.0,.08,GLASS,-.8,.7,.66));g.add(box(.6,1.2,.08,WOOD,.85,.6,.66));
  const c=PROPS.carro();c.scale.setScalar(.33);c.position.set(-.8,.25,.95);g.add(c);return g},
 // trator agrícola: rodas traseiras grandes, cabine com vidro, escapamento
 trator:()=>{const g=G();g.add(box(1.9,.7,.9,GREEN,.25,.95,0));g.add(box(.9,.5,.85,GREEN,.95,1.25,0));
  g.add(box(1.0,1.0,1.0,GLASS,-.35,1.85,0));g.add(box(1.15,.1,1.15,GREEN,-.35,2.4,0));g.add(box(.12,.12,.9,GOLD,1.42,.95,0));
  g.add(cyl(.06,.06,.7,DARK,.9,1.75,.25,12));g.add(box(.35,.08,.95,DARK,-.35,1.35,0));
  for(const z of[-.72,.72]){g.add(wheel(-.55,.75,z,.75));g.add(wheel(1.0,.42,z,.42))}return g},
 // implemento: plantadeira com caixas de semente e discos
 implemento:()=>{const g=G();g.add(box(3.0,.18,.5,DARK,0,.75,0));
  for(const x of[-1.05,-.35,.35,1.05]){g.add(box(.5,.55,.5,GOLD,x,1.15,0));g.add(box(.52,.08,.52,GREEN,x,1.46,0));
   const d=cyl(.28,.28,.06,DARK,x,.4,.0,24);d.rotation.x=Math.PI/2;g.add(d)}
  g.add(box(.18,.18,1.3,GREEN,1.6,.8,.0));g.add(box(3.2,.12,.12,GREEN,0,.62,.3));return g},
 // árvore de Natal com estrela e presentes
 arvore_natal:()=>{const g=G();g.add(cyl(.18,.2,.5,WOOD,0,.25,0,16));const TREE=M(0x1f6b45,.6);
  [[1.3,1.0,.8],[1.0,.9,1.45],[.7,.8,2.05]].forEach(([r,h,y])=>g.add(mesh(new THREE.ConeGeometry(r,h,32),TREE,0,y,0)));
  const st=mesh(new THREE.OctahedronGeometry(.25),GOLD,0,2.6,0);g.add(st);
  for(const[x,y,z]of[[-.6,1.0,.85],[.55,1.5,.6],[-.3,1.95,.45],[.85,.95,.35]])g.add(mesh(new THREE.SphereGeometry(.1,16,12),RED,x,y,z));
  [[-1.0,.25,.9,.5,RED],[.95,.22,.95,.44,GOLD],[0,.2,1.2,.4,CREAM]].forEach(([x,y,z,s,m])=>{g.add(box(s,s,s,m,x,y,z));g.add(box(s+.02,.08,s*.3,GOLD,x,y+s*.51,z))});return g},
};
