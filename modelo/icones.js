/* Ícones e ladrilho da página. Tudo desenhado aqui: nada vem de fora, nada precisa de internet.
   Cada ícone é o miolo de um SVG de 24 por 24, só com traço. Para trocar um, troque a linha dele. */
const PONTO=(x,y,r=1)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="currentColor" stroke="none"/>`;
const ICO={
  // abas
  arvore:'<path d="M12 21v-8M12 17l-3.5-3M12 15.5l3-2.5"/><path d="M12 3a4.6 4.6 0 0 0-4.5 3.6A4 4 0 0 0 7 14.5h10a4 4 0 0 0-.5-7.9A4.6 4.6 0 0 0 12 3z"/>',
  mapa:'<path d="M3 6.5L9 4l6 2.5L21 4v13.5L15 20l-6-2.5L3 20z"/><path d="M9 4v13.5M15 6.5V20"/>',
  linhas:'<path d="M8 6h13M3 12h11M12 18h9"/><circle cx="6" cy="6" r="2"/><circle cx="16" cy="12" r="2"/><circle cx="10" cy="18" r="2"/>',
  livro:'<path d="M12 6.5C10 4.8 7 4.5 3 5v13.5c4-.5 7-.2 9 1.5 2-1.7 5-2 9-1.5V5c-4-.5-7-.2-9 1.5z"/><path d="M12 6.5V20"/>',
  aberto:'<circle cx="10.5" cy="10.5" r="7.2"/><path d="M15.8 15.8L21 21M8.5 8.9a2.1 2.1 0 1 1 3.1 1.9c-.8.4-1.1.8-1.1 1.5"/>'+PONTO(10.5,14.4,.9),
  distantes:'<path d="M4 20.5C8 15.5 13 10.5 20 5.5"/><path d="M9 15c-3-.7-4.3-2.9-4-5.7 3 .2 4.7 2.3 4 5.7zM13.5 10.6c-2-1.9-1.8-4.8 0-6.9 2 2 2 4.9 0 6.9zM12 12.2c1.5 2.5 4.3 3.2 7 2-.9-2.7-3.8-3.9-7-2z"/>',
  // botões
  busca:'<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.3 15.3L21 21"/>',
  fechar:'<path d="M6 6l12 12M18 6L6 18"/>',mais:'<path d="M12 5v14M5 12h14"/>',menos:'<path d="M5 12h14"/>',
  tudo:'<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>'+PONTO(12,12,1.6),
  anterior:'<path d="M15 5l-7 7 7 7"/>',proxima:'<path d="M9 5l7 7-7 7"/>',
  imprimir:'<path d="M7 9V3.5h10V9M7 17H4V9h16v8h-3"/><path d="M7 14h10v6.5H7z"/>',
  fora:'<path d="M10 5H5v14h14v-5M14 4h6v6M20 4l-9 9"/>',
  // força da prova
  provado:'<path d="M12 2.8l2.3 1.7 2.9-.2.900 2.7 2.4 1.6-.9 2.7.9 2.7-2.4 1.6-.9 2.7-2.9-.2L12 19.8l-2.3-1.7-2.9.2-.9-2.7L3.5 14l.9-2.7-.9-2.7L5.9 7l.9-2.7 2.9.2z"/><path d="M8.3 11.5l2.6 2.6 4.8-5.2"/>',
  certo:'<circle cx="8.5" cy="8" r="3.2"/><circle cx="16.5" cy="9.2" r="2.4"/><path d="M2.8 19c.3-3.7 2.5-5.5 5.7-5.5s5.4 1.8 5.7 5.5M16 14.3c3.1-.1 4.9 1.5 5.3 4.7"/>',
  provavel:'<circle cx="12" cy="12" r="8.2"/><path d="M12 3.8a8.2 8.2 0 0 1 0 16.4z" fill="currentColor"/>',
  familia:'<path d="M3.5 5h17v11h-9L7 20v-4H3.5z"/><path d="M7.5 9h9M7.5 12h5.5"/>',
  pista:'<circle cx="12" cy="12" r="8.5" stroke-dasharray="2.5 3.2"/><path d="M9.6 9.7a2.5 2.5 0 1 1 3.7 2.2c-.9.500-1.3 1-1.3 1.8"/>'+PONTO(12,16.4,1),
  // acontecimentos: os nomes daqui valem no campo "tipo" de um fato
  nascimento:'<path d="M3.5 10h17c0 4.5-3.5 7-8.5 7s-8.5-2.5-8.5-7z"/><path d="M12.5 10c0-3.5 2-5.5 5-5.5 1.9 0 3 2 3 5.5M5 20.5c4.5 1.3 9.5 1.3 14 0M8 16.5l-.8 4.2M16 16.5l.8 4.2"/>',
  batismo:'<path d="M12 3c3 4 4.8 6.3 4.8 9a4.8 4.8 0 0 1-9.6 0c0-2.7 1.8-5 4.8-9z"/><path d="M3.5 20.5c2.8-1.4 5.7-1.4 8.5 0s5.7 1.4 8.5 0"/>',
  casamento:'<circle cx="8.7" cy="14.5" r="5.2"/><circle cx="15.3" cy="14.5" r="5.2"/><path d="M6.7 6.8L8 4.5h1.6l1.3 2.3-2.2 2.3z"/>',
  morte:'<path d="M9 11h6v9.5H9zM6 20.5h12M12 11V9.2"/><path d="M12 2.8c1.7 1.9 2.3 3 2.3 4.1a2.3 2.3 0 0 1-4.6 0c0-1.1.6-2.2 2.3-4.1z"/>',
  navio:'<path d="M3 14h18l-2.5 5.5h-13z"/><path d="M6 14v-3.5h12V14M9 10.5V6h3v4.5M14.5 10.5V7.5M10.5 4c1-1.5 2.5-.2 4-1.5"/>',
  mudanca:'<path d="M4 8.5h16v11H4zM8 8.5v11M16 8.5v11"/><path d="M9 8.5V6a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 6v2.5"/>',
  casa:'<path d="M3.5 11.5L12 4l8.5 7.5M6 9.5v11h12v-11M10 20.5V15h4v5.5"/>',
  terra:'<path d="M12 17V8.5M12 12.5c-3.2 0-5.2-1.7-5.4-5 3.3 0 5.4 1.7 5.4 5zM12 10c.2-3 2-4.6 5.2-4.6 0 3.2-2 4.9-5.2 4.6z"/><path d="M3 20.5C6 18.2 9 17 12 17s6 1.2 9 3.5"/>',
  trabalho:'<path d="M12.5 9L4 18l2.3 2.3L15 11.5"/><path d="M10.5 6.5l3.5-3 6.5 6.5-2.5 3-2.5-1.5L12.5 9z"/>',
  estudo:'<path d="M20 4C12 4 7 9 5.5 18.5M20 4c0 6-4.5 10-11.5 10.5M4.5 21l1-2.5"/>',
  guerra:'<path d="M7.5 3l3 6.5M16.5 3l-3 6.5M7.5 3h9"/><circle cx="12" cy="15" r="5.7"/><path d="M12 12.2l.9 1.8 2 .3-1.5 1.4.4 2-1.8-1-1.8 1 .4-2-1.5-1.4 2-.3z"/>',
  justica:'<path d="M12 4v16.5M8 20.5h8M5 7h14M5 7l-2.7 6.5h5.4zM19 7l-2.7 6.5h5.4z"/>',
  liberdade:'<path d="M10 14.5l-2.5 2.5a3.3 3.3 0 0 1-4.6-4.6L6 9.3M14 9.5L16.5 7a3.3 3.3 0 0 1 4.6 4.6L18 14.7M9.5 6L8.7 3M14.5 18l.8 3M6 6.5L4 5M18 17.5l2 1.5"/>',
  papel:'<path d="M6 3h8.5L19 7.5V21H6z"/><path d="M14.5 3v4.5H19M9 12h7M9 15.5h7"/>',
  // papéis e ficha
  igreja:'<path d="M12 2.5v4.3M10.2 4.3h3.6M6 20.5v-8L12 7l6 5.5v8zM10.2 20.5v-3.7a1.8 1.8 0 0 1 3.6 0v3.7"/>',
  jornal:'<path d="M4 5h13v15H6a2 2 0 0 1-2-2zM17 9h3v9a2 2 0 0 1-2 2h-1M7 8.5h7M7 12h3v4H7zM12.5 12H14M12.5 16H14"/>',
  foto:'<path d="M4 4h16v16H4zM7 7h10v10H7z"/><circle cx="12" cy="10.7" r="1.7"/><path d="M8.8 16.5c.4-1.9 1.5-2.9 3.2-2.9s2.8 1 3.2 2.9"/>',
  lugar:'<path d="M12 21.5c4.5-5 6.8-8.5 6.8-11.5a6.8 6.8 0 0 0-13.6 0c0 3 2.3 6.5 6.8 11.5z"/><circle cx="12" cy="10" r="2.5"/>',
  olho:'<path d="M2.5 12c2.5-4.3 5.7-6.5 9.5-6.5s7 2.2 9.5 6.5c-2.5 4.3-5.7 6.5-9.5 6.5S5 16.3 2.5 12z"/><circle cx="12" cy="12" r="2.8"/>',
  ano:'<path d="M4 5.5h16V20H4zM4 10h16M8 3v4M16 3v4"/>'
};
/* versões miúdas, para o selo ao lado do retrato na árvore */
const MIUDO={provado:'<path d="M6 12.5l4 4 8-9"/>',certo:'<path d="M6 12.5l4 4 8-9"/>',provavel:'<path d="M12 5a7 7 0 0 1 0 14z" fill="currentColor"/><circle cx="12" cy="12" r="7"/>',familia:'<path d="M4 6h16v9.5h-8L8 19.5v-4H4z"/>',pista:'<path d="M8.5 9a3.5 3.5 0 1 1 5.2 3c-1.2.7-1.7 1.4-1.7 2.5"/>'+PONTO(12,18.5,1.6)};
const ico=(n,c='')=>`<svg class="ico ${c}" viewBox="0 0 24 24" aria-hidden="true">${ICO[n]||''}</svg>`;
/* o mesmo ícone dentro de outro SVG, com o centro em x, y */
const icoEm=(miolo,x,y,t,cor,traco=2)=>`<svg x="${x-t/2}" y="${y-t/2}" width="${t}" height="${t}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${traco}" stroke-linecap="round" stroke-linejoin="round" style="color:${cor}" aria-hidden="true">${miolo}</svg>`;

/* Que ícone cabe num texto? Vale a palavra que aparece primeiro. O campo "tipo" do fato manda mais que isto. */
const PALAVRAS={liberdade:/alforri|libert|liberdade/,navio:/embarc|desembarc|navio|vapor|bordo/,casamento:/casa(m|-se|m-se)? com|casamento|matrimonio|noiv/,batismo:/batiz|batis|padrinho|madrinha/,morte:/morre|falec|obito|sepult|enterr/,nascimento:/nasce|nascimento/,guerra:/guerra|soldado|alista|quartel|exercito|batalh/,justica:/processo|inventario|testamento|tribunal|juiz|preso|prisao/,terra:/\blote|\bterra|\broca|fazenda|colonia|\bmato\b|lavoura/,casa:/(compra|constroi|vende|ergue|dona? d)[^.]*\bcasa/,trabalho:/trabalh|oficina|fabrica|\bloja|emprego|marcenaria|oficio|comercio/,estudo:/estud|escola|forma-se|faculdade|aprende a ler|assina/,mudanca:/muda-se|mudam-se|viaja|chega|parte para|volta|vai para|migra/};
const PAPEIS={navio:/bordo|navio|vapor|passage|desembarque/,jornal:/jornal|gazeta|noticia|anuncio/,foto:/foto|retrato|lapide/,igreja:/batis|batiz|paroquia|igreja|curia|diocese/,justica:/inventario|testamento|processo|sentenca/,papel:/./};
const limpa=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const primeira=(regras,texto,padrao)=>{const t=limpa(texto);let melhor=padrao,onde=Infinity;for(const[k,r]of Object.entries(regras)){const i=t.search(r);if(i>=0&&i<onde){onde=i;melhor=k}}return melhor};
const tipoFato=f=>ICO[f.tipo]?f.tipo:primeira(PALAVRAS,f.texto,'papel');
const tipoPapel=d=>{for(const[k,r]of Object.entries(PAPEIS))if(r.test(limpa(d.titulo+' '+(d.onde||''))))return k};

/* Ladrilho hidráulico: o nome da família vira semente, e cada família ganha o seu. O mesmo nome dá sempre o mesmo desenho. */
function ladrilho(nome){
  let h=2166136261;for(const c of nome)h=Math.imul(h^c.codePointAt(0),16777619);
  const r=()=>{h=Math.imul(h^h>>>15,2246822507);h=Math.imul(h^h>>>13,3266489909);return((h^=h>>>16)>>>0)/4294967296},um=a=>a[Math.floor(r()*a.length)];
  const[F,A,B,C]=um([['#ebe6d6','#8f3424','#2c5a4c','#c2902f'],['#e4e8df','#1f4f66','#a5482c','#d0a546'],['#ece7d7','#2c5a4c','#c2902f','#8f3424'],['#e6e6dc','#3b4a55','#a5482c','#c2902f'],['#e3e8e4','#6d2c3f','#2a5f80','#cfa550']]);
  const roda=(n,s,g=0)=>Array.from({length:n},(_,i)=>`<g transform="rotate(${g+i*360/n} 50 50)">${s}</g>`).join('');
  const canto=um([`<path d="M0 0H36A36 36 0 0 1 0 36z" fill="${A}"/><path d="M0 0H25A25 25 0 0 1 0 25z" fill="${F}"/><path d="M0 0H15A15 15 0 0 1 0 15z" fill="${B}"/>`,
    `<path d="M0 0H38L0 38z" fill="${B}"/><path d="M0 0H22L0 22z" fill="${F}"/><path d="M0 0H12L0 12z" fill="${A}"/>`,
    `<path d="M0 0C22 2 32 12 34 34 12 32 2 22 0 0z" fill="${A}"/><path d="M0 0H20C14 8 8 14 0 20z" fill="${C}"/><path d="M6 6C17 8 24 14 26 26 14 24 8 17 6 6z" fill="${F}"/>`]);
  const lado=um([`<path d="M36 0L50 15 64 0z" fill="${B}"/><path d="M43 0L50 7.5 57 0z" fill="${C}"/>`,`<path d="M38 0A12 12 0 0 0 62 0z" fill="${C}"/><path d="M44 0A6 6 0 0 0 56 0z" fill="${A}"/>`,`<path d="M50 0C44 7 44 12 50 18 56 12 56 7 50 0z" fill="${B}"/>`]);
  const meio=um([roda(8,`<path d="M50 50C41 38 42 24 50 16 58 24 59 38 50 50z" fill="${A}"/>`)+roda(8,`<path d="M50 50C47 42 47 34 50 28 53 34 53 42 50 50z" fill="${F}"/>`)+`<circle cx="50" cy="50" r="8" fill="${C}"/>`,
    roda(4,`<path d="M50 50L42 40 50 20 58 40z" fill="${B}"/>`,45)+roda(4,`<path d="M50 50L41 41 50 9 59 41z" fill="${A}"/><path d="M50 50L50 9 59 41z" fill="${C}"/>`)+`<circle cx="50" cy="50" r="6" fill="${F}"/>`,
    roda(4,`<circle cx="50" cy="35" r="14" fill="${A}"/>`)+roda(4,`<circle cx="50" cy="35" r="7.5" fill="${F}"/><circle cx="50" cy="35" r="3.5" fill="${B}"/>`)+`<path d="M50 38L62 50 50 62 38 50z" fill="${C}"/>`,
    roda(2,`<rect x="29" y="29" width="42" height="42" fill="${B}"/>`,0).replace(/rotate\(180/,'rotate(45')+`<circle cx="50" cy="50" r="19" fill="${F}"/>`+roda(8,`<path d="M50 50C46 44 46 38 50 33 54 38 54 44 50 50z" fill="${A}"/>`)+`<circle cx="50" cy="50" r="4.5" fill="${C}"/>`]);
  return`<rect width="100" height="100" fill="${F}"/>${roda(4,canto)}${roda(4,lado)}${meio}`;
}
const ladrilhoUrl=s=>`url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none" viewBox=".4 .4 99.2 99.2" width="100" height="100">${s}</svg>`)}")`;
