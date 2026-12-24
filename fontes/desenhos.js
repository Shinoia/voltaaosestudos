/* ---- desenhos da ajuda ---- */
var DES=(function(){
  var K="#1f2d27",V="#c2410c",Z="#1d4ed8",G="#6b7a72";
  function t(x,y,s,c,a,z){return'<text x="'+x+'" y="'+y+'" fill="'+(c||K)+'" text-anchor="'+(a||"middle")+'" font-size="'+(z||15)+'" font-weight="700">'+s+"</text>"}
  function l(a,b,c,d,k,w,e){return'<line x1="'+a+'" y1="'+b+'" x2="'+c+'" y2="'+d+'" stroke="'+(k||K)+'" stroke-width="'+(w||3)+'"'+(e?' stroke-dasharray="5 5"':"")+"/>"}
  function c(x,y,r,f,k,w){return'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+(f||"none")+'" stroke="'+(k||K)+'" stroke-width="'+(w===undefined?3:w)+'"/>'}
  function p(d,f,k,w){return'<path d="'+d+'" fill="'+(f||"none")+'" stroke="'+(k||K)+'" stroke-width="'+(w===undefined?3:w)+'"/>'}
  function r(x,y,w,h,f,k){return'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+(f||"none")+'" stroke="'+(k||K)+'" stroke-width="3"/>'}
  function tri(h,v,b){return p("M70 40V150H217Z","#fdf6e3","none",0)+l(70,40,70,150,v||K,v?6:3)+l(70,150,217,150,b||K,b?6:3)+l(70,40,217,150,h||K,h?6:3)+p("M70 134H86V150","none",K,2)}
  function m2(){var s="",i,j;for(i=0;i<3;i++)for(j=0;j<4;j++)s+=r(60+j*38,25+i*38,38,38,"#fdf6e3");return s+t(136,160,"4 metros",Z)+t(30,78,"3",Z)+t(30,95,"metros",Z,0,13)}
  function pz(){var s="",i,a,b;for(i=0;i<8;i++){a=i*Math.PI/4-Math.PI/2;b=a+Math.PI/4;s+=p("M80 88L"+(80+66*Math.cos(a)).toFixed(1)+" "+(88+66*Math.sin(a)).toFixed(1)+"A66 66 0 0 1 "+(80+66*Math.cos(b)).toFixed(1)+" "+(88+66*Math.sin(b)).toFixed(1)+"Z",i<3?"#f59e0b":"#fff7e6",K,2)}return s}
  function cem(){var s="",i;for(i=0;i<100;i++)s+='<rect x="'+(20+i%10*14)+'" y="'+(18+Math.floor(i/10)*14)+'" width="12" height="12" fill="'+(i<20?"#f59e0b":"#e7ece8")+'"/>';return s}
  function ondaP(){var d="M20 90",i;for(i=0;i<=200;i+=4)d+="L"+(20+i)+" "+(90-38*Math.sin(i/200*Math.PI*4)).toFixed(1);return p(d,"none",Z,4)}
  function bola(e){return c(120,88,62,"#e0f2fe")+e}
  var lamp=function(x,y){return c(x,y,13,"#fde68a")},cx=l(40,40,40,72)+l(40,104,40,140)+l(28,72,52,72,K,4)+l(33,104,47,104,K,4)+t(16,94,"pilha",G,0,11);
  var D={
  hip:["Triângulo com o canto reto marcado. O lado comprido, inclinado, é a hipotenusa.",tri(V)+t(172,80,"hipotenusa",V)+t(44,100,"cateto",G,0,13)+t(143,170,"cateto",G,0,13)],
  cat:["Triângulo com o canto reto marcado. Os dois lados que encostam nele são os catetos.",tri(0,Z,Z)+t(36,100,"cateto",Z,0,14)+t(143,172,"cateto",Z)+t(172,80,"hipotenusa",G,0,13)],
  tri:["Triângulo com o canto reto marcado com um quadradinho.",tri()+t(120,138,"canto reto",V,0,13)+l(84,143,74,146,V,2)],
  pit:["Triângulo de canto reto com lados 3 e 4. O lado comprido mede 5.",tri(V)+t(50,100,"3",Z,0,20)+t(143,172,"4",Z,0,20)+t(160,84,"5",V,0,20)],
  seno:["Triângulo de canto reto. O canto x está à direita. O lado de frente mede 3 e o comprido mede 5.",tri(0,V)+t(50,100,"3",V,0,20)+t(143,172,"4",G,0,16)+t(160,84,"5",K,0,20)+t(184,144,"x",V,0,18)+t(36,60,"de frente",V,0,12)],
  coss:["Triângulo de canto reto. O canto x está à direita. O lado encostado mede 4 e o comprido mede 5.",tri(0,0,Z)+t(50,100,"3",G,0,16)+t(120,172,"4  encostado",Z,0,16)+t(160,84,"5",K,0,20)+t(184,144,"x",V,0,18)],
  tang:["Triângulo de canto reto. O canto x está à direita. O lado de frente mede 3 e o encostado mede 4.",tri(0,V,Z)+t(50,100,"3",V,0,20)+t(143,172,"4",Z,0,20)+t(160,84,"5",G,0,16)+t(184,144,"x",V,0,18)],
  ang:["Duas linhas que se encontram numa ponta. A abertura entre elas é o ângulo.",l(40,140,215,140)+l(40,140,175,40)+p("M95 140A55 55 0 0 0 84 107","none",V,4)+t(142,122,"abertura",V)],
  reto:["Canto reto, com 90 graus.",l(70,30,70,140)+l(70,140,200,140)+p("M70 118H92V140","none",V,3)+t(130,110,"90 graus",V)],
  agudo:["Abertura pequena, menor que 90 graus.",l(40,140,210,140)+l(40,140,190,75)+p("M110 140A70 70 0 0 0 104 112","none",V,4)+t(166,128,"pequena",V)],
  obtuso:["Abertura grande, maior que 90 graus.",l(110,140,220,140)+l(110,140,40,45)+p("M150 140A40 40 0 0 0 86 108","none",V,4)+t(155,95,"grande",V)],
  tric:["Triângulo, com três lados.",p("M120 25L205 145H35Z","#fdf6e3")+t(62,85,"1",V)+t(180,85,"2",V)+t(120,166,"3",V)],
  vert:["Triângulo com as três pontas marcadas. Cada ponta é um vértice.",p("M120 35L200 140H40Z","#fdf6e3")+c(120,35,7,V,V)+c(200,140,7,V,V)+c(40,140,7,V,V)+t(120,20,"vértice",V)+t(40,165,"vértice",V)+t(200,165,"vértice",V)],
  ret:["Retângulo, com quatro lados e quatro cantos retos.",r(40,40,160,95,"#fdf6e3")],
  quad:["Quadrado com 5 fileiras de 5 quadradinhos. São 25 ao todo.",(function(){var s="",i,j;for(i=0;i<5;i++)for(j=0;j<5;j++)s+=r(60+j*24,14+i*24,24,24,"#fdf6e3");return s})()+t(120,158,"5",V,0,18)+t(42,80,"5",V,0,18)+t(212,80,"25",Z,0,20)],
  m2:["Chão de 3 metros por 4 metros, coberto com 12 quadrados.",m2()],
  per:["Terreno com 10 metros de frente e 20 metros de lado. A linha em volta é o perímetro.",r(45,40,150,90,"#fdf6e3",V)+t(120,30,"20",K,0,17)+t(120,152,"20",K,0,17)+t(28,92,"10",K,0,17)+t(214,92,"10",K,0,17)+t(120,92,"some a volta",V,0,14)],
  circ:["Círculo. A linha da volta é a circunferência e a parte de dentro é o círculo.",c(110,88,62,"#fdf6e3",V,5)+t(110,93,"círculo",K)+t(110,168,"a linha é a circunferência",V,0,13)],
  raio:["Círculo com uma linha do meio até a borda, que é o raio.",c(120,88,66,"#fdf6e3")+l(120,88,186,88,V,5)+c(120,88,4,K)+t(154,78,"raio",V)+t(100,108,"centro",G,0,12)],
  diam:["Círculo com uma linha de um lado ao outro, passando pelo meio. É o diâmetro.",c(120,88,66,"#fdf6e3")+l(54,88,186,88,V,5)+c(120,88,4,K)+t(120,76,"diâmetro",V)],
  cil:["Cilindro, com a forma de uma lata.",p("M75 45V130A45 16 0 0 0 165 130V45","#fdf6e3")+'<ellipse cx="120" cy="45" rx="45" ry="16" fill="#fff" stroke="'+K+'" stroke-width="3"/>'],
  cubo:["Caixa, com comprimento, largura e altura.",p("M60 60H140V140H60ZM60 60L95 30H175L140 60M175 30V110L140 140","#fdf6e3")+t(100,160,"comprimento",V,0,13)+t(190,138,"largura",Z,0,13)+t(30,104,"altura",G,0,13)],
  pizza:["Pizza cortada em 8 fatias, com 3 fatias pintadas.",pz()+t(195,72,"3",V,0,28)+l(175,84,215,84)+t(195,112,"8",Z,0,28)+t(195,140,"pegou 3 de 8",G,0,12)],
  balanca:["Balança equilibrada. De um lado, x e 3. Do outro, 10.",l(120,50,120,145,K,5)+l(85,147,155,147,K,5)+l(45,55,195,55,K,5)+r(22,76,30,28,"#fed7aa")+t(37,96,"x",V,0,18)+r(56,76,30,28,"#e7ece8")+t(71,96,"3")+l(15,106,93,106)+r(172,76,42,28,"#e7ece8")+t(193,96,"10")+l(154,106,232,106)+l(54,57,54,76,G,2)+l(193,57,193,76,G,2)],
  cem:["Cem quadradinhos, com 20 pintados. É 20 por cento.",cem()+t(200,70,"20",V,0,24)+t(200,92,"de cada",G,0,13)+t(200,114,"100",K,0,20)],
  dado:["Dado com o número 4 para cima. Há seis lados.",r(35,45,80,80,"#fff")+c(55,65,7,K)+c(95,65,7,K)+c(55,105,7,K)+c(95,105,7,K)+t(178,72,"1",V,0,26)+l(160,82,196,82)+t(178,110,"6",Z,0,26)],
  conj:["Dois círculos que se cruzam: café e chá. No meio ficam os dois.",c(90,85,58,"#fde68a","#92600a")+'<circle cx="150" cy="85" r="58" fill="#bfdbfe" fill-opacity=".7" stroke="'+Z+'" stroke-width="3"/>'+t(62,90,"café")+t(180,90,"chá")+t(120,82,"os",V,0,13)+t(120,98,"dois",V,0,13)+t(120,166,"o meio é a interseção",V,0,13)],
  rampa:["Gráfico com uma linha reta que sobe.",l(40,20,40,145)+l(40,145,215,145)+l(40,130,200,35,Z,5)+l(100,95,140,95,V,3,1)+l(140,95,140,71,V,3,1)+t(120,112,"1 passo",V,0,12)+t(166,88,"sobe",V,0,12)],
  parab:["Gráfico com uma curva em forma de U.",l(120,15,120,160,G,2)+l(30,140,210,140,G,2)+p("M55 25Q120 255 185 25","none",Z,5)],
  eixos:["Gráfico. A linha deitada é o eixo x. A linha em pé é o eixo y.",l(60,20,60,140,Z,4)+l(60,140,215,140,V,4)+t(140,162,"eixo x, deitado",V,0,13)+t(98,28,"eixo y, em pé",Z,"start",13)+c(150,75,5,K)+l(150,140,150,75,G,2,1)+l(60,75,150,75,G,2,1)],
  reta:["Linha com números. À esquerda do zero ficam os negativos.",l(15,80,225,80)+[-3,-2,-1,0,1,2,3].map(function(n,i){var x=30+i*30;return l(x,72,x,88,K,2)+t(x,110,n,n<0?V:K)}).join("")+t(58,55,"negativos",V,0,13)+t(180,55,"positivos",K,0,13)],
  cel:["Célula, com a membrana em volta e o núcleo no meio.",'<ellipse cx="105" cy="85" rx="85" ry="60" fill="#fdf6e3" stroke="'+V+'" stroke-width="5"/>'+c(105,85,24,"#bfdbfe",Z)+t(105,90,"núcleo",Z,0,11)+t(105,168,"a linha em volta é a membrana",V,0,13)],
  foto:["Planta recebendo luz do sol, água e gás carbônico, e soltando oxigênio.",c(40,34,18,"#fde047","#b45309")+l(60,46,92,66,"#b45309",3,1)+t(40,72,"luz",K,0,12)+p("M120 150V80","none","#3f6212",5)+p("M120 95Q85 90 82 62Q118 62 120 95ZM120 84Q155 78 160 48Q122 50 120 84Z","#86c06c","#3f6212")+l(60,152,190,152,"#7c4a1e",5)+t(52,140,"água",Z,0,13)+t(204,40,"solta",G,0,12)+t(204,55,"oxigênio",Z,0,12)+t(204,100,"pega gás",G,0,12)+t(204,115,"carbônico",K,0,12)],
  atomo:["Átomo, com o núcleo no meio e os elétrons em volta.",'<ellipse cx="120" cy="82" rx="85" ry="32" fill="none" stroke="'+G+'" stroke-width="2"/><ellipse cx="120" cy="82" rx="32" ry="68" fill="none" stroke="'+G+'" stroke-width="2"/>'+c(120,82,15,V,V)+c(205,82,6,Z,Z)+c(35,82,6,Z,Z)+c(120,14,6,Z,Z)+t(158,108,"núcleo",V,0,13)+t(196,126,"elétron",Z,0,13)],
  agua:["Molécula de água: um oxigênio no meio e dois hidrogênios.",c(120,75,36,"#fca5a5")+c(68,118,24,"#fff")+c(172,118,24,"#fff")+t(120,81,"O",K,0,20)+t(68,124,"H",K,0,17)+t(172,124,"H",K,0,17)],
  ph:["Régua do pH, de 0 a 14. À esquerda é ácido, no meio é neutro e à direita é base.",'<rect x="15" y="65" width="98" height="26" fill="#fca5a5"/><rect x="113" y="65" width="14" height="26" fill="#bbf7d0"/><rect x="127" y="65" width="98" height="26" fill="#bfdbfe"/>'+t(22,112,"0")+t(120,112,"7")+t(216,112,"14")+t(62,52,"ácido",V)+t(120,140,"neutro",K,0,13)+t(178,52,"base",Z)],
  serie:["Duas lâmpadas no mesmo fio, uma depois da outra.",cx+l(40,40,87,40)+l(113,40,157,40)+l(183,40,210,40)+l(210,40,210,140)+l(210,140,40,140)+lamp(100,40)+lamp(170,40)+t(130,95,"um caminho só",V,0,14)],
  paralelo:["Duas lâmpadas, cada uma no próprio fio.",cx+l(40,40,205,40)+l(40,140,205,140)+l(125,40,125,77)+l(125,103,125,140)+l(205,40,205,77)+l(205,103,205,140)+lamp(125,90)+lamp(205,90)+t(140,162,"um caminho para cada",V,0,14)],
  onda:["Onda. A altura é a amplitude. A distância entre dois topos é o comprimento de onda.",l(20,90,220,90,G,2,1)+ondaP()+l(45,90,45,52,V,4)+t(74,80,"altura",V,0,12)+l(45,38,145,38,K,3)+l(45,32,45,44)+l(145,32,145,44)+t(95,27,"comprimento de onda",K,0,12)],
  lat:["Globo com a linha do Equador deitada no meio. Para cima é norte, para baixo é sul.",bola(l(58,88,182,88,V,4)+t(120,60,"norte")+t(120,126,"sul")+t(206,93,"Equador",V,0,12))],
  lon:["Globo com a linha de Greenwich em pé. À esquerda é oeste, à direita é leste.",bola(l(120,26,120,150,V,4)+t(88,93,"oeste",K,0,14)+t(152,93,"leste",K,0,14)+t(120,168,"Greenwich",V,0,13))]};
  return D})();
function figura(k,pai){var d=DES[k];if(!d)return;var s=el("div","","fig",pai);s.setAttribute("role","img");s.setAttribute("aria-label","Desenho: "+d[0]);s.innerHTML='<svg viewBox="0 0 240 178" aria-hidden="true">'+d[1]+"</svg>"}
