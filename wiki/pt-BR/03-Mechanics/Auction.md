<!-- wiki-i18n source: 8e8fb2568c9172f1 -->
<!-- wiki-i18n title: Leilão -->
# Leilão {#auction}

O leilão é o mercado dos pilotos e, ao mesmo tempo, os lotes de cada hora do próprio jogo, numa página do menu da estação. Em voo, ela abre numa janela: o botão **Leilão** (um martelo) da barra de ferramentas, no canto superior esquerdo, mostra a mesma página sobre o jogo, e a posição e o tamanho da janela são lembrados. Funciona como na estação, exceto que a munição, os foguetes e as EMP Charges são contados em voo, então você os anuncia a partir da estação (a folha de venda os mostra bloqueados, com o motivo); comprar e dar lances você pode de qualquer lugar. Ela tem cinco seções. **Mercado** é o que outros pilotos têm à venda e, depois de todos os anúncios deles, o estoque do comerciante voador: todos os tipos que o Leilão lista, por muitas vezes o preço da Loja, em linhas marcadas com o nome dele em dourado, um selo **NPC** e um sinal de infinito; o que a Loja não vende custa tanto que comprar dele é o último recurso, e os recursos raros usados na criação mil vezes mais ainda ([Davidski](/wiki/03-Mechanics/Davidski.md)). **Ordens de compra** é o que os pilotos pediram para comprar, e onde você faz as suas ([Ordens de compra](#buy-orders)). **Lotes** são as ofertas do próprio jogo, três por hora. **Meus anúncios** é o que você mesmo tem à venda. **Histórico** são as suas vendas, as suas compras e os lotes que você venceu, e como foi o seu comércio.

![The hourly Lots: the ammo, rockets and EMP Charges the Auction puts up every hour, for Credits](../../img/wiki-img/shots/auction-lots.jpg)
![A listing picked in the Auction: the lots to buy, the price and what it leaves of your daily limit; Davidski's stock is in the list as rows marked NPC](../../img/wiki-img/shots/auction-market.jpg)
![My listings: the open ones with their time left, and what was sold or cancelled recently](../../img/wiki-img/shots/auction-mine.jpg)
![The sell sheet: the item, the lot size, the currency, the price with its Minimum, Quick and Fair chips, the time and the fees](../../img/wiki-img/shots/auction-sell.jpg)
![The Auction in flight: its page opens in a window over the game, from the gavel button of the toolbar](../../img/wiki-img/shots/auction-window.jpg)

<!-- market-glance:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- Você precisa do **nível 5** para usar o leilão: para anunciar, comprar e dar lances.
- Um anúncio tem preço por lote, em créditos inteiros ou em Thulium inteiro (não os dois), e nunca abaixo do preço mínimo do item. **Não existe preço máximo.**
- Um preço em Thulium é, no mínimo, o preço mínimo em créditos dividido pela taxa (1.000), arredondado para cima, e só para os itens cujo preço mínimo chega a 1 Thulium ou mais. É só isso que a taxa faz: **1 Thulium = 1.000 créditos é uma regra para o preço mínimo, não uma taxa de câmbio.** Nada é trocado, nenhum valor é mostrado, e créditos e Thulium nunca são somados.
- 120 itens podem ser anunciados, e 119 deles também podem ter preço em Thulium.
- Um anúncio dura 168 / 336 / 504 horas, à sua escolha: as opções são as mesmas em todos os níveis.
- O **depósito** é de 0,25% do preço para cada 24 horas de duração do anúncio, com mínimo de 50 créditos ou 1 Thulium. Você paga ao anunciar; ele nunca é devolvido, nem se você cancelar o anúncio.
- A partir do nível 10, o depósito é de 0,4%.
- Seus primeiros 10 anúncios de cada dia UTC não pagam nenhum depósito, com qualquer duração e preço. Um anúncio que você cancela conta mesmo assim como publicado. O imposto de uma venda é o mesmo para todo anúncio.
- O **imposto** é de 5% do preço. Ele é descontado do que o vendedor recebe quando o anúncio é vendido.
- O depósito e o imposto são queimados: não vão para ninguém.
- A partir do dia 28 da temporada até o reset, não há depósito nem imposto.
- A partir do dia 30 da temporada, o leilão fica fechado até a nova temporada começar: nada pode ser anunciado, comprado ou disputado com lances. Você ainda pode cancelar os seus anúncios.
- Cada moeda tem o seu próprio limite do que você pode vender e do que pode comprar em 24 horas (tabela de níveis abaixo). O que você vence nos Lotes não conta.
- Entre dois pilotos, um comprando do outro, passam no máximo 32.000.000 créditos ou 160.000 Thulium em 24 horas.

<!-- market-glance:end -->

## Itens vendáveis {#marketable-items}

Só podem ser vendidos os itens que você **ganhou**. Tudo o que você ganha leva no [Hangar](/wiki/03-Mechanics/Inventory.md#marketable-items) uma pequena etiqueta, **Vendável**: o que você pega no espaço (drops de alienígenas, enxames, Wardens e do buraco negro: [Carga](/wiki/03-Mechanics/Cargo.md)), o que uma missão paga ([Missões](/wiki/03-Mechanics/Quests.md#rewards)) e tudo o que a Montagem e a Forja fazem. O que você **comprou** na Loja, venceu num lote, comprou no Mercado, comprou de [Davidski](/wiki/03-Mechanics/Davidski.md), recebeu por um código de bônus, um pacote de convite ou o kit inicial, ou recebeu de volta como reembolso não é vendável e nunca pode ser vendido de novo, para que nada seja comprado só para ser revendido. As placas que a Forja do Skylab faz também não são vendáveis; as Reinforced Plates que uma missão paga são. A munição e os foguetes que a Impressora de munição e a Fábrica de foguetes do Skylab fazem também não são vendáveis. Os itens que a Repetição de uma missão paga também não são vendáveis.

A etiqueta é um número de unidades, não um interruptor: uma pilha de munição pode ter tiros comprados e ganhos, e o cartão diz “Vendável (3 de 5)”. Quando você usa parte de uma pilha (atirar, criar), as unidades comuns saem primeiro, de modo que as vendáveis duram mais. Combinar duas peças na [Forja](/wiki/06-Items/Forge.md#merge) mantém a etiqueta só se as duas a tinham, e a pré-visualização avisa.

O chip **Somente vendável** do Hangar mostra só o que você pode vender, e o **martelo** ao lado da lixeira de um item com etiqueta abre a folha de venda do Leilão para ele. Na Montagem, uma receita cujo resultado é vendável diz isso, e um material que falta tem um link que abre o Leilão com o nome dele na busca.

Quando o Leilão chegou (0.4.12), o equipamento que você já tinha e que a Loja não vende, e os recursos, foram marcados uma vez. Estes não foram, porque a Loja já os vendeu um dia ou porque o que você tem mistura peças compradas e ganhas: a Quantum Laser III, as Absorption Shield Cells II e III, o Engine II, o Adaptive Core II, os Impulse Thrusters II e III, as duas Reinforced Plates e a Base CPU I mais antiga de cada piloto (a do kit inicial). Os novos desses que você ganhar ou criar são marcados.

## O que pode ser vendido {#what-can-be-sold}

<!-- market-kinds:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Tipo | Itens que você pode vender | Quantidade |
| :--- | :--- | ---: |
| **Lasers** | Quantum Laser I, Quantum Laser II, Quantum Laser III, Starfire-III, Helios Beam, Abyssal Lance | 6 |
| **Amplificadores de laser** | Damage Amp I, Crit Amp I, Penetration Amp I, Damage Amp II, Crit Amp II, Penetration Amp II, Damage Amp III, Crit Amp III, Penetration Amp III, Damage Amp IV, Crit Amp IV, Penetration Amp IV, Damage Amp V, Crit Amp V, Penetration Amp V | 15 |
| **Escudos** | Light Shield Core, Basic Shield Core, Heavy Shield Core, Void Aegis Core | 4 |
| **Motores** | Engine I, Engine II, Engine III, Engine IV | 4 |
| **Adaptive Cores** | Adaptive Core I, Adaptive Core II, Adaptive Core III, Adaptive Core IV | 4 |
| **Células de escudo** | Absorption Shield Cell I, Capacity Shield Cell I, Absorption Shield Cell II, Capacity Shield Cell II, Absorption Shield Cell III, Capacity Shield Cell III, Absorption Shield Cell IV, Capacity Shield Cell IV, Absorption Shield Cell V, Capacity Shield Cell V | 10 |
| **Propulsores** | Impulse Thruster I, Momentum Thruster I, Impulse Thruster II, Momentum Thruster II, Impulse Thruster III, Momentum Thruster III, Impulse Thruster IV, Momentum Thruster IV, Impulse Thruster V, Momentum Thruster V | 10 |
| **Munição de laser** | Standard Battery (em lotes de 100), Siphon Battery (em lotes de 10), Advanced Plasma (em lotes de 10), Siphon Battery II (em lotes de 10), Antimatter Battery I (em lotes de 10), Ultra Core (em lotes de 10), Dark Matter Ammo I (em lotes de 10), Antimatter Battery II, Experimental Fusion Core, Dark Matter Ammo II | 10 |
| **Foguetes** | Ember I, Lancet I, Rivet I, Scatter I, Ember II, Lancet II, Rivet II, Scatter II, Ricochet, Ember III, Lancet III, Rivet III, Scatter III, Flares, Marking Rocket, Freeze Rocket, Toxic Rocket, EMP Rocket, Shield Breaker, Support Rocket, Cooldown Rocket | 21 |
| **Consumíveis** | EMP Charge, Energetic Wall II | 2 |
| **Extras** | Repair Drone I, Repair Drone II, Repair Drone III, Repair Drone IV, Cloaking CPU S, Base CPU I, Laser Optics I, Cloaking CPU M, Auto-Repair CPU, Cloaking CPU L, Auto-Rocket CPU, Laser Optics II, Base CPU II, Laser Optics III, Laser Optics IV, Rocket Launcher II, Laser Optics V, Repair Drone V, Rocket Launcher III, Rocket Launcher IV | 20 |
| **Blindagem de casco** | Hull Plating II, Hull Plating III, Hull Plating IV | 3 |
| **Recursos** | Cataclysite (em lotes de 100), Ship Fragment (em lotes de 100), Daraxium (em lotes de 100), Nyxite (em lotes de 100), Quorvium (em lotes de 10), Reinforced Hull Plate (em lotes de 10), Power Core, Velkonite Reinforced Plate, Dark Matter, Orvium Reinforced Plate, Void Alloy | 11 |

<!-- market-kinds:end -->

Naves, drones, formações de drones, boosters, assinaturas e [P.E.T.s](/wiki/03-Mechanics/Pets.md) nunca podem ser vendidos, nem a Ancient Control Unit, os minérios Velkonite e Orvium, a Dark Matter Plate, a Jump CPU, as Extra Slots CPUs, as P.E.T. Station I a III, os três Cluster Chunks, a Energetic Wall I, a N.U.K.E. e a N.I.K.E. As Dark Matter Plates não estão no Leilão de forma alguma, nem como mercadoria nem como preço. Um item equipado, encaixado em outro item, montado no Módulo de motores ou no Módulo de defesa do seu Skylab, com módulos dentro ou no [Cache de Transporte](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) não pode ser anunciado, nem uma Cloaking CPU, uma EMP Charge ou uma Base CPU que já foi usada. Munição e foguetes são vendidos da estação: pouse a nave primeiro.

## Vender {#selling}

Toque em **Vender um item** (ou no martelo do Hangar), escolha o que você ganhou (um menu de categorias reduz a lista, com as mesmas categorias do Mercado), escolha créditos ou Thulium, defina o preço de um lote e quanto tempo o anúncio dura: 7, 14 ou 21 dias (a folha começa em 7). A folha mostra o preço mínimo, três chips que preenchem um preço (**Mínimo**; **Venda rápida**, um abaixo do anúncio mais barato no momento; e **Justo**, o preço da última venda) e o depósito, o imposto e o que você recebe, antes de anunciar. Abaixo do preço, **Anúncios parecidos** mostra num gráfico o que os outros pilotos pedem pelo mesmo item, com o mesmo encantamento, na moeda que você escolheu: o seu preço é uma linha nele, o mais barato e a mediana dos outros, o preço mínimo, a última venda e o preço da Loja ficam marcados, uma linha em palavras diz onde o seu preço ficaria e os três anúncios mais baratos aparecem em seguida (com menos de três outros anúncios, uma lista simples ocupa o lugar do gráfico). O **botão de gráfico** de um anúncio aberto em Meus anúncios abre o mesmo gráfico para esse anúncio. Uma peça é um lote de um; munição e alguns recursos são vendidos em lotes de 10 ou 100, e você vende um número inteiro de lotes. O que você anuncia sai do seu inventário e fica guardado pelo servidor até vender, você cancelar ou expirar; depois volta, com a sua etiqueta. Você pode cancelar a qualquer momento, até nos últimos dias de uma temporada. Um anúncio é uma foto do momento: para mudar um preço, cancele o anúncio e anuncie de novo (o depósito é pago outra vez). Uma peça forjada aparece na folha como o anúncio a mostrará: os bônus de seus soquetes com as fraturas sobre eles e a integridade.

Todo item tem um **preço mínimo** e **não existe preço máximo**: peça o que quiser. A tabela mostra o preço mínimo de alguns itens.

<!-- market-bands:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Item | Vendido em lotes de | Preço mínimo, créditos | Preço mínimo, Thulium |
| :--- | ---: | ---: | ---: |
| Quantum Laser II | 1 | 32.000 | 32 |
| Quantum Laser III | 1 | 220.000 | 220 |
| Helios Beam | 1 | 1.800.000 | 1.800 |
| Absorption Shield Cell IV | 1 | 1.700.000 | 1.700 |
| Heavy Shield Core | 1 | 1.300.000 | 1.300 |
| Impulse Thruster IV | 1 | 1.600.000 | 1.600 |
| EMP Charge | 1 | 40.000 | 40 |
| Cloaking CPU S | 1 | 400.000 | 400 |
| Ultra Core | 10 | 800 | 1 |
| Lancet I | 1 | 200 | 1 |
| Ship Fragment | 100 | 600 | 1 |
| Dark Matter | 1 | 33.000 | 33 |

<!-- market-bands:end -->

Um preço em Thulium segue uma única regra: o preço mínimo em créditos dividido pela taxa, arredondado para cima. A taxa não é um valor que o jogo dá ao Thulium. Ela só diz como se calcula o preço mínimo em Thulium, e por isso um anúncio em Thulium pode ser barato para um piloto que tem Thulium. A maioria dos vendedores vai pedir créditos. Todo item, menos o **Quorvium**, pode ter preço em Thulium, também os baratos (munição, foguetes, recursos comuns): o preço mínimo deles é então 1 Thulium, o menor passo. Só o Quorvium fica apenas em créditos, porque 1 Thulium valeria mais do que um lote dele.

Os seus **anúncios abertos** (e um anúncio que um admin deixou em espera) ocupam vagas. Ao subir de nível você ganha mais vagas, até um máximo, e pode vender e comprar mais por dia. Quanto tempo um anúncio pode durar é igual em todos os níveis.

<!-- market-limits:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Nível | Anúncios abertos | Maior duração | Por dia, créditos (venda / compra) | Por dia, Thulium (venda / compra) | Depósito por 24 h |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 5 | 20 | 504 h | 90.000.000 / 18.000.000 | 450.000 / 90.000 | 0,25% |
| 6 | 40 | 504 h | 120.000.000 / 24.000.000 | 600.000 / 120.000 | 0,25% |
| 7 | 70 | 504 h | 150.000.000 / 30.000.000 | 750.000 / 150.000 | 0,25% |
| 8 | 100 | 504 h | 170.000.000 / 34.000.000 | 850.000 / 170.000 | 0,25% |
| 9 | 100 | 504 h | 200.000.000 / 40.000.000 | 1.000.000 / 200.000 | 0,25% |
| 10 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4% |
| 11 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4% |
| 12 | 100 | 504 h | 300.000.000 / 60.000.000 | 1.500.000 / 300.000 | 0,4% |
| 13 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 14 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 15 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 16 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 17 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 18 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 19 | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |
| 20 ou mais | 100 | 504 h | 400.000.000 / 80.000.000 | 2.000.000 / 400.000 | 0,4% |

<!-- market-limits:end -->

## Taxas {#fees}

Um anúncio custa um **depósito**, pago ao anunciar e nunca devolvido, e uma venda custa um **imposto**, descontado do que o vendedor recebe. Os dois são pagos na moeda do anúncio e **queimados**: não vão para ninguém, então ninguém lucra negociando consigo mesmo. Os seus **dez primeiros anúncios de cada dia UTC** não pagam nenhum depósito, com qualquer duração e preço; um anúncio que você cancela conta mesmo assim como publicado, e o imposto de uma venda é o mesmo para todo anúncio. Um anúncio que o fim da temporada encurta paga o depósito dos dias que ele dura, não da duração que você escolheu. Nos dois últimos dias de uma temporada não há depósito nem imposto. Uma ordem de compra paga o mesmo depósito quando é feita, e o vendedor que a atende paga o imposto ([Ordens de compra](#buy-orders)).

<!-- market-fees:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Anúncio | Preço | Depósito | Imposto | O vendedor recebe |
| :--- | ---: | ---: | ---: | ---: |
| Quantum Laser III: nível 6, 168 h | 220.000 créditos | 3.850 créditos | 11.000 créditos | 209.000 créditos |
| Quantum Laser III: nível 10, 336 h | 220 Thulium | 13 Thulium | 11 Thulium | 209 Thulium |
| Helios Beam: nível 12, 504 h | 2.500.000 créditos | 210.000 créditos | 125.000 créditos | 2.375.000 créditos |
| Helios Beam: nível 12, 504 h, nos últimos dias de uma temporada | 2.500.000 créditos | 0 créditos | 0 créditos | 2.500.000 créditos |

<!-- market-fees:end -->

Sua habilidade **Commerce** tira até metade do depósito dos seus anúncios e ordens de compra (arredondado para cima, nunca a zero). O imposto é igual para todos, e a tabela acima mostra o número de um piloto do primeiro nível. Cada venda e cada ordem de compra atendida treina a habilidade, tanto do vendedor quanto do comprador.

## Comprar {#buying}

O **Mercado** mostra o que outros pilotos vendem. Reduza a lista com os **chips de categoria** (um para cada tipo de item, com o número de anúncios que ele tem), procure pelo nome, filtre por encantamento e moeda, e ordene por preço, pelo que termina primeiro ou pelo mais novo. Escolha um anúncio para ver o que é, quem vende, quanto tempo dura e como o preço se compara com a última venda, com o menor preço no momento e com o preço da Loja. Uma pilha é comprada em lotes inteiros. Uma compra grande pede mais uma confirmação. O vendedor é pago na hora, menos o imposto; você não paga depósito nem imposto. O que você compra **não é vendável**: a página diz “Você recebe: não negociável” ao lado de **Comprar por …**, porque só pode ser vendido o que você ganha. Você não pode comprar o seu próprio anúncio. Um anúncio que é vendido enquanto você olha diz “Esse anúncio não existe mais.”

**As linhas de Davidski** ficam depois dos anúncios dos pilotos. Cada tipo que ele vende tem uma linha em créditos e uma em Thulium, com o nome dele em dourado, um selo **NPC** e um sinal de infinito na quantidade e no tempo restante: o estoque dele nunca acaba, e ele nunca fecha. A busca, os chips de categoria e os filtros de encantamento e de moeda reduzem as linhas dele como qualquer anúncio (os itens dele são Padrão, então nenhum outro encantamento as mostra); em qualquer ordem, **Menor preço**, **Termina logo** ou **Mais recentes**, elas vêm depois do último anúncio de um piloto, por mais baratas que sejam, e dentro de cada um dos dois grupos vale a sua ordem. A lista carrega uma página por vez, então elas aparecem quando a última página dos anúncios dos pilotos foi carregada: use **Mostrar mais** até ele sumir. Escolha uma, e **Comprar por …** vai para ele, não para um piloto ([Davidski](/wiki/03-Mechanics/Davidski.md#buying-from-him)): os preços dele são muitas vezes os da Loja, o limite diário de compra não o conta, não há vendedor a pagar e o que você recebe não é vendável. Ele não está em nenhuma dica de preço, no histórico nem nas estatísticas, que são só dos pilotos.

## Ordens de compra {#buy-orders}

Uma **ordem de compra** é o Mercado de ponta-cabeça. Em vez de esperar que um piloto anuncie o que você precisa, você diz o que quer, quantos lotes e quanto vai pagar por um lote, e qualquer piloto que tenha pode vender a você. A seção **Ordens de compra** tem duas visões: **Procurados**, as ordens dos outros pilotos, e **Minhas ordens**, as suas. Você precisa do nível 5, como para tudo no Leilão.

**Fazer uma ordem.** Aperte **Nova ordem de compra**, escolha o tipo, o número de lotes, créditos ou Thulium, o preço de um lote e por quanto tempo a ordem dura: 7, 14 ou 21 dias. O preço nunca fica abaixo do preço mínimo do tipo, e não existe preço máximo; o Thulium está aberto aos mesmos tipos que num anúncio. Antes de fazer, a folha mostra quanto custa: o **preço inteiro fica retido**, tirado na hora da sua carteira (a página o conta como **Em ordens**), e um **depósito** igual ao de um anúncio é pago e queimado. As suas dez primeiras publicações de cada dia UTC, anúncios e ordens juntos, não pagam depósito. A folha avisa com palavras quando já há anúncios no seu preço ou abaixo (comprar um sai mais barato), quando o seu preço está bem acima do anúncio mais baixo, quando a sua carteira é pequena demais ou as suas vagas estão cheias, e uma ordem grande pede mais uma confirmação. As ordens têm vagas como os anúncios, com os mesmos números por nível (a tabela na seção Vender), contadas à parte dos seus anúncios, e uma ordem não pode valer mais do que todo o seu limite diário de compra.

**Só itens Padrão.** Uma ordem pede itens Padrão: não forjados, ou seja, nenhuma peça Desperto, Ressonante, Radiante ou Ascendente, e nenhum bônus sorteado. Um preço tem de significar uma coisa só, e uma peça forjada é outra coisa a cada vez. As peças forjadas continuam sendo vendidas como anúncios, com o encantamento e os bônus à vista. A integridade delas também é mostrada, e uma peça com uma oferta aberta da Forja não pode ser anunciada até você escolher nela; uma oferta deixada por dias sem resposta é resolvida quando você seleciona a peça na Forja, e o próprio Leilão nunca a resolve ([Forja](/wiki/06-Items/Forge.md#sockets)).

**Quando é atendida.** Um piloto que vende para a sua ordem recebe na hora, e você recebe os itens na hora, com um aviso e um som próprio; uma sequência de atendimentos é um aviso só. Os itens são **não negociáveis**, como tudo o que você compra. A ordem fica aberta para os lotes ainda pedidos até ser atendida, você cancelá-la ou ela expirar. Você pode cancelar a qualquer momento, mesmo nos últimos dias de uma temporada: o preço dos lotes restantes volta inteiro. O depósito não volta, e ninguém o recebe: ele é queimado.

**Vender para uma ordem.** Em **Procurados**, escolha uma ordem e aperte **Vender**. A folha lista os seus itens que servem e o motivo de cada um que não serve, um seletor define o número de lotes, e **Você recebe** mostra o que você ganha: o preço **menos o imposto de 5%**, que o comprador não paga. O chip **Posso atender** mostra só as ordens que você poderia atender com o seu Hangar. O que atende uma ordem precisa ser negociável (ganho, não comprado) e Padrão, e não pode estar equipado, encaixado em outro item, no Cache de Transporte nem com módulos; um Cloaking CPU, um EMP Charge ou um Base CPU não podem ter sido usados. Munição, foguetes e EMP Charges são vendidos a partir da estação, como num anúncio. Você não pode atender a sua própria ordem, e uma ordem que é atendida enquanto você olha diz “Essa ordem de compra não existe mais.” A folha de venda de um item que você vai anunciar mostra a melhor ordem aberta para ele, para você poder vender a ela.

**Os limites.** Uma ordem usa os limites de um anúncio e de uma venda: nível 5, as vagas, os limites diários e o limite entre dois pilotos. Um atendimento conta no limite diário de compra do comprador e no limite diário de venda do vendedor, cada um na sua própria moeda, então um atendimento pode ser recusado quando o comprador, ou você, atingiu um deles. A regra de carga de foguetes e EMP Charges conta o que você pediu: você não pode pedir mais do que pode carregar.

**Taxas.** O comprador paga o depósito quando a ordem é feita, pelos dias em que ela dura, e o vendedor paga o imposto a cada atendimento. Os dois são pagos na moeda da ordem e **queimados**. Nos dois últimos dias de uma temporada não há nenhum dos dois. Uma ordem que ninguém atende custa o depósito e mais nada.

**Reembolsos.** Quando uma ordem é cancelada, expira, é cancelada por um administrador ou termina com o reset, o preço dos lotes ainda pedidos volta inteiro para a sua carteira. As ordens nunca se casam sozinhas com anúncios: se você quer um item anunciado pelo preço dele, compre-o.

## Limites {#limits}

Cada moeda tem o seu próprio limite diário do que você pode vender e do que pode comprar, contado nas últimas 24 horas, e um limite do que passa entre dois pilotos, para que uma segunda conta não seja um jeito rápido de mover uma fortuna. Créditos e Thulium nunca são somados: quem vende por Thulium usa o seu limite de Thulium e mais nada. A folha de venda avisa quando uma venda passaria do seu limite diário de venda, e quando uma compra passaria do seu limite diário de compra, o Mercado avisa e deixa **Comprar por …** desativado. Os limites crescem com o nível, e o Premium não muda nenhum. O que você vence nos Lotes não conta.

O limite de venda é uma **janela móvel**, não um reinício em hora fixa: cada venda conta por 24 horas a partir do momento em que acontece, depois sai do total, e só o seu próprio valor volta. O Leilão mostra quanto você usou: uma pílula no cabeçalho da página, se a página for larga o bastante (o que você vendeu e o seu limite, da moeda da qual usou mais; passe o mouse para ver as duas moedas e quando a sua venda mais antiga deixa de contar) e um cartão no alto da folha de venda e da venda a uma ordem de compra, da moeda em que você vende. Ele fica âmbar a partir de 80 % do limite e vermelho no limite. Um anúncio que vale mais que todo o seu limite é recusado. Um anúncio que passaria do limite é permitido, mas só pode vender quando as vendas mais antigas deixarem de contar, e o botão **Vender** de uma venda a uma ordem de compra espera quando a venda passaria do limite. Alguns tipos, a Laser Optics VI e o Rocket Launcher V, não podem ser vendidos em nível nenhum: o preço mínimo passa do máximo que o nível mais alto pode vender em um dia, ou do máximo que pode passar entre dois pilotos. Eles continuam na lista da folha de venda, em cinza, com o motivo: “Nenhum nível pode vender isto”.

Os foguetes de um anúncio, de um lote que você lidera e do seu porão contam todos para o máximo de um foguete que você pode levar: um anúncio não serve para levar mais do que a pilha da Loja permite.

## Meus anúncios e Histórico {#my-listings-and-history}

**Meus anúncios** mostra as suas vagas e cada anúncio com o seu estado (aberto, vendido, cancelado, expirado, devolvido ou em espera), um botão **Cancelar**, um **botão de gráfico** que põe o seu preço ao lado do que os outros pilotos pedem pelo item, **Anunciar de novo** para um encerrado e um chip **Superado** quando outro anúncio do mesmo item pede menos. Um anúncio que expirou volta sozinho para o seu inventário. O **Histórico** começa com as suas negociações dos últimos 30 dias: as suas vendas e compras, o que você recebeu e gastou, as taxas e os impostos que pagou, o seu resultado líquido, a sua melhor venda, a sua venda média e o item que você mais negociou, mais dois gráficos de linha: os seus ganhos por dia e o seu resultado até agora (em créditos ou em Thulium, um de cada vez). Abaixo fica a lista do que você vendeu, comprou e venceu, com o imposto. O jogo guarda o livro-razão do Leilão por 90 dias. As suas ordens de compra têm uma lista própria, **Minhas ordens**, com quanto de cada uma foi atendido, o preço ainda retido, o tempo que resta e **Cancelar**; o Histórico mostra um atendimento como uma venda ou compra comum.

Você é avisado quando algo é vendido ou quando a sua ordem é atendida: por um aviso, pelo som do Leilão e pelo novo saldo, e por um selo na entrada do Leilão enquanto a página está fechada. Uma sequência de vendas é um aviso só. O Leilão tem sons discretos só dele, um para cada coisa que você faz ou que acontece com você ali (anunciar, encerrar, uma venda, um lance, ser superado, vencer, fazer uma ordem, uma ordem atendida, vender para uma ordem), e eles seguem o volume da interface.

## Os Lotes de cada hora {#the-hourly-lots}

Os Lotes são as ofertas do próprio jogo: munição, foguetes e EMP Charges, três lotes a cada hora (doze ficam abertos ao mesmo tempo), para dar lances. São um jeito de comprar munição por menos do que a Loja pede, e um ralo: o lance vencedor é queimado. Só abrem os lotes da tabela do dia abaixo (nunca munição x1 ou x4, nunca Siphon Batteries, nunca um foguete de raridade I, que a Loja vende, e nunca um foguete especial). Os lotes de foguetes são foguetes de raridade II e III, que a Loja não vende. **Todos os lotes recebem lances em créditos**, não importa o que a Loja peça pelas mercadorias: um lote de mercadorias que a Loja vende por Thulium (por exemplo, a munição x2 e x3 e a EMP Charge) abre pelo valor desse preço em Thulium, em créditos, a 200 créditos por Thulium, então você pode dar lances em qualquer lote sem ter nenhum Thulium. Você pode dar lances em qualquer lote, seja o que for que já leve: um lote que você ganha é seu por inteiro, mesmo que ele leve você acima da pilha que a Loja deixa você comprar.

<!-- market-lots:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

- No início de cada hora UTC abrem 3 lotes novos, cada um de uma mercadoria diferente, e cada um fica aberto por 4 horas, de modo que 12 ficam abertos ao mesmo tempo.
- Cada mundo tem os seus próprios lotes: Alpha, Beta e Gamma recebem estes lotes a cada hora, com mercadorias diferentes na mesma hora, em um tamanho definido pelos pilotos daquele mundo. Você só vê, dá lances e ganha os lotes do mundo em que voa. O Mercado e as ordens de compra são compartilhados pelos três mundos.
- O lance inicial é de 20% do preço da Loja da mercadoria. Cada lance seguinte precisa superar o mais alto em pelo menos 5%, e em pelo menos 100 créditos.
- Um foguete de raridade II ou III, que a Loja não vende, abre em 20% do seu valor, o que custa fabricá-lo.
- O seu lance é pago na hora e fica retido. Se alguém cobrir, ele volta para você na hora.
- Um lance nos últimos 2 min de um lote move o fim dele para 2 min depois do lance, no máximo 5 vezes.
- O que você vence é para voar, não para negociar: nunca é vendável. O lance vencedor é queimado. Um lote em que ninguém dá lance não é vendido e não custa nada a ninguém.
- O tamanho de um lote segue os pilotos de nível 5 ou mais que olharam o leilão nos últimos 3 dias: com nenhum, é 10% do tamanho da tabela; com 30 ou mais, o tamanho completo, em passos de 500 para munição, 50 para foguetes e 1 para EMP Charges.
- Nas últimas 6 horas de uma temporada, nenhum lote é criado. O reset cancela os lotes que ainda estão abertos, e todo lance é devolvido.

<!-- market-lots:end -->

<!-- market-day:begin -->
<!-- Generated from server/Resources/Market.json and Auction.json (and the item seeds, Rockets.json) by scripts/market-wiki.sh: don't edit by hand. -->

| Hora UTC | Lote | Tamanho completo | Lance inicial no tamanho completo |
| :--- | :--- | ---: | ---: |
| 00:00 | Scatter II | 450 | 126.180 créditos |
| 00:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 00:00 | Ultra Core | 10.000 | 400.000 créditos |
| 01:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 01:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 01:00 | Scatter II | 450 | 126.180 créditos |
| 02:00 | Lancet II | 4.450 | 1.247.780 créditos |
| 02:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 02:00 | EMP Charge | 5 | 100.000 créditos |
| 03:00 | EMP Charge | 5 | 100.000 créditos |
| 03:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 03:00 | Lancet II | 4.450 | 1.247.780 créditos |
| 04:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 04:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 04:00 | Rivet II | 4.450 | 1.247.780 créditos |
| 05:00 | Rivet III | 550 | 495.880 créditos |
| 05:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 05:00 | EMP Charge | 5 | 100.000 créditos |
| 06:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 06:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 06:00 | Ember III | 550 | 495.660 créditos |
| 07:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 07:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 07:00 | Rivet III | 550 | 495.880 créditos |
| 08:00 | Ember II | 4.450 | 1.247.780 créditos |
| 08:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 08:00 | EMP Charge | 5 | 100.000 créditos |
| 09:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 09:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 09:00 | Lancet III | 150 | 135.240 créditos |
| 10:00 | Scatter III | 550 | 495.880 créditos |
| 10:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 10:00 | EMP Charge | 5 | 100.000 créditos |
| 11:00 | EMP Charge | 5 | 100.000 créditos |
| 11:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 11:00 | Lancet II | 4.450 | 1.247.780 créditos |
| 12:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 12:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 12:00 | Scatter III | 550 | 495.880 créditos |
| 13:00 | Lancet III | 150 | 135.240 créditos |
| 13:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 13:00 | Ultra Core | 10.000 | 400.000 créditos |
| 14:00 | Ultra Core | 10.000 | 400.000 créditos |
| 14:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 14:00 | Ember II | 4.450 | 1.247.780 créditos |
| 15:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 15:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 15:00 | Lancet III | 150 | 135.240 créditos |
| 16:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 16:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 16:00 | Ember III | 550 | 495.660 créditos |
| 17:00 | Rivet II | 4.450 | 1.247.780 créditos |
| 17:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 17:00 | EMP Charge | 5 | 100.000 créditos |
| 18:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 18:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 18:00 | Scatter III | 550 | 495.880 créditos |
| 19:00 | Ember III | 550 | 495.660 créditos |
| 19:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 19:00 | EMP Charge | 5 | 100.000 créditos |
| 20:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 20:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 20:00 | Rivet II | 4.450 | 1.247.780 créditos |
| 21:00 | Advanced Plasma | 25.000 | 500.000 créditos |
| 21:00 | Ultra Core | 25.000 | 1.000.000 créditos |
| 21:00 | Rivet III | 550 | 495.880 créditos |
| 22:00 | Advanced Plasma | 10.000 | 200.000 créditos |
| 22:00 | Ultra Core | 50.000 | 2.000.000 créditos |
| 22:00 | Scatter II | 450 | 126.180 créditos |
| 23:00 | EMP Charge | 5 | 100.000 créditos |
| 23:00 | Advanced Plasma | 50.000 | 1.000.000 créditos |
| 23:00 | Ember II | 4.450 | 1.247.780 créditos |

<!-- market-day:end -->

Quando poucos pilotos usam o Leilão, os lotes são pequenos, para que um punhado de pilotos não receba milhares de tiros a cada hora; eles crescem conforme mais pilotos olham.

**Dar lances com um máximo.** Na folha de lance, ative *Dar lances automáticos até um máximo* e digite o máximo que você aceita pagar. O Leilão passa então a dar lances por você: ele pega o menor lance que o lote aceita e, sempre que alguém cobrir, dá outro, um aumento mínimo acima do maior lance, até o seu máximo e não além. O lance com que você lidera é o menor que supera o próximo melhor máximo, não o seu máximo: com máximos de 500 e 800 créditos num lote que abriu em 100, o mais alto lidera com 600, não com 800. Se dois máximos forem iguais, vence o que foi definido primeiro. Todo o seu máximo fica retido na sua carteira quando você o define, então nenhum lance automático pode falhar por falta de dinheiro; quando o lote termina, você paga só o lance vencedor e o resto volta, e, se alguém passar o seu máximo, tudo volta na hora e você é avisado. Num lote em que você lidera, o botão **Máximo** aumenta o seu máximo a qualquer momento ou o reduz até o seu lance atual. Definir um máximo não é um lance, mas todo lance conta para a regra de prorrogação, inclusive o que o Leilão dá. Definir um máximo tem um som suave próprio, no volume dos efeitos sonoros.

## A temporada e o reset {#the-season-and-the-wipe}

O Leilão segue a temporada (veja a [Linha do tempo do reset](/wiki/03-Mechanics/Wipe-Timeline.md)). Nos dois últimos dias não há taxas. A partir do dia 30, quando a contagem regressiva de cinco minutos do reset começa, ele fica fechado: nada é anunciado, comprado, pedido ou disputado com lances, um lote que termina então é cancelado e o lance devolvido, e você ainda pode cancelar os seus próprios anúncios. Um anúncio nunca dura além do fim da temporada.

No reset, **todo anúncio aberto volta para o vendedor** como itens soltos, e o reset então apaga os itens soltos como quaisquer outros (só fica o que você põe no [Cache de Transporte](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-)): então venda, ou cancele e ponha no Cache o que você quer guardar. Os lotes ainda abertos são cancelados e os lances devolvidos. As suas ordens de compra abertas também terminam: o preço que ainda retêm volta inteiro para a sua carteira, e o depósito se perde. Créditos e Thulium também não são zerados, até os [tetos](/wiki/03-Mechanics/Wipe-Timeline.md#the-caps): o dinheiro que volta para a sua carteira dos lances em lotes e das ordens de compra conta antes de os tetos serem aplicados.

## O que o Leilão não dá a você {#what-the-auction-does-not-give-you}

O Leilão serve para negociar o que você ganha, e é honesto sobre os seus limites.

- **Vender drops não é grind.** Os drops brutos de alienígenas são só recursos e valem de 0,4 a 0,9 por cento do que a mesma hora de caça no nível 5 paga em abates. O que o Mercado dá a um piloto novo é o equipamento que as missões dele pagam e de que ele não precisa (uma vez), os recursos das missões de Desafio, as caixas dos chefes de enxame e o que ele cria.
- **Não há comerciante.** Uma ordem de compra é de um piloto e é coberta com o dinheiro dele: o Leilão não compra de você por preço nenhum. As ordens de compra, em que um piloto diz o que quer comprar e por quanto, dão a quem vende um comprador sempre presente, e ao artesão, que compra materiais, cria equipamento na Montagem e o vende, um jeito de pedi-los; uma ordem também pode esperar um vendedor, ou expirar e queimar o depósito. Elas não mudam o primeiro ponto.
- **O equipamento da Loja não é para revenda.** O equipamento que você comprou na Loja não pode ser vendido de novo no Leilão: isso inclui a Quantum Laser I e II, o Light e o Basic Shield Core, Engine I e II, o primeiro grau de células e propulsores, os amps que a Loja vende e a munição comprada. A única Quantum Laser II vendável de um piloto é a que uma missão paga uma vez. A própria Loja recompra as unidades que você comprou nela e ainda tem sem instalar, por uma fração do preço dela (um pouco mais com a sua habilidade **Commerce**), e nada além disso: o que você ganhou, criou, comprou de outros pilotos ou recebeu de presente ela não recompra.
- **As placas vêm de missões.** As Velkonite e Orvium Reinforced Plates do Mercado são as que as missões de Desafio pagam. As placas da Forja ficam de fora; senão seriam a maior mercadoria do Mercado.

Se um anúncio parecer errado, avise do jeito de sempre: os administradores do jogo podem deixar um anúncio em espera, devolvê-lo, pausar o Leilão ou banir um piloto dele, e toda ação assim é registrada.
