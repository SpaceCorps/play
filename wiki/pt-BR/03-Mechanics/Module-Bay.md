<!-- wiki-i18n source: 2fd2ae37d0a1a10c -->
<!-- wiki-i18n title: Baía de módulos -->
# Baía de módulos {#module-bay}

Cada tipo de nave tem uma **grade de módulos**. O nível da nave abre as células, e nelas você instala **módulos**. Um módulo é um item que dá um bônus à sua nave enquanto está na grade. Abra o [Hangar](/wiki/03-Mechanics/Hangar.md) na estação e escolha a visão **Módulos**. A visão aparece quando o seu servidor tem a baía de módulos, e a janela do Hangar em voo não a tem: os módulos são trocados com a nave atracada.

<!-- wiki-search: módulo; módulos; baía de módulos; grade; célula; células; nível da nave; xp de nave; selo; selo de grupo; selo do clã; estilo de jogo; plating bar; flux cell; heartshard -->

## Uma grade para cada tipo de nave {#one-grid-for-each-hull}

Há uma grade para cada um dos nove tipos de nave. Todas as naves de um tipo a compartilham, seja qual for o projeto: uma Wraith RAPTOR usa a grade da Wraith, a Protosaur usa a da Protos e todos os níveis da Miyuki usam a da Miyuki. As duas configurações de uma nave usam a mesma grade.

Uma grade começa com algumas células abertas no meio. O resto está fechado, menos as rochas, onde nada cabe. Algumas células têm um [selo](#seals).

| Tipo de nave | Células iniciais | Nível máximo da nave | Todas custam | Rochas | Selos de grupo | Selos do clã |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: |
| Protos | 4 | 11 | 81.000 Thulium | 1 | 1 | 0 |
| Kitefin | 4 | 22 | 198.000 Thulium, 6 Heartshards | 1 | 1 | 1 |
| Ostirion | 5 | 26 | 246.000 Thulium, 9 Heartshards | 2 | 1 | 1 |
| Nomad | 5 | 35 | 351.000 Thulium, 16 Heartshards | 3 | 2 | 2 |
| Paragon | 6 | 42 | 474.000 Thulium, 25 Heartshards | 4 | 2 | 2 |
| Storm | 6 | 38 | 408.000 Thulium, 18 Heartshards | 2 | 1 | 2 |
| Miyuki | 8 | 38 | 405.000 Thulium, 20 Heartshards | 4 | 2 | 2 |
| Ironclad | 8 | 50 | 579.000 Thulium, 28 Heartshards | 4 | 2 | 2 |
| Wraith | 8 | 42 | 498.000 Thulium, 28 Heartshards | 6 | 2 | 2 |

## Nível da nave e XP de nave {#ship-level}

Cada tipo de nave tem o seu próprio **nível da nave**. Ele cresce com o **XP de nave**: quando você recebe XP pilotando uma nave de um tipo, esse tipo ganha a mesma quantidade como XP de nave. Contam os abates de alienígenas, as masmorras concluídas, as recompensas dos [portões solo](/wiki/03-Mechanics/Solo-Gates.md) e a primeira luz de uma Lanterna no [Deep Void](/wiki/03-Mechanics/Deep-Void.md). Recompensas de missões, a expedição e o pote de um grupo não dão XP de nave.

## Abrir células {#opening-cells}

Cada nível da nave deixa você abrir **uma** célula fechada. Você escolhe qual, mas ela precisa tocar por um lado uma célula aberta. Aperte **Abrir células**, escolha uma célula acesa e confirme. Uma célula aberta fica aberta: não pode ser fechada nem reembolsada.

Uma célula custa mais quanto mais longe está das células iniciais:

| Passos a partir das células iniciais | Preço |
| ---: | :--- |
| 1 | 6.000 Thulium |
| 2 | 9.000 Thulium |
| 3 | 12.000 Thulium e 1 Heartshard |
| 4 | 15.000 Thulium e 1 Heartshard |
| 5 | 18.000 Thulium e 1 Heartshard |
| 6 | 21.000 Thulium e 1 Heartshard |

Heartshards vêm, entre outros lugares, das [masmorras](/wiki/03-Mechanics/Dungeons.md) e dos [portões solo](/wiki/03-Mechanics/Solo-Gates.md). Se você não puder pagar, nada é cobrado.

## Conseguir módulos {#getting-modules}

Um módulo é feito como o resto do equipamento:

1. Pesquise-o no [Centro de Pesquisa](/wiki/03-Mechanics/Research.md).
2. Crie-o na Montagem. Ele pede Credits, Thulium e tempo, nenhum material.
3. Se quiser, reforce-o na [Forja](/wiki/06-Items/Forge.md). Um módulo forjado vale até 15 % a mais.

Os botões **Pesquisar**, **Criar** e **Forjar** de um módulo na baía levam você até lá. Um módulo nunca se desgasta. Ele não empilha, não pode ser vendido no Leilão e não cai de contêineres.

## Instalar módulos {#fitting-modules}

Seus módulos livres ficam listados ao lado da grade.

- **Com o mouse:** arraste um módulo para a grade, ou clique nele e depois em uma célula. **R** (por padrão) ou o clique direito gira, **M** (por padrão) espelha e **Esc** solta. Você pode mudar as duas teclas em **Configurações › Controles**.
- **Com o dedo:** toque em um módulo, toque em uma célula para ver onde ele ficaria e toque de novo para colocá-lo.

Um módulo só cabe em células abertas que nenhum outro módulo cubra. O jogo mostra em vermelho onde ele não pode ficar. Clique em um módulo instalado para usar **Mover** ou **Retirar**.

Um módulo fica em uma grade por vez. Para usá-lo em outro tipo de nave, retire-o antes. Você pode instalar quantas cópias de um módulo tiver e couberem, mas quando as cópias de um módulo somam mais de +20 %, cada cópia a mais conta menos (veja [Muitas cópias de um módulo](#many-copies)). Um módulo no Cache de Transporte não pode ser instalado. No inventário do Hangar, um módulo que está em uma grade tem uma marca de grade. Enquanto estiver ali, ele não pode ser descartado, consumido numa combinação na Forja nem colocado no Cache de Transporte.

## Os quatorze módulos {#the-fourteen-modules}

Há quatro tipos de módulo: **Casco**, **Arma**, **Propulsor** e **Relé**. Cada módulo tem um formato. O bônus dele é o bônus por célula, vezes o número de células, vezes o fator do formato. Formatos incômodos são mais difíceis de encaixar e têm um fator maior.

| Módulo | Tipo | Formato (células) | Fator de formato | Bônus por célula |
| :--- | :--- | :--- | ---: | :--- |
| Plating Bar | Casco | I (4) | 1,25 | +2 % de casco máximo |
| Shield Block | Casco | O (4) | 1,25 | +2 % de capacidade de escudo |
| Absorber T | Casco | T (4) | 1,4 | +1 % da absorção própria dos escudos |
| Shield Pip | Casco | Única (1) | 1,0 | +2 % de capacidade de escudo |
| Focus Lens | Arma | L (4) | 1,35 | +1,5 % de dano de laser |
| Crit Coil | Arma | S (4) | 1,5 | +1 % de chance de crítico |
| Penetrator | Arma | Linha (3) | 1,15 | +1,5 % de penetração de escudo |
| Drive Line | Propulsor | Linha (3) | 1,15 | +2 % de velocidade |
| Loop Engine | Propulsor | T (4) | 1,4 | -2 % de recarga das habilidades |
| Evasion Fin | Propulsor | Canto (3) | 1,2 | +0,8 % de esquiva |
| Flux Cell | Relé | O (4) | 1,25 | +8 de Flux máximo |
| Mender | Relé | S (4) | 1,5 | +4 % de cura realizada |
| Regen Coil | Relé | Dominó (2) | 1,1 | +0,3 Flux por segundo |
| Aura Bar | Relé | I (4) | 1,25 | as naves do seu grupo a até 800 unidades regeneram 0,25 % de escudo por segundo |

Um Plating Bar, por exemplo, dá 2 % x 4 x 1,25 = 10 % de casco máximo. A lista **Efeitos** ao lado da grade soma tudo o que está instalado.

O **Aura Bar** é um módulo de grupo. Cada nave do seu grupo a até 800 unidades da sua nave, inclusive a sua, regenera por segundo essa parte do próprio escudo máximo, também em combate. Os Aura Bars de uma mesma nave se somam, mas as auras de pilotos diferentes não: uma nave recebe só a aura mais forte ao alcance, então dez pilotos com Aura Bars dão ao grupo uma aura, não dez. Cada Aura Bar a mais continua somando, mas cada vez menos: os primeiros 2,5 % por segundo contam por inteiro, do que fica entre 2,5 % e 5 % por segundo conta 50 %, e do que fica acima de 5 % por segundo conta 25 %. O bônus de uma fileira completa conta antes disso, então uma fileira completa continua valendo a pena. O mesmo vale nas partidas de Arena e Ranked, onde uma nave sozinha na sua equipe recebe a própria aura.

## Muitas cópias de um módulo {#many-copies}

As cópias de um módulo contam por inteiro até **+20 %** (20 pontos para chance de crítico e esquiva). É o total de todas as cópias, depois das células, do fator de formato, das fileiras completas e da Forja. Acima de +20 %, cada cópia a mais rende cada vez menos, e o total é de no máximo **+30 %**. Uma redução conta do mesmo jeito pelo seu tamanho: a redução de recarga do Loop Engine nunca passa de -30 %.

Por exemplo, quatro Plating Bar somam +40 % de casco máximo, e sua nave recebe +28,6 %. Não importa quantas você instale, o total nunca passa de +30 %.

- A lista **Efeitos** ao lado da grade mostra o número que sua nave realmente recebe. Uma linha termina com “(limitado)” quando as cópias de um módulo por trás dela passam de +20 %.
- Módulos diferentes continuam somando. A capacidade de escudo é o único bônus que dois módulos dão (Shield Block e Shield Pip), então juntos podem chegar a quase +60 %.
- O Flux Cell e o Regen Coil dão uma quantidade de Flux, então contam em relação à base da nave: 100 de Flux mais um bônus do tipo de nave (um Wraith tem 125) para o Flux Cell, e 2 de Flux por segundo para o Regen Coil. Até +20 % dessa base conta por inteiro, e o total é de no máximo +30 % dela; o que os atributos do seu piloto somam vem por cima. Um único Flux Cell em um Wraith (+40 de Flux) já conta como +33,7 de Flux.
- O Aura Bar dá uma taxa própria, e esta regra não o atinge.

## Fileiras completas {#full-rows}

Uma fileira está **completa** quando todas as suas células, fora as rochas, estão cobertas por um módulo. Um selo fechado na fileira impede que ela fique completa.

- Uma fileira completa dá **+10 %** a cada módulo nela.
- Se todos os módulos da fileira completa são de um mesmo tipo, ela dá **+20 %** no lugar.
- Uma fileira completa que tem uma rocha dá apenas **metade** disso: **+5 %**, ou **+10 %** se todos os seus módulos são de um mesmo tipo. Com uma rocha ou com várias, é a mesma metade.
- Um módulo que está em várias fileiras completas recebe a melhor delas, uma vez.

O Plating Bar acima, em uma fileira completa de módulos de casco sem nenhuma rocha, dá 12 % de casco máximo. Em uma fileira completa com uma rocha, dá 11 %.

## Estilo de jogo {#play-style}

A grade dá nome ao estilo de jogo da sua nave pelos tipos de módulo que ela leva. Conta o tipo que cobre mais células. Um segundo tipo também conta se cobrir pelo menos a metade. É só um nome e não muda número nenhum.

| Tipos | Estilo de jogo |
| :--- | :--- |
| Casco | Baluarte |
| Arma | Atacante |
| Propulsor | Desbravador |
| Relé | Médico |
| Casco e Arma | Vanguarda |
| Casco e Propulsor | Aríete |
| Casco e Relé | Guardião |
| Arma e Propulsor | Saqueador |
| Arma e Relé | Bateria |
| Propulsor e Relé | Salva-vidas |

## Selos {#seals}

Uma célula selada não se abre com um nível da nave. Um selo se abre só para o tipo de nave que você pilotava quando o conquistou, então cada tipo precisa da própria partida.

- **Selos de grupo** se abrem quando você conclui o estágio 3 de uma [masmorra](/03-Mechanics/Dungeons.md) dentro do limite de tempo (165 minutos) e [é pago por essa vitória](/03-Mechanics/Dungeons.md#who-is-paid). Uma vitória que não paga nada, como um segundo estágio 3 no mesmo dia UTC, não abre nada. Os selos se abrem no tipo de nave em que você voou por mais tempo na partida da masmorra, e todos os selos de grupo desse tipo de nave se abrem juntos.
- **Selos do clã** se abrem quando um [guardião do clã](/wiki/03-Mechanics/Clans.md#clan-wardens) é destruído e você causou pelo menos 0,1 % do dano. Todos os selos do clã do tipo de nave se abrem juntos.

Uma célula de selo aberta é usada como qualquer outra célula aberta. Ela continua aberta se você sair do clã.

## O reset {#the-wipe}

O [reset](/wiki/03-Mechanics/Wipe-Timeline.md) mantém seu XP de nave, as células abertas, seus selos e todos os módulos, na grade ou no inventário.
