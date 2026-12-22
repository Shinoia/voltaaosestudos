// Cada pergunta: [pergunta, resposta certa, errada, errada, explicação]. O site embaralha as respostas.
var LICOES = [
{s:5,m:"mat",t:"Como os números funcionam",x:["Cada algarismo vale conforme o lugar onde está. Da direita para a esquerda: unidade, dezena, centena, milhar.","No número 352, o 3 vale 300, o 5 vale 50 e o 2 vale 2."],e:"Uma nota de R$ 100, cinco de R$ 10 e duas moedas de R$ 1 dão R$ 152.",q:[
["No número 748, quanto vale o 4?","40","4","400","O 4 está no lugar das dezenas, então vale 40."],
["Como se escreve duzentos e cinco?","205","2005","250","São 2 centenas, nenhuma dezena e 5 unidades."],
["Qual número é maior?","1.020","1.002","999","1.020 e 1.002 têm mil, mas 20 é maior que 2."],
["3 centenas e 7 unidades formam qual número?","307","37","370","300 + 7 = 307. O zero guarda o lugar das dezenas."]]},
{s:5,m:"mat",t:"Somar e subtrair",x:["Somar é juntar. Subtrair é tirar ou achar a diferença.","Na conta armada, coloque unidade embaixo de unidade e dezena embaixo de dezena. Comece pela direita.","Quando a soma passa de 9, vai 1 para a coluna seguinte."],e:"Você pagou R$ 50 numa compra de R$ 32. O troco é 50 - 32 = 18 reais.",q:[
["Quanto é 47 + 35?","82","72","712","7 + 5 = 12: fica 2 e vai 1. Depois 4 + 3 + 1 = 8. Resultado: 82."],
["Quanto é 100 - 64?","36","46","44","100 - 64 = 36. Confira somando: 64 + 36 = 100."],
["Arroz R$ 28 e feijão R$ 9. Qual o total?","R$ 37","R$ 36","R$ 47","28 + 9 = 37."],
["Você tinha 80 ovos e vendeu 25. Quantos sobraram?","55","65","45","Vendeu, então tira: 80 - 25 = 55."]]},
{s:5,m:"mat",t:"Multiplicar",x:["Multiplicar é somar o mesmo número várias vezes.","4 × 3 é o mesmo que 3 + 3 + 3 + 3.","A ordem não muda o resultado: 4 × 3 e 3 × 4 dão 12."],e:"Uma caixa de leite tem 12 litros. Em 3 caixas há 3 × 12 = 36 litros.",q:[
["Quanto é 7 × 8?","56","54","63","7 × 8 = 56."],
["5 pacotes com 6 pães cada. Quantos pães?","30","11","25","5 × 6 = 30."],
["Quanto é 23 × 10?","230","2.300","33","Para multiplicar por 10, coloque um zero no fim: 23 × 10 = 230."],
["Quanto é 14 × 3?","42","32","17","3 × 10 = 30 e 3 × 4 = 12. Depois 30 + 12 = 42."]]},
{s:5,m:"mat",t:"Dividir",x:["Dividir é repartir em partes iguais.","A divisão desfaz a multiplicação. Como 4 × 5 = 20, então 20 ÷ 4 = 5.","Quando não dá certinho, sobra o resto."],e:"R$ 60 divididos entre 3 pessoas: 60 ÷ 3 = 20 reais para cada uma.",q:[
["Quanto é 36 ÷ 4?","9","8","6","36 ÷ 4 = 9, porque 4 × 9 = 36."],
["24 balas para 6 crianças. Quantas para cada uma?","4","6","3","24 ÷ 6 = 4."],
["Dividindo 17 por 5, qual é o resto?","2","3","1","5 × 3 = 15. De 15 até 17 sobram 2."],
["Uma compra de R$ 90 em 3 vezes iguais. Quanto é cada parcela?","R$ 30","R$ 27","R$ 45","90 ÷ 3 = 30."]]},
{s:5,m:"mat",t:"Frações",x:["Fração é parte de um inteiro.","O número de baixo diz em quantas partes iguais dividiu. O de cima diz quantas partes você pegou.","Para somar frações com o mesmo número embaixo, some só os de cima."],e:"Pizza cortada em 8 pedaços. Você comeu 3. Comeu 3/8 da pizza.",q:[
["Bolo em 4 partes iguais. Você comeu 1. Que fração comeu?","1/4","4/1","3/4","Uma parte de quatro: 1/4."],
["Metade de 50 é quanto?","25","20","30","Metade é dividir por 2: 50 ÷ 2 = 25."],
["Quanto é 2/7 + 3/7?","5/7","5/14","6/7","O 7 continua. Some só os de cima: 2 + 3 = 5."],
["Qual pedaço é maior?","1/2","1/3","1/8","Quanto mais partes, menor cada pedaço. Metade é o maior."]]},
{s:5,m:"mat",t:"Vírgula e dinheiro",x:["A vírgula separa o inteiro da parte menor que 1.","Em R$ 4,50 temos 4 reais inteiros e 50 centavos.","Para somar ou subtrair, coloque vírgula embaixo de vírgula."],e:"Café R$ 3,50 mais pão R$ 1,20 dá R$ 4,70.",q:[
["Quanto é 2,50 + 1,75?","4,25","3,25","4,75","2,50 + 1,75 = 4,25."],
["Qual valor é maior?","R$ 3,50","R$ 3,05","R$ 2,99","Os dois primeiros têm 3 reais, mas 50 centavos é mais que 5."],
["Pagou R$ 10,00 em algo de R$ 6,40. Qual o troco?","R$ 3,60","R$ 4,60","R$ 4,40","10,00 - 6,40 = 3,60."],
["2 refrigerantes de R$ 4,50 custam quanto?","R$ 9,00","R$ 8,50","R$ 8,00","2 × 4,50 = 9,00."]]},

{s:6,m:"mat",t:"Números negativos",x:["Número negativo é menor que zero. Leva o sinal de menos na frente.","Quanto mais longe do zero para o lado negativo, menor é o número. -10 é menor que -2.","Saldo negativo no banco é dívida."],e:"Faz 2 graus e a temperatura cai 5. Fica -3 graus.",q:[
["Qual temperatura é mais fria?","-8 graus","-3 graus","0 grau","-8 está mais longe abaixo do zero, então é o menor."],
["Saldo de R$ 20. Saiu uma conta de R$ 50. Qual o saldo?","-R$ 30","R$ 30","-R$ 70","20 - 50 = -30. Ficou devendo 30."],
["Quanto é -4 + 9?","5","-5","13","Deve 4 e recebe 9. Paga e sobra: -4 + 9 = 5."],
["Quanto é -3 - 2?","-5","-1","5","Já devia 3 e gastou mais 2: -3 - 2 = -5."]]},
{s:6,m:"mat",t:"Qual conta faço primeiro?",x:["Primeiro, o que está entre parênteses.","Depois, multiplicação e divisão.","Por último, soma e subtração, da esquerda para a direita."],e:"2 + 3 × 4: primeiro 3 × 4 = 12. Depois 2 + 12 = 14.",q:[
["Quanto é 5 + 2 × 3?","11","21","10","Primeiro 2 × 3 = 6. Depois 5 + 6 = 11."],
["Quanto é (5 + 2) × 3?","21","11","30","O parêntese vem antes: 5 + 2 = 7. Depois 7 × 3 = 21."],
["Quanto é 20 - 12 ÷ 4?","17","2","5","Primeiro 12 ÷ 4 = 3. Depois 20 - 3 = 17."],
["Comprou 3 pães de R$ 2 e um leite de R$ 6. Qual conta serve?","3 × 2 + 6","3 + 2 × 6","3 × (2 + 6)","3 × 2 = 6 dos pães. Depois soma o leite: 6 + 6 = 12."]]},
{s:6,m:"mat",t:"Razão e proporção",x:["Razão compara dois números por divisão.","Proporção é quando as duas coisas crescem juntas, no mesmo ritmo. Se dobra uma, dobra a outra."],e:"Um copo de arroz pede 2 de água. Com 3 copos de arroz, são 6 de água.",q:[
["1 copo de arroz pede 2 de água. E 4 copos?","8 de água","6 de água","4 de água","4 × 2 = 8."],
["Receita para 5 pessoas usa 2 ovos. E para 10 pessoas?","4 ovos","7 ovos","5 ovos","Dobrou o número de pessoas, dobra os ovos: 2 × 2 = 4."],
["Um carro faz 10 km com 1 litro. Quanto faz com 6 litros?","60 km","16 km","600 km","6 × 10 = 60."],
["Numa sala há 10 homens e 20 mulheres. Para cada homem há quantas mulheres?","2","10","3","20 ÷ 10 = 2."]]},
{s:6,m:"mat",t:"Regra de três",x:["Serve para achar um valor que falta quando as coisas são proporcionais.","Jeito simples: descubra quanto vale 1. Depois multiplique pela quantidade que você quer."],e:"3 kg de batata custam R$ 15. Um quilo custa 15 ÷ 3 = 5 reais. Então 7 kg custam 7 × 5 = 35 reais.",q:[
["2 kg de carne custam R$ 60. Quanto custam 5 kg?","R$ 150","R$ 120","R$ 300","60 ÷ 2 = 30 por quilo. 5 × 30 = 150."],
["4 cadernos custam R$ 32. Quanto custam 3?","R$ 24","R$ 28","R$ 31","32 ÷ 4 = 8 cada. 3 × 8 = 24."],
["Em 2 horas, um ônibus anda 100 km. Quanto anda em 3 horas, no mesmo ritmo?","150 km","200 km","103 km","100 ÷ 2 = 50 por hora. 3 × 50 = 150."],
["Costura 6 peças em 3 dias. Quantas em 10 dias?","20","18","13","6 ÷ 3 = 2 por dia. 10 × 2 = 20."]]},
{s:6,m:"mat",t:"Porcentagem",x:["Por cento quer dizer: de cada 100.","50% é metade. 25% é a quarta parte. 10% é dividir por 10.","Sabendo 10%, você acha outros: 20% é o dobro de 10%."],e:"Desconto de 10% em R$ 80: 80 ÷ 10 = 8. Você paga 80 - 8 = 72 reais.",q:[
["Quanto é 50% de 60?","30","50","10","50% é metade: 60 ÷ 2 = 30."],
["Quanto é 10% de 250?","25","10","2,50","250 ÷ 10 = 25."],
["Blusa de R$ 100 com 30% de desconto. Quanto paga?","R$ 70","R$ 30","R$ 97","30% de 100 é 30. 100 - 30 = 70."],
["Quanto é 20% de 40?","8","4","20","10% de 40 é 4. O dobro: 4 × 2 = 8."]]},
{s:6,m:"mat",t:"Equação: achar o número escondido",x:["Na equação, a letra x é um número que não sabemos ainda.","O sinal de igual é uma balança. O que fizer de um lado, faça do outro.","Para desfazer uma soma, subtraia. Para desfazer uma multiplicação, divida."],e:"x + 5 = 12. Tire 5 dos dois lados: x = 7.",q:[
["x + 3 = 10. Quanto vale x?","7","13","3","10 - 3 = 7."],
["x - 4 = 6. Quanto vale x?","10","2","24","Para desfazer o menos, some: 6 + 4 = 10."],
["2x = 18 (duas vezes x). Quanto vale x?","9","16","36","18 ÷ 2 = 9."],
["2x + 1 = 11. Quanto vale x?","5","6","10","Tire 1: 11 - 1 = 10. Divida por 2: 10 ÷ 2 = 5."]]},

{s:7,m:"mat",t:"Potência",x:["Potência é multiplicar um número por ele mesmo.","5² se lê cinco ao quadrado: é 5 × 5.","2³ se lê dois ao cubo: é 2 × 2 × 2. O número pequeno diz quantas vezes ele aparece."],e:"Um piso de 4 por 4 lajotas tem 4² = 16 lajotas.",q:[
["Quanto é 6²?","36","12","62","6 × 6 = 36."],
["Quanto é 2³?","8","6","9","2 × 2 × 2 = 8."],
["Quanto é 10²?","100","20","1.000","10 × 10 = 100."],
["5 × 5 × 5 é o mesmo que:","5³","3⁵","5²","O 5 aparece 3 vezes, então é 5³."]]},
{s:7,m:"mat",t:"Raiz quadrada",x:["A raiz quadrada desfaz o quadrado.","Pergunte: qual número vezes ele mesmo dá este?","O sinal é √."],e:"√25 é 5, porque 5 × 5 = 25.",q:[
["Quanto é √49?","7","9","24","7 × 7 = 49."],
["Quanto é √81?","9","8","40","9 × 9 = 81."],
["Um quarto quadrado tem 16 metros quadrados. Quanto mede cada lado?","4 metros","8 metros","2 metros","4 × 4 = 16."],
["√30 fica entre quais números?","5 e 6","6 e 7","14 e 16","5 × 5 = 25 e 6 × 6 = 36. O 30 está no meio."]]},
{s:7,m:"mat",t:"Contas com letras",x:["A letra guarda o lugar de um número.","3x quer dizer 3 vezes x.","Só junte termos iguais: x com x, número com número."],e:"Se cada bolo custa x, 2 bolos mais 3 bolos: 2x + 3x = 5x.",q:[
["Quanto é 4x + 2x?","6x","8x","6","4 + 2 = 6. A letra continua: 6x."],
["Se x vale 5, quanto é 3x?","15","35","8","3x é 3 vezes x: 3 × 5 = 15."],
["Simplifique: 5a + 2 + 3a","8a + 2","10a","8a + 5","Junte só os que têm letra: 5a com 3a dá 8a. O 2 fica separado."],
["Corrida de táxi: R$ 6 fixos mais R$ 3 por km. Qual conta serve para x km?","6 + 3x","9x","6x + 3","O valor fixo entra uma vez. Os 3 reais multiplicam os km."]]},
{s:7,m:"mat",t:"Equação com x dos dois lados",x:["Junte todos os x de um lado e os números do outro.","Tire a mesma quantidade dos dois lados para manter a balança igual.","No fim, divida para achar um x só."],e:"3x = x + 8. Tire x dos dois lados: 2x = 8. Divida por 2: x = 4.",q:[
["5x = 3x + 10. Quanto vale x?","5","10","2","Tire 3x dos dois lados: sobra 2x igual a 10. 10 ÷ 2 = 5."],
["4x + 2 = 2x + 8. Quanto vale x?","3","5","6","Tire 2x e tire 2: sobra 2x igual a 6. 6 ÷ 2 = 3."],
["3(x + 1) = 12. Quanto vale x?","3","4","11","Divida por 3: 12 ÷ 3 = 4. Então x mais 1 é 4. E 4 - 1 = 3."],
["O dobro de um número mais 6 dá 20. Qual é o número?","7","13","10","20 - 6 = 14. A metade: 14 ÷ 2 = 7."]]},
{s:7,m:"mat",t:"Ângulos e triângulos",x:["Ângulo é a abertura entre duas linhas. Medimos em graus.","O ângulo reto tem 90 graus, como o canto de uma folha. Menor que 90 é agudo. Entre 90 e 180 é obtuso.","Os três ângulos de um triângulo sempre somam 180 graus."],e:"Triângulo com ângulos de 60 e 70 graus: 60 + 70 = 130. O terceiro é 180 - 130 = 50 graus.",q:[
["Quantos graus tem o canto de uma folha de papel?","90","45","180","É o ângulo reto, de 90 graus."],
["Um ângulo de 120 graus é:","obtuso","agudo","reto","É maior que 90 e menor que 180, então é obtuso."],
["Triângulo com ângulos de 90 e 30 graus. Qual é o terceiro?","60 graus","70 graus","120 graus","90 + 30 = 120. Depois 180 - 120 = 60."],
["Triângulo com os três lados iguais tem três ângulos iguais. Quanto mede cada um?","60 graus","90 graus","45 graus","180 ÷ 3 = 60."]]},
{s:7,m:"mat",t:"Perímetro e área",x:["Perímetro é a medida da volta toda: some todos os lados.","Área é o espaço de dentro. No retângulo, multiplique comprimento por largura.","No triângulo, faça base vezes altura e divida por 2."],e:"Sala de 5 por 3 metros. Volta: 5 + 3 + 5 + 3 = 16 metros. Área: 5 × 3 = 15 metros quadrados.",q:[
["Quarto de 4 por 3 metros. Quantos metros quadrados de piso?","12","14","7","Piso cobre o chão, então é área: 4 × 3 = 12."],
["Terreno de 10 por 20 metros. Quantos metros de cerca para a volta toda?","60","200","30","10 + 20 + 10 + 20 = 60."],
["Triângulo com base 6 e altura 4. Qual a área?","12","24","10","6 × 4 = 24. Depois 24 ÷ 2 = 12."],
["Para saber quanta tinta usar numa parede, você calcula:","a área","o perímetro","o ângulo","A tinta cobre a superfície, e superfície é área."]]},

{s:5,m:"por",t:"Letras, sons e sílabas",x:["Sílaba é o pedaço da palavra que sai de uma vez só na fala.","Bata uma palma para cada pedaço: ca-sa tem 2 palmas.","Vogais: a, e, i, o, u. Toda sílaba tem pelo menos uma vogal."],e:"Janela: ja-ne-la, 3 sílabas.",q:[
["Quantas sílabas tem a palavra panela?","3","2","6","pa-ne-la: três pedaços."],
["Como se separa a palavra carro?","car-ro","ca-rro","carr-o","RR sempre se separa: um R para cada lado."],
["Qual palavra tem 2 sílabas?","mesa","sol","cadeira","me-sa tem 2. Sol tem 1. Ca-dei-ra tem 3."],
["Como se separa a palavra galinha?","ga-li-nha","ga-lin-ha","gal-inha","NH nunca se separa."]]},
{s:5,m:"por",t:"Frase e pontuação",x:["Frase é uma mensagem com sentido completo. Começa com letra maiúscula.","Ponto final (.) termina uma afirmação. Interrogação (?) faz pergunta. Exclamação (!) mostra emoção.","Nomes de pessoas e lugares também começam com maiúscula."],e:"Você vem almoçar? Venho. Que bom!",q:[
["Qual ponto vai no fim de: Onde você mora","?","!",".","É uma pergunta."],
["Qual frase está escrita certo?","Maria foi à feira.","maria foi à feira.","Maria foi à Feira","Começa com maiúscula, tem ponto final, e feira é palavra comum."],
["Qual frase mostra susto?","Cuidado com o fogo!","O fogo está baixo.","O fogo acendeu?","A exclamação mostra emoção."],
["Qual destas é uma frase completa?","O ônibus chegou.","De manhã no","A casa da","Só a primeira passa uma mensagem inteira."]]},
{s:5,m:"por",t:"Substantivo: o nome das coisas",x:["Substantivo é a palavra que dá nome: pessoa, lugar, coisa, animal, sentimento.","Comum serve para todos: cidade, mulher. Próprio é de um só e leva maiúscula: Santos, Ana.","Pode mudar para o plural: casa, casas. Pão, pães."],e:"Em \"Ana comprou café\", Ana e café são substantivos.",q:[
["Qual palavra é substantivo?","mesa","correr","bonito","Mesa é nome de coisa."],
["Qual é substantivo próprio?","Brasil","país","rua","Brasil é o nome de um país só."],
["Qual é o plural de pão?","pães","pãos","pões","Pão faz pães no plural."],
["Qual é o plural de papel?","papéis","papels","papeles","Muitas palavras com -el fazem -éis: papel, papéis."]]},
{s:5,m:"por",t:"Artigo e adjetivo",x:["Artigo vem antes do nome: o, a, os, as, um, uma, uns, umas.","Adjetivo diz como a coisa é: bonito, caro, velho.","Os dois acompanham o nome: a casa nova, os carros novos."],e:"Uma comida gostosa: uma é artigo, comida é nome, gostosa é adjetivo.",q:[
["Em \"o gato preto\", qual é o adjetivo?","preto","gato","o","Preto diz como o gato é."],
["Complete: As flores ___","amarelas","amarela","amarelos","Flores é feminino e plural, então amarelas."],
["Qual destas é artigo?","uma","casa","linda","Uma vem antes do nome."],
["Qual frase está certa?","Comprei dois copos novos.","Comprei dois copo novo.","Comprei dois copos novo.","Tudo que acompanha copos vai para o plural."]]},
{s:5,m:"por",t:"Verbo: ação e tempo",x:["Verbo mostra ação, estado ou fenômeno: correr, estar, chover.","Passado já aconteceu: cantei. Presente é agora: canto. Futuro ainda vai acontecer: cantarei.","Cuidado: cantaram é passado. Cantarão é futuro."],e:"Ontem eu trabalhei. Hoje eu trabalho. Amanhã eu trabalharei.",q:[
["Qual palavra é verbo?","vender","loja","vendedor","Vender é ação."],
["\"Eu comprei pão.\" Em que tempo está?","passado","presente","futuro","Comprei já aconteceu."],
["Complete: Amanhã eles ___","viajarão","viajaram","viajou","Amanhã é futuro: viajarão, com -ão."],
["Complete: Ontem eles ___ tarde.","chegaram","chegarão","chegam","Ontem é passado: chegaram, com -am."]]},
{s:5,m:"por",t:"Sílaba forte e acento",x:["Toda palavra de duas ou mais sílabas tem uma mais forte. Em café, é fé.","O acento agudo (´) abre o som: café. O circunflexo (^) fecha: você.","Se a força está na antepenúltima sílaba, a palavra sempre leva acento: médico, ônibus."],e:"Sabiá é o pássaro. Sabia é do verbo saber. O acento muda tudo.",q:[
["Qual é a sílaba forte de cadeira?","dei","ca","ra","Falamos ca-DEI-ra."],
["Qual está escrita certo?","médico","medico","medíco","A força está em mé, a antepenúltima: leva acento."],
["Complete: Minha ___ faz bolo. (mãe da minha mãe)","avó","avô","avo","Avó, som aberto, é a mulher. Avô é o homem."],
["Qual palavra NÃO leva acento?","mesa","onibus","cafe","As outras são ônibus e café."]]},

{s:6,m:"por",t:"Pronomes",x:["Pronome fica no lugar do nome, para não repetir.","Eu, tu, ele, ela, nós, vós, eles, elas fazem a ação.","Meu, seu, nosso mostram de quem é. Este está perto de quem fala. Aquele está longe."],e:"Ana saiu. Ela volta logo. Ela está no lugar de Ana.",q:[
["\"Pedro chegou. ___ está cansado.\"","Ele","Ela","Eles","Pedro é um homem só: ele."],
["Qual pronome mostra de quem é?","nosso","ele","aquele","Nosso mostra posse."],
["Qual é o certo na escrita formal?","Isto é para eu fazer.","Isto é para mim fazer.","Isto é pra mim fazê.","Antes de verbo usamos eu, porque eu é quem faz."],
["O livro está longe de nós dois. Qual é o certo?","Aquele livro","Este livro","Esse livro aqui","Aquele aponta para o que está longe."]]},
{s:6,m:"por",t:"Sujeito e predicado",x:["Sujeito é de quem se fala. Predicado é o que se diz dele.","Ache o verbo e pergunte: quem? A resposta é o sujeito."],e:"\"O padeiro abriu a loja.\" Quem abriu? O padeiro, que é o sujeito. O resto é o predicado.",q:[
["Em \"As crianças brincam na rua\", qual é o sujeito?","As crianças","na rua","brincam","Quem brinca? As crianças."],
["Em \"Meu filho comprou um carro\", qual é o predicado?","comprou um carro","Meu filho","um carro","É tudo que se diz do sujeito, a partir do verbo."],
["Em \"Chegou a encomenda\", qual é o sujeito?","a encomenda","chegou","não existe","O que chegou? A encomenda. O sujeito pode vir depois."],
["Que pergunta ajuda a achar o sujeito?","Quem faz isso?","Quando?","Onde?","Pergunte quem ao verbo."]]},
{s:6,m:"por",t:"Concordância",x:["O verbo combina com o sujeito. Sujeito no plural, verbo no plural.","\"A gente\" pede verbo como ele: a gente vai. \"Nós\" pede: nós vamos.","Haver no sentido de existir fica sempre no singular: havia pessoas."],e:"O menino corre. Os meninos correm.",q:[
["Qual está certa na escrita formal?","Nós vamos ao mercado.","Nós vai ao mercado.","A gente vamos ao mercado.","Nós vamos, ou a gente vai."],
["Complete: Os preços ___","subiram","subiu","sobe","Preços é plural: subiram."],
["Qual está certa?","Havia muitas pessoas na fila.","Haviam muitas pessoas na fila.","Haviam muita pessoa na fila.","Haver no sentido de existir não vai para o plural."],
["Complete: Ana e Rosa ___ juntas.","trabalham","trabalha","trabalhas","São duas pessoas: trabalham."]]},
{s:6,m:"por",t:"Palavras que confundem",x:["Mas quer dizer porém. Mais é o contrário de menos.","Mal é o contrário de bem. Mau é o contrário de bom.","Há indica tempo que passou: há dois anos. A indica tempo que vem: daqui a dois anos."],e:"Queria comprar mais, mas o dinheiro acabou.",q:[
["Complete: Estudei, ___ esqueci.","mas","mais","más","Dá para trocar por porém: mas."],
["Complete: Ele dormiu ___.","mal","mau","má","Troque pelo contrário: dormiu bem. Então é mal."],
["Complete: Moro aqui ___ dez anos.","há","a","ah","Tempo que já passou: há."],
["Complete: Quero ___ café.","mais","mas","más","O contrário seria menos café: mais."]]},
{s:6,m:"por",t:"Os quatro porquês",x:["Por que (separado): para perguntar. Por que você saiu?","Porque (junto): para responder. Saí porque choveu.","Por quê (separado, com acento): no fim da pergunta. Você saiu por quê?","Porquê (junto, com acento): é nome, vem com o ou um. Não sei o porquê."],e:"Por que faltou? Faltei porque estava doente.",q:[
["Complete: ___ você está rindo?","Por que","Porque","Porquê","Começo de pergunta: separado e sem acento."],
["Complete: Não fui ___ estava cansada.","porque","por que","por quê","É a explicação: junto e sem acento."],
["Complete: Ela chorou por ___? (fim da pergunta)","quê","que","porque","No fim da pergunta, separado e com acento."],
["Complete: Quero saber o ___ da demora.","porquê","porque","por que","Tem o antes, então é nome: junto e com acento."]]},
{s:6,m:"por",t:"Entender um texto",x:["Leia uma vez para conhecer. Leia de novo procurando a resposta.","Pergunte: quem? o quê? quando? onde? por quê?","Algumas respostas estão escritas. Outras você descobre pelas pistas."],e:"Leia: \"Dona Rosa fechou a barraca mais cedo. O céu estava escuro e ela tinha esquecido a lona em casa. Guardou as verduras depressa e correu para o ponto de ônibus.\"",q:[
["Por que Dona Rosa fechou mais cedo?","Porque ia chover","Porque vendeu tudo","Porque era feriado","O céu escuro e a falta da lona são as pistas."],
["O que ela vendia?","Verduras","Lonas","Roupas","O texto diz que ela guardou as verduras."],
["O que ela esqueceu em casa?","A lona","O dinheiro","As verduras","Está escrito no texto."],
["Como ela estava?","Com pressa","Com sono","Com preguiça","Guardou depressa e correu."]]},

{s:7,m:"por",t:"Tipos de sujeito",x:["Simples tem um núcleo: a menina caiu. Composto tem dois ou mais: Ana e João saíram.","Oculto não aparece, mas o verbo mostra: Comprei pão (eu).","Indeterminado não se sabe quem foi: Roubaram meu guarda-chuva.","Alguns verbos não têm sujeito: Choveu ontem."],e:"\"Fizemos o almoço.\" Quem fez? Nós. O sujeito está oculto.",q:[
["\"Meu pai e minha mãe viajaram.\" O sujeito é:","composto","simples","oculto","Tem dois núcleos: pai e mãe."],
["\"Cheguei tarde.\" O sujeito é:","oculto","composto","indeterminado","O verbo mostra que é eu, sem escrever."],
["\"Choveu muito.\" O sujeito é:","não existe","simples","oculto","Fenômeno da natureza não tem sujeito."],
["\"Os alunos estudam.\" O sujeito é:","simples","composto","indeterminado","Só um núcleo: alunos. O plural não o torna composto."]]},
{s:7,m:"por",t:"Objeto direto e indireto",x:["Alguns verbos precisam de complemento. Quem compra, compra algo.","Objeto direto vem sem preposição obrigatória: comprei pão.","Objeto indireto vem com preposição (de, a, em, para, com): gosto de pão."],e:"\"Dei um presente à Ana.\" Um presente é objeto direto. À Ana é objeto indireto.",q:[
["Em \"Vendi a bicicleta\", a bicicleta é:","objeto direto","objeto indireto","sujeito","Vendi o quê? A bicicleta, sem preposição. O a é só artigo."],
["Em \"Preciso de ajuda\", de ajuda é:","objeto indireto","objeto direto","sujeito","O verbo pede a preposição de."],
["Qual frase tem objeto direto?","Lavei a louça.","Gosto de você.","Acredito em Deus.","Lavei o quê? A louça."],
["Qual está completa na escrita formal?","O filme de que gosto.","O filme que gosto de.","O filme gosto que.","Quem gosta, gosta de. O de vem antes do que."]]},
{s:7,m:"por",t:"Palavras que ligam ideias",x:["Conjunção liga partes do texto.","E soma. Mas, porém mostram contrário. Porque explica. Portanto, então concluem. Se põe condição. Embora mostra que algo não impediu."],e:"Estava cansada, porém terminou o trabalho.",q:[
["Complete: Estudou muito, ___ passou.","portanto","porém","embora","Passar é o resultado: portanto."],
["Complete: Queria ir, ___ não tinha dinheiro.","mas","portanto","e por isso","São ideias contrárias: mas."],
["Em \"Se chover, não vou\", o se mostra:","condição","soma","conclusão","Só não vou caso chova."],
["Complete: ___ estivesse doente, foi trabalhar.","Embora","Porque","Portanto","A doença não impediu: embora."]]},
{s:7,m:"por",t:"Crase",x:["Crase é a junção de dois as: a (preposição) mais a (artigo). Fica à.","Teste: troque a palavra por uma masculina. Se virar ao, use crase.","Não use crase antes de verbo nem antes de palavra masculina."],e:"Vou à feira. Teste: vou ao mercado. Deu ao, então tem crase.",q:[
["Complete: Fui ___ escola.","à","a","há","Fui ao colégio. Deu ao: tem crase."],
["Complete: Comecei ___ estudar.","a","à","há","Antes de verbo não tem crase."],
["Complete: Ando ___ pé.","a","à","há","Pé é masculino: sem crase."],
["Complete: A aula começa ___ sete horas.","às","as","há","Hora exata leva crase. Teste: ao meio-dia."]]},
{s:7,m:"por",t:"Vírgula",x:["Use vírgula para separar itens de uma lista.","Use para separar quando chama alguém: Maria, venha cá.","Use quando o tempo ou lugar longo vem no começo: Na semana passada, choveu.","Nunca separe o sujeito do verbo."],e:"Comprei arroz, feijão, óleo e sal.",q:[
["Qual está certa?","Comprei pão, leite e café.","Comprei, pão leite e café.","Comprei pão leite, e café.","A vírgula separa os itens da lista."],
["Qual está certa?","Os alunos fizeram a prova.","Os alunos, fizeram a prova.","Os alunos fizeram, a prova.","Não separe sujeito, verbo e complemento."],
["Você chama seu filho. Qual está certa?","Filho, venha jantar.","Filho venha, jantar.","Filho venha jantar,","Depois de chamar alguém vem vírgula."],
["\"Vamos comer, gente!\" A vírgula mostra que:","estou chamando as pessoas","vou comer as pessoas","é uma pergunta","Sem a vírgula, o sentido mudaria."]]},
{s:7,m:"por",t:"Escrever um parágrafo",x:["Parágrafo é um grupo de frases sobre uma ideia só.","Comece com a ideia principal. Depois explique com motivo ou exemplo. Feche com uma conclusão.","Releia em voz alta. Onde faltou ar, talvez falte um ponto."],e:"Estudar depois de adulto vale a pena. A pessoa já tem experiência e sabe por que quer aprender. Por isso, nunca é tarde para voltar.",q:[
["O que vem primeiro no parágrafo?","A ideia principal","A conclusão","Um exemplo solto","Quem lê precisa saber logo o assunto."],
["Qual frase é opinião?","O ônibus deveria ser mais barato.","O ônibus tem quatro rodas ou mais.","O ônibus passou às oito.","Deveria mostra o que a pessoa pensa."],
["Qual frase dá um motivo para \"A praça precisa de luz\"?","À noite, ninguém enxerga o caminho.","A praça fica no centro.","Eu gosto de sorvete.","Explica por que a luz é necessária."],
["Qual começo serve para concluir?","Portanto,","Por exemplo,","Em primeiro lugar,","Portanto anuncia a conclusão."]]}
];
