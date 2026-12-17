<!-- wiki-i18n source: 8744540e231a0dfa -->
<!-- wiki-i18n title: Forja -->
# A Forja {#the-forge}

<!-- wiki-search: forge; forja; subir de grau; subida de grau; grau; graus; soquete; soquetes; sockets; sintonizar; sintonização; reorganizar; reorganização; shard; shards; echo; echo shard; lattice; lattice shard; heartshard; integridade; fratura; fraturas; reparar; reparo; combinar; combinação; fusão; tainted; godly; rupturing; eternal; maculado; divino; rompedor; eterno; awakened; resonant; radiant; ascendant; desperto; ressonante; radiante; ascendente; tinkerer's badge -->

A **Forja** é a segunda aba da página da Montagem (e da janela da Montagem em voo). Ela faz três coisas com o equipamento que você tem: **eleva um item em um grau** por créditos e drops de alienígenas, **sintoniza seus soquetes** com shards (é assim que você escolhe seus bônus) e **combina duas cópias** de um item em uma que mantém o melhor das duas. Uma subida de grau nunca falha, e um bônus novo entra em um item quando você o escolhe em uma oferta ou, com 25% de chance a cada subida de grau, como bônus grátis. (Antes da 0.5.7 os graus se chamavam Maculado, Divino, Rompedor e Eterno, e uma etapa podia falhar; agora se chamam Desperto, Ressonante, Radiante e Ascendente.) Ela substituiu a antiga Câmara de Fusão, que exigia cinco itens idênticos e deixava o resultado a cargo de um sorteio de 25%.

## O que pode ser forjado {#what-can-be-forged}

Lasers, amplificadores de laser, núcleos de escudo, células de escudo, motores, propulsores, núcleos adaptativos, Repair Drones e [blindagem de casco](/wiki/06-Items/Hull-Plating.md): qualquer peça de equipamento que possa levar [bônus de encantamento](/wiki/06-Items/Overview.md). Ela pode estar no seu inventário, em uma nave (continua lá e funciona com o novo grau na hora) ou encaixada em outro item. Drones, naves, munição, recursos e boosters não podem ser forjados, e nada no Cache de Transporte ou montado no Módulo de motores ou no Módulo de defesa do seu Skylab também pode: retire-o primeiro.

A lista de equipamentos tem um seletor **Todos / Equipados / No inventário** ao lado dos outros filtros. **Equipados** mostra o que está numa nave ou encaixado em outro item, **No inventário** o que está solto, e uma linha sob o título diz quantas peças o seletor esconde. Enquanto você escolhe o doador de uma combinação, “Equipados” fica em pausa, porque um doador precisa estar solto.

Um menu **Nave** ao lado do filtro de tipo mostra só as peças de uma das suas naves (uma peça encaixada em outro item conta para a nave em que está o hospedeiro dela). Ele fica em pausa em “No inventário” e enquanto você escolhe o doador de uma combinação. O cartão ao passar o mouse, o cabeçalho do painel e a base da combinação dizem onde uma peça está: *Em Kitefin, configuração 1* (uma blindagem de casco: as duas configurações) e no que ela está encaixada. **Ctrl+F** (Cmd+F no Mac) põe o cursor na caixa de busca do cabeçalho da Montagem; ela filtra a lista da aba aberta (receitas pelo que fazem e pedem, equipamento por nome, tipo e grau), e Esc a limpa. Sob *Soquetes despertos* o painel avisa quando um atributo da peça é baixo demais para receber um bônus, e é por isso que um Impulse Thruster comporta um bônus e um Momentum Thruster dois.

## Subir de grau {#tier-up}

Escolha um item e o painel mostra o grau dele, o grau que ele alcançaria, o que isso muda (quantos bônus ele pode comportar e o tamanho deles) e o preço, com o que você tem de cada parte: em verde quando você tem o bastante, em vermelho quando não tem, e quantos faltam. Quando você tem tudo, **Subir de grau** eleva o item em exatamente um grau. Não há saltos: para chegar a Ascendente, um item passa por Desperto, Ressonante e Radiante, cada um com o seu preço.

| Etapa | Créditos | Thulium | Materiais |
| :--- | :---: | :---: | :--- |
| Padrão para Desperto | 10.000 | – | 5 Ship Fragment, 15 Daraxium |
| Desperto para Ressonante | 56.000 | – | 32 Ship Fragment, 48 Nyxite |
| Ressonante para Radiante | 267.000 | – | 23 Reinforced Hull Plate, 140 Cataclysite, 2 Dark Matter Plate |
| Radiante para Ascendente | 833.000 | 2.667 | 11 Power Core, 320 Quorvium, 2 Dark Matter Plate |

- Os **materiais** vêm das suas pilhas soltas: itens em uma nave e pilhas no Cache de Transporte não são usados. O painel avisa quando os que faltam estão no cache.
- **Uma etapa sempre funciona.** Ela custa o que uma etapa custava em média antes de a Forja ter soquetes, e desperta mais um soquete no item (veja [Bônus por grau](#buffs-by-tier)).
- **Sua perícia Commerce** reduz os créditos e o Thulium de uma etapa, e os créditos de uma combinação, em até 15% no nível 100 ([Perícias do piloto](/wiki/03-Mechanics/Pilot-Skills.md)). A tabela mostra o preço no primeiro nível e o painel o que você paga; os materiais não mudam.
- **Cada bônus que o item tem** é sorteado de novo na faixa do novo grau e fica com o melhor valor. O resultado aparece acima do painel; o item continua selecionado, então a próxima etapa dele já está na tela.
- **Um bônus grátis, com 25% de chance.** Cada subida de grau sorteia uma vez. Se acertar, um bônus é colocado de graça em um soquete vazio do item: nenhum Echo Shard, nenhum Lattice Shard e nenhuma integridade são gastos. O atributo dele é sorteado entre os atributos do item que ainda não têm bônus, todos com a mesma chance, e não há oferta para escolher. O bônus é sorteado na faixa de tamanho do grau que o item acabou de alcançar e, daí em diante, é um soquete sintonizado comum (uma reorganização, uma combinação e as fraturas o tratam como qualquer outro bônus). O soquete que a etapa desperta conta como vazio, então uma etapa que desperta um soquete sempre tem um para preencher; sem soquete vazio não há sorteio. Em *Soquetes despertos* o painel diz se uma etapa pode dar um, e o resultado acima do painel nomeia o atributo e o valor quando um caiu.
- Subir de grau é instantâneo.
- **Os soquetes ficam sob a etapa.** Subir de grau e [Soquetes](#sockets) são uma só visão, **Melhorar**, com Subir de grau primeiro: o soquete que uma etapa desperta está na lista logo abaixo do botão, com o botão Sintonizar, então você não troca de visão para usá-lo.
- **Um Tinkerer's Badge** (um [item especial](/wiki/06-Items/Special-Items.md#tinkerers-badge)) eleva uma peça em um grau sem créditos, sem Thulium e sem materiais, já a partir de Padrão. É uma etapa que não custa nada: desperta um soquete, sorteia de novo os bônus que a peça tem e sorteia o bônus grátis com a mesma chance, como uma etapa paga.

### Placas de Dark Matter {#dark-matter-plates}

As duas últimas etapas pedem **2 Dark Matter Plates** cada um, além de tudo o mais. Uma placa é prensada na [Montagem](/wiki/06-Items/Overview.md) a partir de **5 Dark Matter, 1 Velkonite Reinforced Plate e 1 Orvium Reinforced Plate** (250 Thulium, 2 minutos), então uma etapa exige 10 Dark Matter, 2 Velkonite Reinforced Plates e 2 Orvium Reinforced Plates. A Dark Matter vem do [buraco negro](/wiki/03-Mechanics/Black-Hole.md): cerca de cinco foguetes N.I.K.E. (veja [Foguetes](/wiki/06-Items/Rockets.md)) rendem dez; uma N.I.K.E. que encontra uma nave no caminho atinge essa nave e não rende nenhuma. As placas são tiradas das suas pilhas soltas como os outros materiais, e o painel as nomeia se faltarem. O último nível de cada cadeia de melhoria também pede plates, 4 cada um ([Dark Matter e Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)).

### Bônus por grau {#buffs-by-tier}

| Grau | Máximo de bônus | Tamanho de cada bônus | Cristal da etapa |
| :--- | :---: | :---: | :--- |
| Desperto | 1 | +2% a +5% | Daraxium |
| Ressonante | 2 | +4% a +8% | Nyxite |
| Radiante | 3 | +6% a +11% | Cataclysite |
| Ascendente | 4 | +9% a +15% | Quorvium |

O equipamento feito antes da Forja mantém os bônus com que foi sorteado, e eles costumam ser menores que os da tabela (uma peça Ressonante daquela época pode ter +2%). Nada os aumenta sozinho: subir de grau sorteia cada bônus de novo na faixa do novo grau e fica com o melhor valor, e uma combinação fica com o melhor valor de cada atributo.

Um item não pode comportar mais bônus do que tem atributos: um núcleo de escudo tem quatro, um laser três, um motor ou um núcleo adaptativo dois, um Momentum Thruster dois, um Impulse Thruster um (o multiplicador dele, de 1,015 a 1,03, é pequeno demais para um bônus, e a Forja não sorteia bônus para multiplicador de 1,04 ou menos, então o bônus só pode estar na velocidade fixa), um Crit Amp I, um Repair Drone ou uma blindagem de casco um (o casco dela), os amps de crítico mais altos dois, os amps de dano e as células de escudo três. Quando o grau seguinte não comporta mais bônus do que o item consegue levar, o painel avisa: o grau então só deixa os bônus mais fortes. Os bônus de alcance nunca passam de +5%. Um Penetration Amp tem um único atributo, então leva um único bônus.

**Um grau comporta no máximo essa quantidade de bônus.** Cada etapa desperta um soquete no item, o que combina com o cristal da etapa: o Daraxium desperta o primeiro, o Nyxite o segundo, o Cataclysite o terceiro e o Quorvium o quarto. Um item tem tantos soquetes quantos o grau comporta e para os quais o item tem atributo: um núcleo de escudo de grau Ressonante tem dois, um de grau Ascendente tem os quatro, e um motor, que tem dois atributos, não tem um terceiro soquete para despertar. Um bônus entra em um soquete quando você o sintoniza com um Echo Shard e o escolhe na oferta, ou quando uma subida de grau o dá de graça. Uma **combinação** mantém o melhor bônus de cada atributo de duas cópias, até o limite do grau.

O **bônus de absorção de um escudo** (e a absorção extra de uma célula de escudo) multiplica o atributo, então vale pontos de [absorção](/wiki/03-Mechanics/Shields.md#2-shield-absorbance-damage-split-) em proporção a ele: +5% sobre os 55% de um Heavy Shield Core são +2,75 pontos, e +15% em cada peça do melhor conjunto (um Heavy Shield Core e três Absorption Shield Cell IV, 91% no total) são +13,65 pontos. Um conjunto Ascendente rende entre +8,2 e +13,65 pontos, cerca de 11 em média; com o Shield Absorbance Boost da Loja de PR (+10 pontos no limite; os pontos de reset de um reset compram 44 dos 100 níveis dele, +4,4 pontos), isso leva uma nave a cerca de 106%, e bem além disso com a pesquisa de Piloto Field Theory (até +10 pontos), o que o atributo permite: a penetração de escudo de quem ataca é descontada dele. Um conjunto Ressonante rende entre 3,6 e 7,3 pontos. Esses são os números de bônus sem nenhuma fratura sobre eles ([Integridade e fraturas](#integrity-and-fractures)).

Motores, propulsores, núcleos adaptativos e Repair Drones mudam muito pouco com um bônus percentual (um Engine II soma 7,5 de velocidade, então +12% são 0,9 pontos): forje-os se quiser o grau, não pelos atributos.

**O bônus de um Penetration Amp** multiplica a penetração dele: um bônus Ascendente (+9% a +15%) leva um Penetration Amp IV a 27,3 a 28,8 pontos por slot em vez de 25. Nada limita a penetração de um acerto, então cada ponto conta: no melhor laser (um Fusion Core, um Gemini e três Penetration Amp IV em cada laser), 10 + 12 + 75 dão 97%, e três bônus Ascendentes elevam isso a até 108% ([Lasers e munição](/wiki/06-Items/Lasers.md#shield-penetration-of-a-laser-hit)).

### Onde os materiais caem {#where-the-materials-drop}

| Material | Cai de |
| :--- | :--- |
| **Ship Fragment** | todo alienígena |
| **Daraxium** | [Seeker](/wiki/04-Aliens/Seeker.md), [Phantasm](/wiki/04-Aliens/Phantasm.md) |
| **Nyxite** | [Phantasm](/wiki/04-Aliens/Phantasm.md), [Bulwark](/wiki/04-Aliens/Bulwark.md) |
| **Reinforced Hull Plate** | [Bulwark](/wiki/04-Aliens/Bulwark.md), [Goombah](/wiki/04-Aliens/Goombah.md) |
| **Cataclysite** | [Bulwark](/wiki/04-Aliens/Bulwark.md), [Goombah](/wiki/04-Aliens/Goombah.md), [Crystalys](/wiki/04-Aliens/Crystalys.md) |
| **Power Core** | [Goombah](/wiki/04-Aliens/Goombah.md), [Crystalys](/wiki/04-Aliens/Crystalys.md) |
| **Quorvium** | [Goombah](/wiki/04-Aliens/Goombah.md), [Crystalys](/wiki/04-Aliens/Crystalys.md) |
| **Dark Matter Plate** | nenhum alienígena: a Montagem a prensa a partir de Dark Matter (o [buraco negro](/wiki/03-Mechanics/Black-Hole.md)) e das placas do Skylab |

Os cristais seguem os graus: o Daraxium é azul como o Desperto, a Nyxite é amarela como o Ressonante, a Cataclysite é laranja como o Radiante e o Quorvium é violeta como o Ascendente. Todas as fontes, com as chances e as quantidades, estão na página [Recursos](/wiki/06-Items/Resources.md) e na página de cada alienígena; o Resource Magnet Booster acrescenta 25% ao que uma caixa contém. Os [asteroides](/wiki/03-Mechanics/Asteroid-Mining.md#the-kinds) deixam tudo, menos a Dark Matter Plate, em seus fragmentos.

## Soquetes {#sockets}

O bloco **Soquetes** da visão **Melhorar** da Forja, sob Subir de grau, é onde você escolhe um bônus para um item. Escolha uma peça e o bloco lista seus soquetes, sua integridade e os shards que você tem. Um soquete fica **bloqueado** até que uma subida de grau o desperte (a linha dele diz em que grau e com a etapa de qual cristal), **vazio** depois de desperto e **sintonizado** quando leva um bônus. O bloco Subir de grau os conta: *Soquetes despertos 1 → 2 de 4*.

- **Sintonize** um soquete vazio com **Echo Shards**: 10 para o primeiro soquete de uma peça, depois 20, 40 e 80, então o preço sobe a cada soquete que tem um bônus, e um bônus grátis de uma subida de grau conta como um: uma peça que ganhou bônus grátis precisa de menos Echo Shards no total (o preço esmaecido de cada soquete vazio posterior mostra quanto vai custar). Os shards são gastos quando você aperta Sintonizar, e a Forja então apresenta uma **oferta**: dois dos atributos ainda livres, sorteados, cada um com o bônus que daria. **Escolha** um: você recebe o que a oferta mostrava. Quando resta só um atributo livre, as duas linhas são sorteios desse atributo, e podem sair iguais.
- Dá para juntar um **Heartshard** a uma sintonização ou a uma reorganização: ligue primeiro *Usar um Heartshard na próxima sintonização ou reorganização*, e a oferta lista no lugar todos os atributos livres da peça, cada um sorteado na metade superior de sua faixa, então é você quem escolhe o atributo.
- **Reorganize** um soquete sintonizado com **Lattice Shards** quando quiser outro atributo ali. Custa 2 Lattice Shards na primeira reorganização de uma peça, depois 3, 4, 4, 5, 7 e assim por diante (2 multiplicado por 1,25 uma vez para cada reorganização anterior, arredondado para cima), e parte da integridade da peça: 6 pontos, menos com Fabricação ([Integridade e fraturas](#integrity-and-fractures)). Uma folha pergunta antes, porque os shards e a integridade são gastos, o que quer que você escolha. A oferta é feita como a de uma sintonização, com os atributos livres e o que o soquete tem agora, cada um sorteado de novo, e traz, em toda a largura, um botão **Manter o atual**, para quando nenhum supera o bônus que o soquete tem.
- **Até você escolher, a peça espera.** Uma oferta aberta bloqueia a peça: nada mais funciona nela, e o painel avisa. Fechar o jogo não perde nada, a oferta está lá quando você volta. Uma oferta que ninguém responde é resolvida por você depois de 7 dias, na próxima vez que a Forja tocar na peça (basta selecioná-la lá): uma sintonização fica com o primeiro atributo da oferta, uma reorganização mantém o bônus atual. O Leilão e as melhorias de módulos da Montagem nunca resolvem uma oferta, recusam a peça até que a Forja o tenha feito, então abra a peça primeiro na Forja.
- **Reparar** restaura 12 de integridade pelo dobro dos Lattice Shards que a próxima reorganização custaria. Não diminui a contagem de reorganizações, então o preço da próxima reorganização continua o mesmo.
- **O medidor** mostra a integridade com uma marca em cada ponto em que mais uma fratura se abre (a primeira se abre com o primeiro ponto perdido), e, ao passar o mouse, diz qual atributo cada fratura levou. Um soquete sintonizado cujo bônus perdeu pontos por causa de uma fratura mostra os dois números (um bônus de +9% com duas fraturas: *−4% por fraturas (sorteado: +9%)*), e um que ficou em nada diz *Fraturado por completo: sem bônus*. O soquete continua sintonizado e seu bônus é +0%.
- **Só as pilhas soltas são gastas.** Os shards no Cache de Transporte não, e o painel avisa quando os que faltam estão lá. Os shards não podem ser comprados, vendidos nem colocados no Leilão, e nem a sorte nem o Resource Magnet Booster os aumentam.

### De onde vêm os shards {#where-the-shards-come-from}

Sintonizar os quatro soquetes de uma peça custa 150 Echo Shards (10 + 20 + 40 + 80), e as primeiras 16 reorganizações dela custam 283 Lattice Shards. Eles vêm dos [Portões solo](/wiki/03-Mechanics/Solo-Gates.md) e das [Masmorras](/wiki/03-Mechanics/Dungeons.md), além do que esses pagam de resto, e de alguns Echo Shards de alienígenas:

| Fonte | Echo Shards | Lattice Shards |
| :--- | :---: | :---: |
| Portão solo: Alpha Rift | 4 | 6 |
| Portão solo: Beta Breach | 9 | 13 |
| Portão solo: Gamma Foundry | 18 | 27 |
| Portão solo: Delta Siege | 29 | 44 |
| Portão solo: Omega Vault | 34 | 54 |
| Portão solo: Davidski's Nightmare | 34 | 54 |
| Masmorra do clã: etapa 1 | 24 | 10 |
| Masmorra do clã: etapa 2 | 16 | 12 |
| Masmorra do clã: etapa 3 | 16 | 14 |

- Os **portões solo** pagam seus shards a cada conclusão, as **masmorras do clã** a cada conclusão paga de uma etapa.
- Os **Heartshards** vêm com a primeira conclusão de cada portão e de cada etapa de masmorra na temporada (1) e com 5% de chance de mais 1 a cada conclusão. Os NPCs raros também os soltam: 10% o Davidski, 5% o Dormant Force e o Tesseract. A página [Recursos](/wiki/06-Items/Resources.md#heartshard) tem o resto.
- Os **alienígenas** soltam apenas Echo Shards, e poucos: de 0,8% por abate num Seeker a 40% num Crystalys ([Echo Shard](/wiki/06-Items/Resources.md#echo-shard)).

## Combinar {#merge}

Duas cópias do mesmo item (dois Light Shield Cores, dois Quantum Laser II) viram uma. Mude para **Combinar** e clique no item que você quer manter (a **base**), depois em uma segunda cópia (o **doador**). O painel mostra o resultado antes de você confirmar.

- **A base é mantida.** Ela continua no lugar dela: pode estar em uma nave, ou encaixada em outro item, e os módulos encaixados nela ficam. **O doador é consumido.** Ele precisa estar solto (não em uma nave, não encaixado), e os módulos encaixados nele voltam ao seu inventário.
- **O resultado tem o maior dos dois graus** e, para cada atributo, o **melhor dos dois valores**.
- **Ele nunca comporta mais bônus do que o grau dele permite.** Se os dois itens juntos têm mais bônus do que o grau do resultado comporta, os melhores são mantidos e o resto é descartado; a tabela os marca (riscados, “acima do limite”). Para comportar mais bônus, suba o item de grau primeiro. Uma combinação nunca sorteia nada: o que a prévia mostra é o que você recebe.
- **Uma combinação custa créditos conforme o grau que gera**: 5.000 para Desperto, 25.000 para Ressonante, 100.000 para Radiante, 250.000 para Ascendente. Nenhum material. Sua perícia Commerce reduz os créditos como os de uma etapa.
- Uma combinação que não mudaria nada (o resultado não é melhor que a base) é recusada. Uma integridade melhor sozinha não conta: uma combinação não é um reparo.
- **Integridade.** A integridade do resultado é a média da integridade das duas peças (arredondada para baixo) menos 6, nunca abaixo de 0, e o número de reorganizações dele é o maior dos dois: duas peças inteiras se combinam numa peça com 94. O resultado mantém a ordem das fraturas da base: o mesmo atributo é atingido primeiro. Veja [Integridade e fraturas](#integrity-and-fractures).
- Depois de uma combinação, o resultado continua selecionado e o espaço do doador fica vazio: coloque o próximo doador ou volte para Melhorar.
- **A etiqueta**: a peça combinada só é **vendável** (pode ser vendida no [Leilão](/wiki/03-Mechanics/Auction.md#marketable-items)) se a base e o doador também eram. A pré-visualização avisa.

Uma combinação não multiplica um item. Seu uso é escolher: um núcleo Ressonante com os atributos que você quer, ou um grau movido para o item da sua nave sem tirá-lo.

## Integridade e fraturas {#integrity-and-fractures}

Toda peça de equipamento tem uma **integridade** de 0 a 100. Uma peça em que ninguém mexeu está em 100. Uma peça que você fabrica na Montagem ou consegue como saque (da caixa de um alienígena, de um enxame ou de um Warden, ou como carta de equipamento de uma masmorra do clã) começa em algum ponto entre 70 e 100; o que você compra ou ganha, e tudo o que você tinha antes da 0.5.7, está inteiro. Reorganizar um soquete (custa um Lattice Shard) custa integridade: 6 pontos, 5 a partir do nível 29 de Fabricação e 4 a partir do nível 84 ([Perícias do piloto](/wiki/03-Mechanics/Pilot-Skills.md)); uma peça que não tem mais do que isso sobrando não pode ser reorganizada. Um reparo devolve 12 pontos (veja [Soquetes](#sockets)).

Cada 12 pontos abaixo de 100 é uma **fratura**, e 12 já começados contam: uma peça entre 99 e 88 tem uma, entre 87 e 76 tem duas, e assim por diante, até 8. Uma fratura tira 2 pontos do bônus de um atributo: um bônus de +9% com duas fraturas sobre ele fica em +5%. As fraturas atingem os atributos do item em revezamento, numa ordem fixa para cada peça: a primeira fratura atinge um atributo, a segunda o seguinte, e quando todos já tiveram uma a rodada recomeça. Um atributo sem bônus também é atingido: as fraturas dele esperam e passam a contar no momento em que você sintoniza um bônus nele. Um bônus nunca desce abaixo de +0%, então uma fratura nunca deixa uma peça pior que o item simples. Um item com um único atributo para receber bônus (uma Hull Plating, um Repair Drone, um Crit Amp I, um Penetration Amp, um Impulse Thruster) recebe todas as fraturas nesse atributo: com 8 fraturas, 16 pontos, não sobra nem um bônus de +15%.

O que o inventário, o hangar, o leilão e a Forja mostram de uma peça danificada é aquilo com que ela **voa**: as fraturas já foram descontadas e a lista das fraturas fica ao lado. Uma subida de grau e um aprimoramento de módulo deixam a integridade como está; uma [combinação](#merge) a define como a média das duas peças menos 6.

**Os módulos da grade de módulos de uma nave nunca se desgastam.** Um módulo novo está sempre inteiro, uma reorganização não tira integridade dele e uma combinação o deixa inteiro. Reorganizar continua custando Lattice Shards, e esse preço sobe a cada reorganização.

## O reset da temporada {#the-season-wipe}

Uma peça que o [reset](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) mantém (uma montada na nave que mantém o equipamento, uma montada no seu Skylab, uma no Cache de Transporte) mantém tudo o que a Forja fez com ela: seu grau, seus soquetes sintonizados e os bônus deles, sua integridade, seu número de reorganizações e uma oferta que ainda esteja aberta. O reset não repara nada e não quebra nada. Os shards são recursos como os minérios: o reset destrói os soltos, e os que você coloca no Cache de Transporte são mantidos (1 kg cada).

## Melhorias de módulos na Montagem {#module-upgrades-in-the-assembly}

Os três melhores lasers, os melhores amps de laser, as células de escudo e os propulsores dos níveis II a IV, os motores e os Adaptive Cores dos níveis II e III, e o Heavy Shield Core não são vendidos, e a Montagem só faz cada um depois que você pesquisa a tecnologia dele no Skylab ([Pesquisa](/wiki/03-Mechanics/Research.md)). Você os faz na aba **Criação** da Montagem, melhorando a peça um degrau abaixo: um Damage Amp III em um **Damage Amp IV**, um Crit Amp III em um **Crit Amp IV**, uma Capacity Shield Cell I em uma **Capacity Shield Cell II** (e daí em III e IV; as Absorption Shield Cells, os Impulse Thrusters e os Momentum Thrusters sobem do mesmo jeito), um Basic Shield Core em um **Heavy Shield Core**, um Engine I em um **Engine II** e daí em um **Engine III**, um Adaptive Core I em um **Adaptive Core II** e daí em um **Adaptive Core III**, um Quantum Laser II em um **Quantum Laser III**, um Quantum Laser III em um **Starfire-III** e um Starfire-III em um **Helios Beam**. O que a Forja tem a ver com isso é o grau. O primeiro nível de cada linha de amps (o Damage Amp I, o Crit Amp I e o Penetration Amp I) é vendido na Loja; os níveis II a IV de cada linha são feitos do mesmo jeito.

- **O grau permanece.** Uma melhoria consome uma cópia da peça, e o novo item tem o grau dessa cópia: um Damage Amp III Ressonante faz um Damage Amp IV Ressonante, um Padrão faz um Damage Amp IV Padrão. O que você pagou à Forja não se perde. A melhoria não acrescenta grau nenhum por conta própria, então uma peça Padrão sempre gera um resultado Padrão.
- **Os bônus ficam.** O novo item mantém os bônus da peça que você consome: os mesmos atributos com os mesmos valores, sem sortear nada de novo (um Damage Amp III Ressonante com dois bônus faz um Damage Amp IV Ressonante com esses dois bônus, um com um só bônus faz um com esse único bônus). Todo atributo de uma peça também é atributo da melhoria dela, então cada bônus encontra o seu lugar, e uma melhoria nem sintoniza um soquete vazio nem tira um bônus. Os bônus ficam definidos no momento em que você coloca a tarefa na fila, e o que você coleta é o que foi definido: esperar para coletar não muda nada, e se você cancelar a tarefa, volta exatamente a mesma peça, com o grau e os bônus que tinha. Uma tarefa colocada na fila antes desta regra mantém os bônus com que foi sorteada. A parte que custa é o que a Forja fez da peça: uma peça Ascendente representa mais de um milhão de créditos em etapas da Forja, e a melhoria mantém tudo isso. **A integridade da peça e o número de reorganizações dela também ficam com ela**: um aprimoramento não é um reparo e não apaga nenhuma fratura.
- **Placas.** Além de Thulium e do que os alienígenas deixam cair, toda melhoria de módulo exige placas. O último nível exige **4 Dark Matter Plates** e pelo menos uma Ancient Control Unit: um amp, uma célula ou um propulsor de nível IV, o Heavy Shield Core, o Engine III, o Adaptive Core III e o Helios Beam. As etapas anteriores exigem **Velkonite Reinforced Plates**: 2 para um amp de nível II ou III, 4 para uma célula ou um propulsor de nível II ou III, 3 para um Quantum Laser III, 4 para um Engine II ou um Adaptive Core II e 8 para um Starfire-III (o Helios Beam exige também 18 Orvium Reinforced Plates). Os alienígenas não deixam cair nenhuma delas. A Forja do seu [Skylab](/wiki/03-Mechanics/Skylab.md) faz as placas de Velkonite e de Orvium a partir do minério, 40 de minério de Velkonite por placa no nível 1 da Forja. Um Coletor de Velkonite de nível 1 extrai 10 de minério por hora, então as placas de um amp de nível III são 8 horas de mineração e as de uma célula ou de um propulsor de nível III, 16 (4 e 9 horas com um coletor de nível 5). A Montagem prensa uma [Dark Matter Plate](/wiki/03-Mechanics/Dark-Matter.md) a partir de 5 Dark Matter, uma Velkonite Reinforced Plate, uma Orvium Reinforced Plate e 250 Thulium, depois que você pesquisa a receita da plate. De onde vem cada material está na página [Recursos](/wiki/06-Items/Resources.md). As etapas da própria Forja exigem drops e créditos, e as etapas mais altas exigem também Dark Matter Plates (Ressonante para Radiante: 23 Reinforced Hull Plates e 2 Dark Matter Plates; Radiante para Ascendente: 2 Dark Matter Plates): as mesmas plates do último nível de uma melhoria de módulo.
- **Qual cópia é usada.** Você escolhe. Quando você tem cópias que diferem (outro grau ou outros bônus), o cartão da receita as mostra como uma fileira de blocos: clique na que quer usar, e a linha sob os blocos mostra no que ela se torna (“Damage Amp III Ressonante”, depois “Resultado: Damage Amp IV Ressonante”). Se você não escolher nenhuma, vai a mais simples: o menor grau primeiro, e entre cópias de um mesmo grau a mais antiga, sejam quais forem os bônus delas. Uma cópia Ressonante ou melhor nunca é usada enquanto houver uma mais simples solta. Usar uma cópia acima de Padrão pergunta antes e diz o nome do item.
- **Quais cópias podem ser usadas.** As soltas: uma cópia em uma nave (em um slot de habilidade também), encaixada em outro item, montada no Módulo de motores ou no Módulo de defesa do seu Skylab, com células ou propulsores próprios encaixados nela, ou no [Cache de Transporte](/wiki/03-Mechanics/Cargo.md) não pode ser usada, e a Montagem avisa. Retire-a da nave ou do cache primeiro. Duas melhorias iniciadas juntas não podem usar a mesma cópia.

- **O Quantum Laser III também é uma melhoria.** Ele é feito a partir de um **Quantum Laser II**, o laser da Loja (com 1.500 Thulium, 10 Ship Fragments e 3 Velkonite Reinforced Plates: veja [Lasers](/wiki/06-Items/Lasers.md)), e tudo o que foi dito acima vale: um Quantum Laser II Ressonante faz um Quantum Laser III Ressonante com os mesmos bônus, você escolhe a cópia, o cartão pergunta antes de consumir uma acima de Padrão, e o Quantum Laser II precisa estar solto: retire-o primeiro no hangar, e o botão Montar diz “Retire Quantum Laser II primeiro” até você fazer isso. O grau segue então adiante: um Quantum Laser III Ressonante faz um Starfire-III Ressonante.

- **O Starfire-III também é uma melhoria.** Ele é feito a partir de um **Quantum Laser III** (com 1.500 Thulium, 100.000 créditos, drops e 8 Velkonite Reinforced Plates: veja [Lasers](/wiki/06-Items/Lasers.md)), e tudo o que foi dito acima vale: um Quantum Laser III Ressonante faz um Starfire-III Ressonante com os mesmos bônus, você escolhe a cópia, o cartão pergunta antes de consumir uma acima de Padrão, e o Quantum Laser III precisa estar solto: retire-o primeiro no hangar, e o botão Montar diz “Retire Quantum Laser III primeiro” até você fazer isso. O grau segue então adiante: um Starfire-III Ressonante faz um Helios Beam Ressonante.

- **O Helios Beam também é uma melhoria.** Ele é feito a partir de um **Starfire-III** (com 2.000 Thulium, drops, 18 Orvium Reinforced Plates, 4 Dark Matter Plates e uma Ancient Control Unit: veja [Lasers](/wiki/06-Items/Lasers.md)), e tudo o que foi dito acima vale: um Starfire-III Ressonante faz um Helios Beam Ressonante com os bônus do Starfire-III, você escolhe a cópia, o cartão pergunta antes de consumir uma acima de Padrão, e o Starfire-III precisa estar solto. Um laser fica encaixado em uma nave e leva amps, então muitas vezes não está solto: retire-o primeiro no hangar (os amps dele voltam ao seu inventário), e o botão Montar diz “Retire Starfire-III primeiro” até você fazer isso.

As receitas, os custos delas e os números por trás da regra estão na [Visão geral dos itens](/wiki/06-Items/Overview.md#upgrading-modules) e, para o Quantum Laser III, o Starfire-III e o Helios Beam, na página [Lasers](/wiki/06-Items/Lasers.md).

## Servidores antigos {#old-servers}

Um servidor de jogo que não foi atualizado para a Forja mostra “A Forja ainda não está neste servidor” no lugar da aba; a Criação funciona como antes. Um cliente do jogo anterior à Forja mostra a antiga aba Fusão em um servidor atualizado e recebe o aviso para atualizar. Um servidor anterior à 0.5.7 não tem o bloco Soquetes, e um jogo anterior à 0.5.7 ainda pode abrir a Forja e lê-la, mas um servidor atualizado recusa toda mudança que ele pede (uma subida de grau, uma combinação, uma sintonização, uma reorganização, um reparo, um Tinkerer's Badge) com “Atualize o jogo para usar esta função.”
