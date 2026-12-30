# Filho pela lei, adoção, roda e nome trocado

Muita linha para num homem que "apareceu do nada". Às vezes ele nasceu com outro nome: foi deixado na roda, adotado, criado por outra família, ou trocou de nome na viagem. O papel existe, só que está no nome antigo.

## Desconfie quando

- os papéis do mesmo homem trazem nomes diferentes, mas a mulher e os filhos são os mesmos;
- o sobrenome não existe em mais ninguém daquela cidade;
- o papel diz "exposto", "enjeitado", "da roda", "pais incógnitos" ou, na Itália, *esposto*, *proietto*, *trovatello*, *genitori ignoti*;
- a família repete que ele "foi criado" por alguém.

## Na página, as duas linhas

Ponha os pais de sangue em `pai` e `mae`, e quem é pai ou mãe pela lei, ou criou, em `criacao` (veja [a página](09-pagina.md)). As duas famílias sobem na árvore, cada uma com os seus papéis e a sua nota. A linha dupla quer dizer "filho, não de sangue". Não é dúvida: dúvida é a linha tracejada. Uma linha dupla e tracejada é uma hipótese de adoção.

Não se sabe quem são os pais de sangue? Deixe `pai` e `mae` vazios. A linha continua subindo por quem adotou ou registrou.

## Filho pela lei, sem ser de sangue

A lei brasileira sempre teve os dois parentescos: o de sangue e o civil, que vem da adoção ([Código de 1916, art. 332](https://www.planalto.gov.br/ccivil_03/leis/l3071.htm)) ou "de outra origem" ([Código de 2002, art. 1.593](https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm)). Desde 1988, os filhos têm todos os mesmos direitos ([Constituição, art. 227, § 6º](https://www.planalto.gov.br/ccivil_03/constituicao/constituicao.htm)).

| Pode ter acontecido | O que se vê nos papéis | O papel que decide | `tipo` |
|---|---|---|---|
| **Adotado**, por escritura ou por sentença | nota ao lado do registro, sobrenome que muda no meio da vida, ou nada | escritura no tabelião, ou o processo (tabela mais abaixo) | `adocao` |
| **Registrado como filho por quem não era**: avós, tios, vizinhos. É a "adoção à brasileira" | certidão comum. Desconfie de registro feito anos depois e de mãe com mais de 45 anos no parto | o batismo da época, que pode dar outra mãe | `registro` |
| **O marido da mãe é o pai no papel.** Filho de mulher casada já nascia com o marido como pai (arts. 337 e 338 do Código de 1916; hoje, art. 1.597) | certidão comum. O marido estava preso, fora do país ou separado na época | onde o marido estava nove meses antes; DNA | `registro` |
| **Reconhecido depois**, no registro, em escritura ou em testamento (art. 357; hoje, art. 1.609) | nota à margem com nome de pai novo | a escritura ou o testamento | se for de sangue, é `pai` normal; se não, `registro` |
| **Pai ou mãe pelo afeto**, reconhecido na Justiça ou, desde 2017, no cartório ([CNJ, Provimento 149, art. 505](https://atos.cnj.jus.br/atos/detalhar/5243)) | certidão com dois pais ou duas mães | a própria certidão | `socioafetiva` |
| **Enteado** que usa o sobrenome do padrasto | casamento da mãe, "viúva", depois do nascimento | esse casamento | `criacao` |
| **Criado** por padrinhos, parentes, ou família que recebeu da roda | "exposto", "agregado", "cria da casa" | batismo, lista de moradores, testamento | `criacao` |

Os cinco primeiros são filhos pela lei. Os dois últimos, não: a página escreve "por criação".

Sangue e lei podem valer juntos. Em 2016, o Supremo decidiu que ter um pai pelo afeto não apaga o pai biológico ([RE 898.060](https://noticias.stf.jus.br/postsnoticias/paternidade-socioafetiva-nao-exime-de-responsabilidade-o-pai-biologico-decide-stf/)).

### Quando pôr essa hipótese na mesa

Uma conta que não fecha nem sempre é erro de leitura. Antes de trocar a pessoa por outra, pergunte se ela é filha pela lei:

- mãe com mais de 45 anos no parto, ou já viúva havia mais de um ano;
- irmãos com menos de nove meses de diferença;
- registro feito muito depois do nascimento, ou só na hora de casar;
- batismo e registro civil com pais diferentes;
- criança que aparece na casa de um ano para o outro, já grande;
- exame de DNA que não bate com primos que deveriam bater.

### Como testar

Escreva as hipóteses lado a lado: "filha de sangue de Sabina" e "neta, registrada como filha". Para cada uma, diga o que os papéis mostrariam se ela fosse verdade, e procure **o papel que só combina com uma delas**. Enquanto ele não vier, as duas ficam como `pista` ou `provavel`, com `porque`, `contra` e `falta`, e aparecem na aba "Em aberto".

DNA fala só de sangue. Não desfaz o pai do registro: para isso é preciso provar erro ou falsidade ([Código de 2002, art. 1.604](https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm)).

A pesquisa é para cidadania? A regra para filho adotado muda de país para país. Confira antes de pagar certidão.

No exemplo do repositório há os dois casos: Benedita, adotada por escritura, com a mãe de sangue no mesmo papel; e Rosa, talvez registrada pela avó.

## Dois nomes, a mesma pessoa?

Nome parecido não basta, e nome diferente não impede. O que liga os dois é **quem está em volta**.

1. **Siga o cônjuge.** A mulher costuma manter o nome. Procure por ela, sem ele.
2. **Ache o primeiro filho.** Nasceu antes da troca? O registro traz o pai com o nome antigo e a mãe com o nome de sempre.
3. **Ache o casamento do casal**, no nome antigo. Ele traz a idade, e os pais ou a falta deles.
4. **Só então procure o nascimento dele**, no ano que a idade indica.
5. **Tente derrubar.** No mesmo índice, existe outra criança com o mesmo nome e o sobrenome novo? Se existe, podem ser duas famílias.

Exemplo inventado: em Santos, Pedro Jatobá e Rosa Curió são pais de Tomé, nascido em Cachoeira em 1862. No batismo de lá, o Tomé de 1862 é filho de Rosa Curió, "casada com Vicente Sapoti". Mesma mãe, mesmo filho, mesmo ano: tudo indica que Pedro e Vicente são o mesmo homem. Falta tentar derrubar: Rosa pode ter casado duas vezes. Não caiu? Ponha "Vicente Sapoti" em `outros_nomes` e diga no `porque` como os papéis se juntam.

## Itália

- No índice do ano, um **"S" ao lado do número** manda para a segunda parte do livro. Criança achada costuma estar ali ([guia do FamilySearch](https://cms-b-assets.familysearch.org/19/c1/fa528aa64915b544461efd5af51b/rtc2021adamsbeginyourjourneycivilregistration.pdf)). O passo a passo está em [imigrantes](06-imigrantes.md).
- O sobrenome da criança achada era dado por quem registrava. Pode não haver mais ninguém com ele na cidade.
- Os documentos entregues para casar incluem a certidão de nascimento dos noivos.

## Brasil

**Exposto.** A Casa dos Expostos do Rio é de 1738, e a roda da Santa Casa de São Paulo, de 1825. Muita criança foi deixada na porta de uma casa, não na roda.

- Batismo: "exposto em casa de fulano". Fulano, os padrinhos e os vizinhos são por onde seguir.
- Livro de entrada da Santa Casa: dia, roupa, bilhete, para quem foi entregue. Muitos se perderam. Pergunte à Santa Casa e ao arquivo da cidade.

**Adoção no papel.** O que existe depende da época:

| Quando | Como era | Onde procurar |
|---|---|---|
| Código de 1916 | por **escritura pública** ([art. 375](https://www.planalto.gov.br/ccivil_03/leis/l3071.htm)); o parentesco de nascimento não acabava (art. 378). Só adotava quem tinha mais de 50 anos e nenhum filho (art. 368). Em 1957 a idade caiu para 30 | livro de notas do tabelião, e o inteiro teor do nascimento |
| Legitimação adotiva, 1965 a 1979 | por sentença; o registro original era anulado e o processo, secreto ([Lei 4.655](https://www.planalto.gov.br/ccivil_03/leis/1950-1969/l4655.htm)) | só a Justiça |
| Código de Menores, 1979 a 1990 | dois tipos ([Lei 6.697](https://www.planalto.gov.br/ccivil_03/leis/1970-1979/l6697.htm)). **Simples**: escritura, anotada no registro de nascimento (art. 28). **Plena**: sentença, registro original cancelado e certidão sem nenhuma nota (art. 35) | simples: tabelião e inteiro teor; plena: só a Justiça |
| Desde 1990 | por sentença; o registro original é cancelado e a certidão não pode falar da adoção ([ECA, art. 47](https://www.planalto.gov.br/ccivil_03/leis/l8069.htm)) | só a Justiça |

Certidão sem nada anotado, então, não prova que não houve adoção.

**O processo de adoção.** A partir dos 18 anos, quem foi adotado tem direito de conhecer a origem biológica e de ver o processo inteiro ([ECA, art. 48](https://www.planalto.gov.br/ccivil_03/leis/l8069.htm)). O pedido é da própria pessoa, na Justiça. É ali que está o nome que a certidão nova não traz.
