<!-- wiki-i18n source: b26f72571d8cb3c2 -->
<!-- wiki-i18n title: Hangar -->
# O hangar em voo {#the-hangar-in-flight}

Você não precisa voltar à base para trocar de nave. De dentro de uma zona segura, você pode abrir a janela **Hangar** (o botão do armazém na barra de ferramentas, no canto superior esquerdo) e mudar o que está equipado, trocar para a outra configuração ou voar com outra nave sua, sem sair do jogo. A janela é a página Hangar da estação, com os mesmos slots, atributos e inventário, só que numa janela sobre o jogo. Veja [Inventário e equipamento](/wiki/03-Mechanics/Inventory.md) para saber como os itens se encaixam.

![The Hangar window in flight, opened at the station on its Drones view: the drones, the list of drone formations and the inventory](../../img/wiki-img/shots/hangar-window.jpg)

## Quando ele está aberto {#when-it-is-open}

Uma mudança só é permitida enquanto todas estas condições forem verdadeiras:

- **Uma zona segura protege você.** A estação de cada base de origem e todo portal têm um anel protetor (veja [Combate](/wiki/03-Mechanics/Combat.md)); a estação do Mission Control de um setor de fronteira não tem. Dentro dele você fica protegido depois de 5 segundos sem ser atingido e 15 sem disparar.
- **Você ficou fora de combate** por mais alguns segundos: **10** por padrão. Isso importa quando você chega já protegido, por um portal, com uma luta para trás.
- Você não está camuflado, nem dentro da janela do seu próprio EMP, nem perto do [buraco negro](/wiki/03-Mechanics/Black-Hole.md), e não tem nenhum foguete seu ainda no ar.

Reparos em andamento não impedem a mudança. Em qualquer outro lugar a janela Hangar ainda abre, mas só para leitura. Uma faixa âmbar diz o motivo e faz a contagem regressiva dos segundos quando se trata de uma espera (“Você estava em combate há pouco. Aguarde 6 s para mudar a nave.”). O servidor também impõe a regra, então nada consegue mudar uma nave em campo.

## O que você pode mudar {#what-you-can-change}

- **Equipar e desequipar qualquer coisa**, em todo tipo de slot: lasers, geradores (escudos, motores, núcleos adaptativos), lançadores de foguetes, extras, slots de habilidade, slots de drone e slots de blindagem, além dos amplificadores, células e propulsores encaixados neles. Arraste os itens para os slots, ou clique neles, exatamente como na estação. Sua nave acompanha na hora: atributos, lasers, habilidades e barra de atalhos.
- **Desequipar tudo.** O botão **Desequipar tudo**, no fim da coluna da esquerda do Hangar (na estação fica longe de **Jogar** de propósito, para que um clique em Jogar nunca esvazie a sua nave), esvazia de uma vez a configuração mostrada na visão **Nave**: os lasers, escudos, motores, núcleos adaptativos, lançadores de foguetes, extras e slots de habilidade **e os lasers e escudos nos slots dos seus drones**, com os amplificadores, células e propulsores encaixados neles. Tudo volta para o seu inventário, tudo ou nada. Seus **drones continuam seus** (um drone nunca é equipado em uma nave, então não há nada a tirar dele) e a **formação de drones** que você usa continua ativa. A outra configuração não é tocada. Em voo valem as regras de qualquer mudança: a partir de uma zona segura, fora de combate. A visão **Drones** tem um botão próprio que esvazia só os slots dos drones.
- **Qualquer uma das duas configurações.** Você pode preparar a configuração 2 enquanto voa com a configuração 1 e depois trocar com a tecla Trocar config. Um botão **Voar com config.** no hangar faz a mesma troca.
- **Qualquer nave.** Ative outra nave e você voa com ela de onde está. O modelo da sua nave muda diante de todos que estão por perto.
- **Um novo escudo, motor ou núcleo adaptativo começa vazio**, como na estação: a carga de escudo da configuração fica vazia até recarregar.
- **Formações de drones.** A tela Drones lista sob os seus drones as formações que você tem. Elas não são equipadas: em voo você arrasta uma da lista de Formações da barra de atalhos para um slot, e o clique ou a tecla desse slot a usa, com a mesma espera de 2 segundos de qualquer lugar, inclusive dentro de uma zona segura ([Formações de drones](/wiki/03-Mechanics/Formations.md)).
- **Lançadores de foguetes.** O cartão **Lançadores de foguetes** da visão **Nave** tem um slot em toda nave, dois na Protosaur e nas Ironclad. Um lançador de foguetes II a V só funciona num slot: arraste-o para o slot ou clique nele. Um slot vazio dispara como o RL1 embutido, e cada configuração tem os próprios slots ([Foguetes](/wiki/06-Items/Rockets.md#firing)).
- **Extras.** As quatro naves comuns, Protos, Kitefin, Ostirion e Nomad (as com que você começa ou que compra), têm 2 slots extras por configuração; as quatro naves que você fabrica na Montagem, Paragon, Ironclad, Wraith e Storm, têm 3. As Extra Slots CPUs do seu Skylab dão 3, 5 ou 7 a mais: 5, 7 ou 9 nas comuns e 6, 8 ou 10 nas fabricadas ([Extras](/wiki/06-Items/Extras.md#extra-slots-cpus)). Com a 0.4.10, um terceiro extra em uma nave comum foi desequipado e foi para o seu inventário: nada foi apagado, e você recebeu uma mensagem no chat.
- **Blindagem de casco.** Todas as naves têm [slots de blindagem](/wiki/06-Items/Hull-Plating.md#hull-plate-slots) para a blindagem de casco: as quatro naves da Loja têm 3, abertos desde o início, e as naves que você fabrica têm mais, cada um bloqueado até você pesquisá-lo no Skylab. Uma blindagem que você encaixa ou tira mantém a sua proporção de casco, e continua encaixada quando você troca de configuração.
- **Visual.** A seção **Visual** da visão Nave, depois da blindagem de casco, e a caixa **Pintura dos drones** da visão Drones abrem o **Guarda-roupa**, onde você experimenta skins, auras e rastros na sua nave girando antes de vesti-los. Onde o equipamento pode mudar, o visual também pode ([Cosméticos](/wiki/06-Items/Cosmetics.md)).
- **P.E.T.s.** A visão **P.E.T.** contém o Berço, onde um Cluster Chunk e uma Orvium Reinforced Plate viram um P.E.T., a P.E.T. Station (as vagas dela, onde está equipada e se está em ON) e o cruzamento. Em voo o Berço funciona (montar, coletar, cruzar e soltar), mas acoplar e desacoplar só dá com a nave pousada em uma estação ([P.E.T.s](/wiki/03-Mechanics/Pets.md)).

Vender não faz parte da janela: o martelo que abre o [Leilão](/wiki/03-Mechanics/Auction.md) pertence ao Hangar da estação, e o próprio Leilão é uma página da estação.

A página **Builds** da Biblioteca pode importar o que está equipado em uma das suas naves, em qualquer uma das duas configurações, como um build que você pode editar, orçar, salvar na sua conta e compartilhar ([Builds](/wiki/01-General/Recipe-Book.md#import)).

## Trocar de nave {#changing-ship}

A nave para a qual você troca fica com **o casco e os escudos que tinha** na última vez que você voou com ela, exatamente como se você tivesse iniciado um voo com ela. O anel não repara, então trocar de nave nunca cura você: a nave que você deixa mantém os danos que tem e volta com eles. Não dá para voar com uma nave destruída até você recuperá-la, o que é de graça e a devolve com no máximo 10.000 de casco e sem escudo, como um reaparecimento.

O que é seu continua sendo seu: a munição, os foguetes e a recarga deles, os tempos de recarga das habilidades, os boosters, o XP e os Slave Drones. O que pertencia à nave termina: um Shield Surge ou um Afterburner em andamento, os reparos, a trava no alvo, o ataque em curso e o rumo que você seguia. O equipamento encaixado continua na nave em que está encaixado.

## Equipamentos {#loadouts}

A barra **Equipamentos** sob o quadro de naves da página Hangar salva a nave que você está vendo, com tudo o que está instalado nela, e devolve um salvo em uma só etapa. Na janela, ela segue as regras desta página: uma zona segura e alguns segundos fora de combate, e uma folha mostra o que vai mudar antes de qualquer coisa mudar. Os itens de um equipamento ficam bloqueados ([Equipamentos](/wiki/03-Mechanics/Loadouts.md)). Em uma partida da [Arena](/wiki/03-Mechanics/Arena.md), sua configuração é copiada quando a partida abre.

## O reset e as suas naves {#the-wipe-and-your-ships}

O reset mantém **todas as naves que você tem**, com o casco cheio e os escudos vazios. Qual nave mantém o que está montado nela quem decide é o [Cache de Transporte](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-).

A única nave que você trava no Cache mantém o equipamento e, depois do reset, vira a sua nave ativa; sem nenhuma travada, a sua nave ativa mantém o equipamento. Uma nave travada é marcada com um cadeado no Hangar e não pode ser equipada, desequipada, convertida nem voada enquanto estiver travada; você pode destravá-la no Cache de Transporte antes do reset. A partir do dia 26 da temporada, cada cartão de nave diz se a nave mantém o equipamento no reset ou fica sem ele.

## Pedidos vindos de outras ferramentas {#requests-from-other-tools}

No servidor, o hangar também só muda a partir de uma zona segura: equipar, desequipar, excluir um item, recuperar uma nave ou ativar uma nave enquanto você voa recebe como resposta “Você só pode mudar a nave dentro de uma zona segura.” A troca de configuração é a exceção e funciona em qualquer lugar (uma vez a cada 5 segundos).
