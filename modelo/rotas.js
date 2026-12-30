/* Rotas de navio, para o caminho antigo não cortar um continente por cima. São uma suposição: seguem os portos e os caminhos
   de mar mais usados, não o diário de bordo de ninguém.
   Cada ponto é nome:[longitude, latitude]. Os que têm nome escrito são portos, por onde se entra e sai do mar. */
const MAR={
  // Mediterrâneo, Adriático, Egeu e mar Negro
  genova:[8.9,44.2,'Gênova'],ligure:[7.6,43.1],marselha:[5.2,43,'Marselha'],barcelona:[2.7,41.1,'Barcelona'],valencia:[.2,39.3,'Valência'],
  menorca:[5.6,39.6],argel:[2.4,37.4],alboran:[-2,36.1],malaga:[-4.4,36.4,'Málaga'],gibraltar:[-5.6,35.95],cadiz:[-7.6,36.2,'Cádis'],saovicente:[-9.6,36.7],
  elba:[9.8,43.3],tirreno:[11,41.5],napoles:[13.9,40.5,'Nápoles'],sardenha:[8.6,38.2],trapani:[11.9,38.4],palermo:[13.4,38.4,'Palermo'],canalsicilia:[11.4,37.2],bizerta:[9.8,37.8],malta:[15.2,35.4],
  jonio:[18.8,37.2],otranto:[18.95,40.2],adriatico:[17,42.2],ancona:[14.6,43.6],veneza:[13,45.1,'Veneza e Trieste'],
  matapan:[22.2,35.9],pireu:[23.6,37.4,'Pireu'],egeu:[24.6,38.1],dardanelos:[25.9,39.9],marmara:[27.5,40.7],istambul:[28.6,40.8,'Istambul'],bosforo:[29.3,41.5],odessa:[31,46,'Odessa'],
  creta:[24.6,34.3],chipre:[31.6,33.8],beirute:[35.2,33.9,'Beirute'],alexandria:[29.8,31.7,'Alexandria'],portsaid:[32.4,31.6],
  // canal de Suez, Índico e Ásia
  suez:[32.6,29.6],golfosuez:[33.8,27.9],vermelho1:[35.6,26],vermelho2:[38.4,20.6],vermelho3:[41.3,15.6],mandeb:[43.3,12.5],aden:[48,12.4],socotra:[53,14],bombaim:[72.3,18.8,'Bombaim'],goa:[73.2,15.4,'Goa'],
  comorim:[76.1,7.4],ceilao:[79.6,5.4],malaca1:[95,6.4],malaca2:[99.6,4.2],malaca3:[102.2,1.8],malaca4:[103.4,1.1],singapura:[104.2,1.2,'Singapura'],annam:[109.8,8.5],china1:[112,15],hongkong:[114.2,21.8,'Hong Kong'],formosa:[119,23.6],fujian:[121.3,26.2],xangai:[122.8,30.6,'Xangai'],
  nagasaki:[129.2,32.5,'Nagasaki'],kyushu:[130.4,30.6],kobe:[135,33.2,'Kobe'],yokohama:[139.7,34.4,'Yokohama'],
  karimata:[107.3,-1.2],gaspar:[107.1,-3],banten:[106.6,-5],sonda:[105.8,-5.9],java:[104,-7.4],indico:[75,-22],madagascar:[48,-29],durban:[31.9,-30.2,'Durban'],mocambique:[41.2,-15,'Moçambique'],canalmoc:[38.6,-21],
  // costa da África
  cabo:[17.8,-34.9,'Cidade do Cabo'],algoa:[28.6,-34],agulhas:[21,-36],walvis:[13,-23],cunene:[10.8,-17],benguela:[12.7,-12.5,'Benguela'],sumbe:[12.7,-10.7],luanda:[12.9,-8.8,'Luanda'],cabinda:[11.4,-5.6,'Cabinda'],saotome:[5.8,.6],lagos:[3.4,6,'Lagos'],uida:[2.1,5.9,'Uidá'],
  mina:[-1.4,4.4,'Costa da Mina'],palmas:[-7.8,3.6],guine:[-14.6,7.4],bissau:[-17.2,11.4,'Bissau'],dacar:[-18.2,14.6,'Dacar'],caboverde:[-23.2,14.4,'Cabo Verde'],
  // Atlântico da Europa
  marrocos:[-11.5,32.2],canarias:[-19,28.4,'Canárias'],madeira:[-17.2,32.3,'Madeira'],acores:[-26,37.4,'Açores'],lisboa:[-9.8,38.5,'Lisboa'],porto:[-9.3,41.2,'Porto'],vigo:[-9.4,42.2,'Vigo'],finisterra:[-10,43.6],corunha:[-8.5,43.8,'Corunha'],bilbau:[-3.2,43.8,'Bilbau'],
  bordeus:[-2.2,45.5,'Bordéus'],ouessant:[-6.2,48.6],mancha:[-2.8,50],havre:[-.2,49.75,'Le Havre'],southampton:[-1.3,50.4,'Southampton'],dover:[1.4,50.95],roterda:[3.6,52,'Antuérpia e Roterdã'],frisia:[4.4,53.5],hamburgo:[7.9,54.1,'Hamburgo e Bremen'],
  jutlandia:[7.6,56.6],skagen:[10.7,58],kattegat:[11.6,56.6],copenhague:[12.65,55.9,'Copenhague'],oresund:[12.75,55.15],baltico:[14.3,55.1],danzig:[18.9,55,'Danzig'],riga:[21,57.2,'Riga'],oslo:[10.6,59,'Oslo'],gotemburgo:[11.4,57.7,'Gotemburgo'],
  cork:[-8,51.4,'Queenstown'],irlanda:[-6,52],liverpool:[-3.7,53.6,'Liverpool'],
  // meio do Atlântico
  equador:[-29.8,1],nordeste:[-34.6,-4.6],amazonia:[-44,3.4],azul:[-45,41],banco:[-52,42.6],sargaco:[-58,19],guianas:[-47,7],
  // costa do Brasil e do Prata
  belem:[-47.6,.3,'Belém'],saoluis:[-43.8,-1.7,'São Luís'],fortaleza:[-38.2,-3.2,'Fortaleza'],recife:[-34.4,-8.1,'Recife'],salvador:[-38.2,-13.3,'Salvador'],abrolhos:[-37.9,-18],vitoria:[-39.7,-20.5,'Vitória'],cabofrio:[-41.4,-23.4],
  rio:[-43.1,-23.3,'Rio de Janeiro'],santos:[-46.2,-24.3,'Santos'],paranagua:[-48,-25.7,'Paranaguá'],desterro:[-48.1,-27.4,'São Francisco e Desterro'],santamarta:[-48.3,-29],aolargo:[-46.8,-28.6],chui:[-52,-34.8],riogrande:[-51.7,-32.5,'Rio Grande'],montevideu:[-55.6,-35.3,'Montevidéu'],buenosaires:[-57.6,-34.8,'Buenos Aires'],
  // resto da América e Oceania
  novayork:[-73.2,40.2,'Nova York'],hatteras:[-73.8,34.8],florida:[-79.4,27.8],estreito:[-80.4,24.4],havana:[-82.4,23.7,'Havana'],novaorleans:[-88.8,28.6,'Nova Orleans'],yucatan:[-85.3,22.6],nicaragua:[-81.4,15.6],colon:[-79.9,9.7,'Colón'],panama:[-79.4,8.3],
  mardelplata:[-56,-38.8],patagonia:[-62.6,-43.4],magalhaes1:[-68,-52.5],magalhaes2:[-70.9,-53.6],magalhaes3:[-75.4,-52.6],penas:[-76.8,-49],chiloe:[-76.4,-45],arauco:[-74.7,-38],valparaiso:[-72,-33,'Valparaíso'],arica:[-71,-18.6],marcona:[-76.3,-15.9],callao:[-77.6,-12.2,'Callao'],parinas:[-81.9,-6],guaiaquil:[-81.8,-3.4],
  indicosul:[80,-38],perth:[115,-32.2,'Perth'],leeuwin:[114.2,-35.7],otway:[142.6,-39.3],melbourne:[144.6,-38.8,'Melbourne'],promontorio:[146.4,-39.5],bass:[150.7,-38.2],sydney:[151.7,-34,'Sydney'],auckland:[175.2,-36,'Auckland'],ilhas:[174.7,-34.6],norteNZ:[172.4,-33.9]
};
/* caminhos: cada linha é uma sequência de pontos vizinhos, sempre por água */
const LINHAS_DO_MAR=`genova ligure marselha barcelona valencia argel
genova ligure menorca argel alboran gibraltar cadiz saovicente lisboa porto vigo finisterra ouessant mancha southampton
marselha menorca|barcelona menorca|alboran malaga gibraltar
genova elba tirreno napoles palermo trapani sardenha argel|napoles sardenha
trapani canalsicilia malta jonio otranto adriatico ancona veneza|canalsicilia bizerta argel|jonio matapan pireu egeu dardanelos marmara istambul bosforo odessa|matapan creta chipre beirute
malta creta alexandria portsaid beirute|creta portsaid|portsaid suez golfosuez vermelho1 vermelho2 vermelho3 mandeb aden socotra bombaim goa comorim ceilao|socotra ceilao malaca1 malaca2 malaca3 malaca4 singapura annam china1 hongkong formosa fujian xangai nagasaki kyushu kobe yokohama
china1 formosa|fujian kyushu|singapura karimata gaspar banten sonda java indico madagascar durban algoa agulhas cabo|ceilao indico|durban canalmoc mocambique|java perth
cabo walvis cunene benguela sumbe luanda cabinda saotome lagos uida mina palmas guine bissau dacar canarias|saotome palmas|cabo santos|cabo rio|cabo montevideu
luanda rio|luanda salvador|luanda recife|benguela rio|cabinda rio|uida salvador|uida recife|mina recife|mina salvador|bissau amazonia
cadiz marrocos canarias|lisboa madeira canarias|gibraltar cadiz madeira|canarias dacar equador recife|dacar caboverde equador|canarias caboverde amazonia belem saoluis fortaleza nordeste recife|lisboa acores azul novayork|equador nordeste|caboverde nordeste|equador abrolhos
finisterra corunha bilbau bordeus ouessant|finisterra bordeus|finisterra madeira|finisterra acores
ouessant cork azul|cork irlanda liverpool|ouessant irlanda|ouessant banco novayork|cork banco|azul banco
mancha havre dover roterda frisia hamburgo jutlandia skagen gotemburgo kattegat copenhague oresund baltico danzig riga|southampton dover|mancha dover|skagen oslo|skagen kattegat
recife salvador abrolhos vitoria cabofrio rio santos paranagua desterro santamarta riogrande chui montevideu buenosaires|aolargo santamarta|abrolhos cabofrio santos|recife abrolhos|santos aolargo chui|rio aolargo
novayork hatteras florida estreito havana novaorleans|estreito novaorleans|hatteras sargaco guianas nordeste|novayork sargaco|guianas amazonia|florida sargaco|havana yucatan nicaragua colon panama guaiaquil parinas callao marcona arica valparaiso arauco chiloe penas magalhaes3 magalhaes2 magalhaes1 patagonia mardelplata montevideu|marcona valparaiso
cabo indicosul leeuwin otway melbourne promontorio bass sydney norteNZ ilhas auckland|perth leeuwin|madagascar indicosul`;
const KM=(a,b)=>{const r=Math.PI/180,x=(b[0]-a[0])*r*Math.cos((a[1]+b[1])/2*r),y=(b[1]-a[1])*r;return Math.hypot(x,y)*6371};
const VIZINHO={};for(const l of LINHAS_DO_MAR.split(/[|\n]/)){const n=l.trim().split(/\s+/);for(let i=1;i<n.length;i++){(VIZINHO[n[i-1]]??=new Set).add(n[i]);(VIZINHO[n[i]]??=new Set).add(n[i-1])}}
const continente=(x,y)=>x<-30||x>170&&y>50?'América':x>110&&y<-10?'Oceania':y<31.7&&x>-19&&x<34.3||y<37.4&&x>-2.5&&x<11.4||y<35.93&&x>-10&&x<=-2.5||y<12&&x<52?'África':y>=34.4&&x<45&&!(y<42&&x>26.5)?'Europa':'Ásia';
/* O caminho mais curto pelo mar entre dois lugares. O trecho por terra até o porto custa o dobro, por isso quem sai do Vêneto vai a Gênova. */
/* Suez abriu em novembro de 1869 e o Panamá em agosto de 1914. Antes disso, o navio dava a volta. */
const CANAL={'portsaid suez':1870,'colon panama':1915},fechado=(a,b,ano)=>ano&&ano<(CANAL[a+' '+b]||CANAL[b+' '+a]||0),guardaMar={};
function peloMar(a,b,ano){
  const k=[a.lon,a.lat,b.lon,b.lat,ano<1870?1:ano<1915?2:3].join();if(k in guardaMar)return guardaMar[k];
  const A=[a.lon,a.lat],B=[b.lon,b.lat],portos=Object.keys(MAR).filter(n=>MAR[n][2]);
  const perto=c=>{const d=portos.map(n=>[n,KM(c,MAR[n])]).sort((x,y)=>x[1]-y[1]);return new Map(d.filter((x,i)=>!i||x[1]<1600).map(([n,q])=>[n,q*2]))};
  const sai=perto(A),chega=perto(B),custo=new Map(sai),de={},feito=new Set;let fim=null,melhor=Infinity;
  for(;;){let n=null,c=Infinity;for(const[q,v]of custo)if(!feito.has(q)&&v<c){n=q;c=v}
    if(!n||c>=melhor)break;feito.add(n);if(chega.has(n)&&c+chega.get(n)<melhor){melhor=c+chega.get(n);fim=n}
    for(const v of VIZINHO[n]||[]){if(fechado(n,v,ano))continue;const q=c+KM(MAR[n],MAR[v]);if(q<(custo.get(v)??Infinity)){custo.set(v,q);de[v]=n}}}
  if(!fim)return guardaMar[k]=null;
  const c=[];for(let n=fim;n;n=de[n])c.unshift(n);
  return guardaMar[k]={pontos:c.map(n=>MAR[n]),portos:[MAR[c[0]][2],MAR[c[c.length-1]][2]],km:melhor}}
/* Como a pessoa foi? O campo "via" do fato decide. Sem ele: embarcou ou desembarcou, foi de navio. Mudou de continente antes de 1960, também.
   Casar ou morrer num lugar não diz quando a pessoa chegou: aí vale o meio do caminho entre o fato de antes e este. */
function como(de,para){
  if(para.via)return para.via;
  const saiu=/(^|[^s])embarc/.test(limpa(de.texto))||de.tipo==='navio',veio=/desembarc/.test(limpa(para.texto)),a=de.l,b=para.l,longe=KM([a.lon,a.lat],[b.lon,b.lat]);
  if(longe>150&&(saiu||veio))return'mar';
  const ca=continente(a.lon,a.lat),cb=continente(b.lon,b.lat);
  if(ca===cb||longe<700||[ca,cb].sort().join()==='Europa,Ásia'&&Math.min(a.lat,b.lat)>45)return'terra';
  let ano=para.ano>0&&para.ano<9000?para.ano:de.ano;
  if(de.ano>0&&ano>de.ano&&!/\b(cheg|mud[ao]|migr|emigr|imigr|viaj|volt|vem\b|veio\b|vai\b|parte\b)/.test(limpa(para.texto).replace(/por volta/g,'')))ano=(de.ano+ano)/2;
  return!ano||ano<1960?'mar':'ar'}
/* curva suave que passa por todos os pontos */
const curva=q=>{const o=[];for(let i=0;i<q.length-1;i++){const p0=q[i-1]||q[i],p1=q[i],p2=q[i+1],p3=q[i+2]||p2,h=(a,b)=>Math.hypot(b[0]-a[0],b[1]-a[1])||1,d=h(p1,p2),m1=[0,1].map(z=>(p2[z]-p0[z])/(h(p0,p1)+d)*d*.6),m2=[0,1].map(z=>(p3[z]-p1[z])/(d+h(p2,p3))*d*.6);
  for(let j=0;j<12;j++){const u=j/12,u2=u*u,u3=u2*u;o.push([0,1].map(z=>(2*u3-3*u2+1)*p1[z]+(u3-2*u2+u)*m1[z]+(3*u2-2*u3)*p2[z]+(u3-u2)*m2[z]))}}o.push(q[q.length-1]);return o};
