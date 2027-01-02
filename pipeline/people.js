// Original characters drawn in code. person(o) returns SVG for a 540x490 view box starting at x=-70.
const CAST={
 host:{skin:'#c98d62',shade:'#a86f49',hair:'#2f2320',top:'#ffc547',top2:'#e0a52e',style:'swept',glasses:1,stubble:1,jaw:1},
 ana:{skin:'#e7b08c',shade:'#cc906c',hair:'#8a3b24',top:'#ff8570',top2:'#e8674f',style:'long'},
 mom:{skin:'#d9a27a',shade:'#b98058',hair:'#241a18',top:'#b58be0',top2:'#8f62c2',style:'bun'},
 kid:{skin:'#d9a27a',shade:'#b98058',hair:'#241a18',top:'#ffc547',top2:'#e0a52e',style:'short'},
 maya:{skin:'#e0aa82',shade:'#c48a62',hair:'#2b211e',top:'#74c7a5',top2:'#4fa583',style:'long'},
 leo:{skin:'#f0c6a4',shade:'#d8a682',hair:'#b5762f',top:'#8fb4ff',top2:'#6a93e6',style:'swept'},
 nina:{skin:'#8a5a3c',shade:'#6f452c',hair:'#1b1412',top:'#ffc547',top2:'#e0a52e',style:'bun',glasses:1},
 omar:{skin:'#c08a5e',shade:'#a06e46',hair:'#1d1614',top:'#ff9d7a',top2:'#e67d59',style:'swept',beard:1},
 ben:{skin:'#7b4b32',shade:'#623a26',hair:'#17110f',top:'#5fb7e8',top2:'#3f97c9',style:'short',beard:1}};
function person(o){
 const c=CAST[o.who||'host'],m=o.mood||'happy',mouth=o.mouth||0,sk=c.skin,ink='#1c1412';
 const arm=(d)=>`<path d="${d}" fill="none" stroke="#0b1a20" stroke-opacity=".16" stroke-width="64" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${c.top}" stroke-width="56" stroke-linecap="round" stroke-linejoin="round"/>`;
 const fin=(x,y,a,l,w=15)=>`<path d="M${x},${y} l${Math.cos(a)*l},${Math.sin(a)*l}" stroke="${sk}" stroke-width="${w}" stroke-linecap="round"/>`;
 const hand=(x,y,f)=>`<g><circle cx="${x}" cy="${y}" r="25" fill="${sk}"/>${f.map(([a,l])=>fin(x,y,a*Math.PI/180,l)).join('')}</g>`;
 const A={
  rest:['',''],
  point:[arm('M100,365 Q30,455 12,345')+hand(8,312,[[-150,58],[-60,30]]),''],
  open:[arm('M100,365 Q50,455 -8,400')+hand(-22,382,[[-175,40],[-150,44],[-122,42],[-60,32]]),arm('M300,365 Q350,455 408,400')+hand(422,382,[[-5,40],[-30,44],[-58,42],[-120,32]])],
  think:['',arm('M300,365 Q350,478 262,330')+hand(246,292,[[-120,34],[180,34]])],
  wave:['',arm('M300,365 Q400,440 408,300')+hand(412,262,[[-130,38],[-106,46],[-84,46],[-62,40],[-20,34]])],
  count:[arm('M100,365 Q30,455 22,320')+hand(20,286,[[-112,52],[-78,52],[-20,30]]),'']}[o.pose||'rest'];
 const hairBack={bun:`<circle cx="200" cy="50" r="46" fill="${c.hair}"/><path d="M112,190 C96,70 304,70 288,190 C296,232 282,250 268,252 L132,252 C118,250 104,232 112,190Z" fill="${c.hair}"/>`,
  long:`<path d="M104,190 C86,56 314,56 296,190 C300,270 316,320 306,356 C290,384 250,372 200,372 C150,372 110,384 94,356 C84,320 100,270 104,190Z" fill="${c.hair}"/>`,short:'',swept:''}[c.style];
 const hairFront={bun:`<path d="M124,172 C122,96 170,78 206,80 C256,82 280,112 277,172 C262,150 246,128 222,116 C196,138 156,142 124,172Z" fill="${c.hair}"/>`,
  long:`<path d="M122,190 C116,92 176,76 212,80 C262,86 284,122 278,190 C268,150 240,124 214,112 C190,126 142,140 122,190Z" fill="${c.hair}"/>`,
  swept:`<path d="M120,176 C112,150 110,120 124,98 C120,74 150,48 186,54 C214,40 262,48 274,80 C292,100 290,146 280,176 C277,160 274,146 266,134 C240,136 206,128 184,108 C172,124 150,132 136,134 C127,146 123,160 120,176Z" fill="${c.hair}"/><path d="M184,108 C168,92 158,84 140,82 M200,100 C216,84 236,80 256,86" fill="none" stroke="#5a463f" stroke-width="5" stroke-linecap="round"/>`,
  short:`<path d="M120,168 C108,78 170,60 206,64 C268,66 292,104 280,168 C276,146 268,132 258,124 C222,132 172,130 142,122 C132,132 124,148 120,168Z" fill="${c.hair}"/>`}[c.style];
 const brow={happy:[-4,-4,0],worried:[-14,4,1],think:[-10,-2,2],aha:[-14,-14,0]}[m];
 const by=146,bL=`M150,${by+(m=='worried'?6:0)} Q166,${by-10+brow[0]/2} 183,${by+(m=='worried'?-7:0)}`,bR=`M217,${by+(m=='worried'?-7:0)+(m=='think'?-10:0)} Q234,${by-10+brow[0]/2+(m=='think'?-8:0)} 250,${by+(m=='worried'?6:0)}`;
 const gx=m=='think'?5:0,gy=m=='think'?-4:0;
 const eye=x=>o.blink?`<path d="M${x-11},176 q11,8 22,0" fill="none" stroke="${ink}" stroke-width="5" stroke-linecap="round"/>`:`<ellipse cx="${x+gx}" cy="${174+gy}" rx="8" ry="${m=='aha'?12:10.5}" fill="${ink}"/><circle cx="${x+3+gx}" cy="${170+gy}" r="2.8" fill="#fff"/>`;
 const closed=m=='worried'?'M180,229 Q200,217 220,229':m=='think'?'M184,226 Q202,228 216,220':'M174,219 Q200,241 226,219';
 const M=mouth==0?`<path d="${closed}" fill="none" stroke="${ink}" stroke-width="5" stroke-linecap="round"/>`:(()=>{const h=[0,8,15,23][mouth],w=[0,17,20,22][mouth];
  return `<path d="M${200-w},218 Q200,${214} ${200+w},218 Q${200+w-2},${218+h} 200,${219+h} Q${200-w+2},${218+h} ${200-w},218Z" fill="#5a1f1f"/>${mouth>1?`<path d="M${200-w+4},218.5 Q200,215 ${200+w-4},218.5 L${200+w-7},223 Q200,222 ${200-w+7},223Z" fill="#fff"/><ellipse cx="200" cy="${216+h}" rx="${w*.55}" ry="${h*.26}" fill="#d9706a"/>`:''}`})();
 const tilt={think:4,worried:-3,aha:0,happy:0}[m]+(o.tilt||0);
 return `<path d="M56,500 C54,372 104,318 166,304 L234,304 C296,318 346,372 344,500Z" fill="${c.top}"/><path d="M160,303 Q200,350 240,303 L232,296 L168,296Z" fill="${c.top2}"/><path d="M112,500 L118,410 M288,500 L282,410" stroke="#0b1a20" stroke-opacity=".18" stroke-width="5" stroke-linecap="round"/>
 <g transform="translate(0 14) rotate(${tilt} 200 290)">${hairBack}<path d="${c.jaw?'M160,230 L160,300 Q200,338 240,300 L240,230Z':'M172,230 L172,300 Q200,334 228,300 L228,230Z'}" fill="${c.shade}"/>
 <ellipse cx="124" cy="182" rx="13" ry="19" fill="${c.shade}"/><ellipse cx="276" cy="182" rx="13" ry="19" fill="${c.shade}"/>
 <path d="${c.jaw?'M124,162 C124,108 158,88 200,88 C242,88 276,108 276,162 C277,206 268,232 246,252 C232,266 216,270 200,270 C184,270 168,266 154,252 C132,232 123,206 124,162Z':'M124,162 C124,108 158,88 200,88 C242,88 276,108 276,162 C276,220 244,262 200,262 C156,262 124,220 124,162Z'}" fill="${sk}"/>
 ${c.stubble?`<path d="M125,184 C130,206 146,212 160,208 C174,200 226,200 240,208 C254,212 270,206 275,184 C276,214 266,234 246,252 C232,266 216,270 200,270 C184,270 168,266 154,252 C134,234 124,214 125,184Z" fill="${c.hair}" opacity=".9"/><path d="M168,217 Q200,205 232,217 Q228,246 200,247 Q172,246 168,217Z" fill="${sk}"/>`:''}
 ${c.beard?`<path d="M124,186 C128,240 160,268 200,268 C240,268 272,240 276,186 C266,214 246,206 200,206 C154,206 134,214 124,186Z" fill="${c.hair}"/><path d="M168,218 Q200,206 232,218 Q226,244 200,244 Q174,244 168,218Z" fill="${sk}"/>`:''}
 <circle cx="146" cy="206" r="13" fill="#ff6b5a" opacity=".2"/><circle cx="254" cy="206" r="13" fill="#ff6b5a" opacity=".2"/>
 ${hairFront}${eye(167)}${eye(233)}<path d="${bL}" fill="none" stroke="${c.hair}" stroke-width="7" stroke-linecap="round"/><path d="${bR}" fill="none" stroke="${c.hair}" stroke-width="7" stroke-linecap="round"/>
 ${c.glasses?`<g fill="none" stroke="#17323b" stroke-width="5"><circle cx="167" cy="175" r="26"/><circle cx="233" cy="175" r="26"/><path d="M193,172 Q200,167 207,172 M141,172 L126,168 M259,172 L274,168"/></g>`:''}
 <path d="M198,186 Q192,202 203,203" fill="none" stroke="${c.shade}" stroke-width="5" stroke-linecap="round"/>${M}</g>${A[0]}${A[1]}`}
