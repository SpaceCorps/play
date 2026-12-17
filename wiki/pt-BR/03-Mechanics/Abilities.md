<!-- wiki-i18n source: 4e7b40985e42ef48 -->
<!-- wiki-i18n title: Habilidades -->
# Habilidades ativas da nave {#active-ship-abilities}

As habilidades são os botões que você pressiona no calor de uma luta: um escudo que volta, uma explosão de velocidade para sair do alcance, um reparo quando o seu casco está quase no fim. Elas vêm do **escudo, motor ou drone de reparo** que você encaixa nos **slots de habilidade** da sua nave, e quanto melhor o item, melhor a habilidade. Elas foram feitas para o momento em que você precisa delas, não para serem pressionadas a cada recarga: cada uma dura de dez a quinze segundos e depois descansa de um minuto e meio a dois minutos. Alguns [designs de naves](/wiki/03-Mechanics/Ship-Designs.md) têm mais uma, só deles: veja [Habilidades de nave](#ship-abilities).

Um piloto novo começa com uma: o **Repair Drone I** do kit inicial já vem encaixado no slot de habilidade da Protos, então o botão do Emergency Repair (`E` por padrão) está lá desde o primeiro minuto. Um segundo Repair Drone I do kit fica num slot extra: esse repara o casco devagar sozinho e não é uma habilidade (veja [Extras](/wiki/06-Items/Extras.md#repair-drones)).

![The Afterburner](../../img/wiki-img/shots/afterburner.jpg)
![Emergency Repair: repair drones beam the hull](../../img/wiki-img/shots/emergency-repair.jpg)
![Shield Surge: a bubble of shield around the ship and its drones](../../img/wiki-img/shots/surge.jpg)

## Slots de habilidade {#ability-slots}

Toda nave tem um número fixo de slots de habilidade no hangar:

- **Protos** (inicial): 1 slot
- **Kitefin**: 1 slot
- **Ostirion**: 2 slots
- **Nomad**: 2 slots
- **Paragon**: 3 slots
- **Storm**: 3 slots
- **Ironclad**: 4 slots
- **Wraith**: 3 slots

Um slot de habilidade aceita um **escudo**, um **motor** ou um **drone de reparo**, e cada um cria a sua própria habilidade. Arraste o item para o slot. A configuração 1 e a configuração 2 têm os seus próprios slots. No hangar, um clique em um escudo, um motor ou um drone de reparo o coloca no slot de costume, e no primeiro slot de habilidade livre quando todos os slots de costume dele (os de gerador ou, no drone de reparo, os de extras) estão ocupados.

- **Células de escudo e propulsores não cabem em um slot de habilidade.** Eles são módulos de escudos, motores e núcleos adaptativos.
- **Um item em um slot de habilidade não dá mais nada.** Ele não dá capacidade de escudo, recarga, absorção nem velocidade, e também não traz a lentidão que um escudo causa. O mesmo Heavy Shield Core ou fica em um slot de gerador, pelo escudo dele a todo momento, ou em um slot de habilidade, pelo Surge dele. A escolha é sua.
- Um escudo ou motor que tem células ou propulsores encaixados os devolve ao seu inventário quando você o arrasta para um slot de habilidade.
- Um drone de reparo em um slot de habilidade cria o Emergency Repair e não repara o casco por conta própria. O drone lento (**REP**) precisa de um drone de reparo em um slot extra.

## Vários módulos do mesmo tipo {#several-modules-of-one-kind}

Você pode encaixar **vários escudos, motores ou drones de reparo** nos slots de habilidade de uma configuração. Continua sendo uma habilidade, um botão e um tempo de recarga, só que mais forte:

- **O módulo de menor nível define a base.** O nível dele dá a força e o tempo de recarga. Um Heavy Shield Core ao lado de um Light Shield Core se comporta como dois módulos de nível I: um segundo módulo melhor compra o bônus e nunca uma força melhor nem um tempo de recarga menor.
- **Cada um dos outros módulos acrescenta 50% da base**, em soma e não em multiplicação. Os motores fazem o Afterburner **durar mais**: 15 s, 22,5 s com dois motores, 30 s com três, 37,5 s com quatro (o bônus de velocidade e o tempo de recarga não mudam). Os escudos fazem o Shield Surge **restaurar mais**, e os drones de reparo fazem o Emergency Repair **curar mais**, nos mesmos dez segundos: 100%, 150%, 200% e 250% do total para um, dois, três e quatro módulos.
- **Os módulos extras custam slots.** Uma nave com três slots de habilidade pode ter três de um tipo, ou um de cada, ou dois e um; a Ironclad, com quatro, pode ter quatro de um tipo, ou dois de um tipo e um de cada um dos outros dois. Uma Protos ou uma Kitefin tem um único slot e não pode empilhar; uma Ostirion ou uma Nomad pode ter dois de um tipo.
- Níveis iguais são simplesmente aquele nível. De dois módulos do mesmo nível, o de encantamento mais fraco define a base.

## As três habilidades {#the-three-abilities}

### Shield Surge (escudos), tecla `Q` (por padrão) {#shield-surge-shields-key-q}

Durante dez segundos o escudo da sua nave é **reparado**: o Surge restaura uma parte do seu escudo máximo de forma uniforme, até o máximo e nunca acima dele. Não é uma barreira e não muda como os acertos são divididos; ele devolve escudo, e o que devolveu fica. Ele não para quando você é atingido (a recarga comum espera 15 segundos depois de um acerto; o Surge não). Uma nave com o escudo cheio ganha pouco com ele, então pressione-o quando o escudo estiver se esgotando. O total nunca é menor que 60% da capacidade do próprio núcleo, de modo que uma nave com pouco escudo ainda recebe um reparo de verdade (até o máximo).

- Recusado dentro da proteção de uma zona segura e em uma nave sem escudo algum, para que um clique errado não o gaste.
- Os foguetes de penetração de escudo ainda passam em parte pelos escudos, como sempre passaram.

### Afterburner (motores), tecla `W` (por padrão) {#afterburner-engines-key-w}

A sua velocidade final é multiplicada pelo bônus do nível durante a duração. Ele não muda a manobrabilidade, a mira nem o dano recebido: transforma tempo em distância. Use-o para sair de uma luta, para chegar ao anel de uma estação ou de um portal, ou para alcançar um alvo que foge. Funciona em qualquer lugar, inclusive em zonas seguras. Mais motores fazem durar mais, não ir mais rápido.

### Emergency Repair (drones de reparo), tecla `E` (por padrão) {#emergency-repair-repair-drones-key-e}

Cura uma parte do seu **casco máximo de forma uniforme ao longo de dez segundos**, nunca acima do máximo. Os acertos não o interrompem: é uma habilidade de emergência e funciona sob fogo, na radiação do buraco negro, sob camuflagem e dentro de uma janela de EMP. Termina quando o tempo acaba ou quando a sua nave é destruída. Não mexe no seu escudo, não conta como um acerto e deixa o reparo lento REP como estava. Recusado com o casco cheio.

## Habilidades de nave {#ship-abilities}

Dez dos catorze [designs de naves](/wiki/03-Mechanics/Ship-Designs.md) vêm com uma habilidade que pertence ao design, não a um item. Ela não ocupa **nenhum slot de habilidade** e não precisa de nada encaixado: está lá enquanto você pilota o design. Tem um botão próprio, o quarto na coluna da barra de atalhos, e a tecla dela é `F` (por padrão) (você pode mudá-la nas configurações). Tem o seu próprio tempo de recarga, mantido como o das outras: trocar de configuração, saltar e se desconectar não o reiniciam, e uma nave destruída começa o voo seguinte com todas as habilidades prontas.

| Habilidade | Design | O que faz | Duração | Recarga |
| :--- | :--- | :--- | ---: | ---: |
| **Blink** | Storm NOTSUM, Ironclad TITANIC, Protosaur | Velocidade 2.500 na direção da sua ordem de movimento | 1 s | 120 s |
| **Chameleon** | Storm RECON, Protosaur | Invisível para todos os outros pilotos, inclusive no minimapa | até se quebrar | 60 s |
| **Target** | Storm RECON | Uma nave inimiga selecionada dentro do alcance do seu laser recebe 20% mais dano | 5 s | 60 s |
| **Slow** | Storm RECON | Uma nave inimiga selecionada dentro do alcance do seu laser voa 60% mais devagar | 4 s | 60 s |
| **Focus Fire** | Ironclad DUMA | As naves inimigas a até 1.000 unidades são obrigadas a atacar você | 5 s | 60 s |
| **Venom** | Wraith RAPTOR | 125.000 de dano direto ao casco de um alvo | 30 s | 120 s |
| **Diminisher** | Wraith BILLY | Você sofre 75% menos dano e causa 25% menos | 25 s | 120 s |
| **Heal Pod** | Storm BRATAN, Wraith MENATI | Uma cápsula cura as naves aliadas a até 600 unidades em 20.000 + 2% do casco máximo delas por segundo | 5 s | 120 s |
| **Shield Buff** | Wraith ATARAXIS | A sua capacidade de escudo dobra e regenera 2% do máximo por segundo | 10 s | 120 s |
| **Heal Pod** | Miyuki (I–V) | A mesma cápsula, mas ela fica mais tempo; a partir da Miyuki III cura 30.000 + 3% do casco máximo delas por segundo | 7,5 s | 120 s |
| **Channel Heal** | Miyuki (II–V) | Vincula você a uma nave que você selecionou a até 1.200 unidades: ela recebe 50.000 de casco por segundo e você 10.000 (75.000 para ela a partir da Miyuki IV) | 5 s | 120 s (100 s a partir da Miyuki IV) |
| **Channel Shield** | Miyuki (III-V) | Vincula você a uma nave que você selecionou a até 1.200 unidades: ela recebe 150.000 de escudo por segundo e você 30.000, e cada uma das duas naves recebe ainda 3% (Miyuki III), 4% (IV) ou 5% (V) do próprio escudo máximo por segundo | 5 s | 120 s (80 s a partir da Miyuki V) |
| **Revive** | Miyuki (I–V) | Traz de volta a nave avariada de um amigo a até 600 unidades: fique ao alcance por 10 segundos e ela volta onde foi destruída, com 30% do casco e sem escudo | 10 s | 120 s |

- **Blink.** Por 1 segundo a sua velocidade é 2.500, na direção da sua ordem de movimento. Você para onde a ordem termina, e a borda do mapa também o para. Depois ela descansa por 120 segundos.
- **Chameleon.** Você some: nenhum outro piloto vê você, nem no mapa nem no minimapa, e ninguém pode travar a mira em você. A sua própria corporação continua vendo você, como um fantasma. Um EMP não consegue quebrá-la. Ela termina quando você sofre qualquer dano, dispara uma saraivada de laser, lança um foguete, usa Target ou Slow ou recolhe uma caixa, ou quando você aperta o botão de novo; os 60 segundos dela começam quando termina, seja como for. Você não pode ativá-la até 10 segundos depois de um disparo ou de um acerto, nem no anel de uma zona segura, nem enquanto um Cloaking CPU estiver ligado. Uma zona segura não a termina, nem um salto por um portal: a invisibilidade atravessa o portal com você. Quando o seu próprio ataque a termina, você recebe um **Ambush** por 3 segundos: 25% mais dano e 25% mais velocidade. A perícia do piloto Furtividade encurta também a sua espera, como a da Cloaking CPU.
- **Target.** Trave ou selecione uma nave inimiga dentro do alcance do seu laser e pressione: por 5 segundos ela recebe 20% mais dano de todos, o efeito do Marking Rocket, e as naves ao redor veem a marca. Funciona em pilotos de outras corporações e em alienígenas, não no seu grupo nem na sua corporação, não numa nave protegida por uma zona segura e não onde a trava de laser é recusada (o Peace Protocol, um setor sem PvP); é recusado dentro de uma zona segura. Conta como um ataque: termina a sua invisibilidade, então um Chameleon que usa Target recebe o seu Ambush. Depois descansa por 60 segundos.
- **Slow.** O mesmo, por 4 segundos: a velocidade da nave cai 60%, o efeito do Freeze Rocket, e descansa por 60 segundos.
- **Focus Fire.** Por 5 segundos, todo piloto inimigo e todo alienígena a até 1.000 unidades é obrigado a atacar você: a trava de um piloto é posta em você e não pode ser mudada, e um alienígena se volta contra você. Os pilotos do seu grupo e da sua corporação, as naves sob a proteção de uma zona segura e as naves camufladas ficam de fora, e ela é recusada dentro de uma zona segura ou sem nenhum inimigo ao alcance. Os pilotos forçados ainda podem voar para onde quiserem.
- **Venom.** Trave a mira em um alvo ao alcance dos seus lasers e aperte: 125.000 de dano vão direto ao casco dele ao longo de 30 segundos, de modo uniforme, e o escudo dele não toma parte nenhuma. Funciona em pilotos de outras corporações e em alienígenas do mesmo jeito, não no seu grupo nem na sua corporação, não em uma nave que uma zona segura protege e não onde uma trava com laser é recusada (o Protocolo de Paz, um setor sem PvP). Uma nave carrega um Venom por vez. Cada tique conta como um acerto, então o alvo não pode se esconder numa zona segura até o fim. O reparo, um Heal Pod e um Diminisher no alvo o reduzem, ele termina quando o alvo ou você morre, e a baixa e os pontos dela são seus.
- **Diminisher.** Por 25 segundos, cada acerto que você sofre é reduzido a um quarto antes de o seu escudo tomar a sua parte, então escudo e casco perdem um quarto cada, e cada acerto que você causa é reduzido a três quartos: lasers, foguetes diretos e explosões. Um segundo aperto não faz nada enquanto ela está ativa.
- **Heal Pod.** Uma cápsula cai onde você está e fica por 5 segundos. Ela cura por segundo toda nave aliada a até 600 unidades em 20.000 mais 2% do casco máximo dessa nave: você, o seu grupo e a sua corporação, mais ninguém, e nunca acima do máximo. A cura chega aos poucos a cada tick do servidor, não uma vez por segundo, então uma nave a recebe exatamente enquanto permanece ao alcance. Nada pode travar a cápsula nem atirar nela, e ela continua curando se você morrer. A cápsula da Miyuki fica 7,5 segundos; a partir da Miyuki III ela cura por segundo 30.000 mais 3%. Cada fração de segundo que a Tática acrescenta a uma cápsula também cura.
- **Shield Buff.** Por 10 segundos a sua capacidade de escudo é dobrada, com o escudo que você tem dobrado junto, e o escudo regenera 2% do máximo dobrado a cada segundo. Quando termina, a capacidade volta ao normal e o escudo vai com ela, mantendo a proporção, então ela nunca cura você: é espaço para aguentar golpes. É recusada em uma nave sem escudo.
- **Channel Heal.** Selecione uma nave a até 1.200 unidades e pressione (um amigo, mas também um piloto inimigo ou um alienígena: o vínculo cura quem ele liga, então escolha bem; o chefe de uma dungeon ou de um portal solo não pode ser vinculado): um vínculo liga você a ela por 5 segundos. Ele cura essa nave em 50.000 de casco por segundo e você em 10.000, ao mesmo tempo e nunca acima do máximo. Paga a cada tick do servidor, não uma vez por segundo: um vínculo esticado pela Tática, ou rompido antes, curou exatamente o tempo em que se manteve. A partir da Miyuki IV a outra nave recebe 75.000 e a espera é de 100 segundos; seus 10.000 continuam. Sua Cura torna as duas curas mais fortes, e curar um inimigo não dá XP de cura. O vínculo termina quando seu tempo acaba, quando uma das naves é destruída ou sai do mapa, quando vocês ficam a mais de 1.200 unidades de distância ou quando um EMP atinge uma das duas; o que foi curado fica.
- **Channel Shield.** O mesmo vínculo com escudo: 150.000 de escudo por segundo para a outra nave e 30.000 para você, por 5 segundos, e além disso cada uma das duas naves recupera por segundo uma parte do próprio escudo máximo: 3% na Miyuki III, 4% na IV e 5% na V, de modo que um vínculo de 5 segundos da Miyuki V restaura no total 25% de cada máximo além dos pontos. Os pontos e a parte chegam a cada tick do servidor, como o casco do Channel Heal. Nunca acima do escudo máximo. Na Miyuki V ela descansa 80 segundos em vez de 120. A sua Cura também reforça os pontos e a parte do escudo máximo dele, e ele termina das mesmas maneiras.
- **Revive.** Quando um piloto do seu grupo ou da sua corporação é destruído, a nave dele fica no mapa como nave avariada por 30 segundos: você a vê com o nome e os segundos restantes, ninguém mais a vê, e nada pode atirar nela nem travá-la. Clique nela para escolhê-la (se você pressionar sem escolher, a mais próxima é usada) e pressione o Revive a até 600 unidades; depois fique dentro desse alcance por 10 segundos. Um golpe em você, um EMP, sair do alcance, a sua própria destruição ou o fim dos 30 segundos o interrompem; um Revive interrompido descansa só 3 segundos. Se for concluído, o piloto volta onde morreu, com 30% do casco, sem escudo e com a proteção de um reaparecimento, e o Revive descansa 120 segundos a partir desse momento. Não dá experiência nem honra, a sua perícia Cura não o afeta, e um piloto que escolhe reaparecer desiste dele. Funciona em todos os mapas, exceto num portal solo: numa dungeon de clã, o piloto volta para dentro da run sem que se conte uma reentrada, e no [Deep Void](/wiki/03-Mechanics/Deep-Void.md) ele fica onde morreu e ninguém paga a travessia de novo (quem ninguém revive volta para a base, como antes). Só funciona para pilotos com o jogo atualizado.

A **Miyuki** é uma nave de apoio, não um design, e leva até quatro destas: seu Heal Pod em `F` (por padrão), um Channel Heal a partir do nível II em `D`, um Channel Shield a partir do nível III em `S` e, em todos os níveis, o Revive, sempre o seu último botão: ele fica em `D` no nível I, em `S` no nível II e, a partir do nível III, na tecla de menos `-`. Os botões da segunda e dos seguintes ficam numa coluna própria à esquerda do primeiro, cada um com seu próprio tempo de recarga. Um vínculo precisa da nave selecionada quando você pressiona; o jogo não escolhe nenhuma por você. A **Storm RECON** leva três: seu Chameleon em `F`, e Target e Slow numa coluna própria, que precisam de uma nave inimiga selecionada ou travada.

Um **EMP** que explode perto de você trava o botão por 5 segundos: o aperto é recusado e nenhuma recarga começa. Uma habilidade que já está em andamento continua, e um Chameleon continua escondido. Os outros pilotos também veem essas habilidades: um rastro atrás de um Blink, um anel vermelho e linhas até as naves que um Focus Fire obriga, um Chameleon só como fantasma para a própria corporação. Um EMP que atinja você ou a nave à qual você está vinculado também rompe um vínculo.

## Níveis {#ranks}

A força de uma habilidade é uma **parte do número da sua própria nave** (escudo máximo, velocidade, casco máximo), então ela cresce com a nave. O nível vem do item: um modelo melhor dá uma habilidade melhor. Um item encantado soma o bônus de encantamento à força, no máximo 15%. A tabela vale para um módulo; a pilha vem logo abaixo.

<!-- abilities:begin -->
<!-- Generated from server/Resources/AbilityConfig.json and the items' stats by scripts/abilities-wiki.sh: don't edit by hand. -->

| Habilidade | Nível | Item | Força (um módulo) | Duração | Recarga | Flux | Ativa |
| :--- | :---: | :--- | :--- | --: | --: | --: | --: |
| **Shield Surge** | I | Light Shield Core | restaura 18% do seu escudo máximo | 10 s | 120 s | 38 | 8,3% |
| **Shield Surge** | II | Basic Shield Core | restaura 36% do seu escudo máximo | 10 s | 105 s | 38 | 9,5% |
| **Shield Surge** | III | Heavy Shield Core, Void Aegis Core | restaura 60% do seu escudo máximo | 10 s | 90 s | 38 | 11,1% |
| **Afterburner** | I | Engine I | +20% de velocidade | 15 s | 120 s | 28 | 12,5% |
| **Afterburner** | II | Engine II | +30% de velocidade | 15 s | 105 s | 28 | 14,3% |
| **Afterburner** | III | Engine III | +40% de velocidade | 15 s | 90 s | 28 | 16,7% |
| **Afterburner** | IV | Engine IV | +50% de velocidade | 15 s | 90 s | 28 | 16,7% |
| **Emergency Repair** | I | Repair Drone I | cura 12% do seu casco máximo | 10 s | 120 s | 38 | 8,3% |
| **Emergency Repair** | II | Repair Drone II | cura 15% do seu casco máximo | 10 s | 105 s | 38 | 9,5% |
| **Emergency Repair** | III | Repair Drone III | cura 19,2% do seu casco máximo | 10 s | 90 s | 38 | 11,1% |
| **Emergency Repair** | IV | Repair Drone IV | cura 24% do seu casco máximo | 10 s | 75 s | 38 | 13,3% |
| **Emergency Repair** | V | Repair Drone V | cura 28,8% do seu casco máximo | 10 s | 60 s | 38 | 16,7% |

Vários módulos do mesmo tipo em uma configuração: o de menor nível define a força e a recarga acima, e cada um dos outros acrescenta 50% dela.

| Módulos do mesmo tipo | Afterburner dura | Shield Surge restaura | Emergency Repair cura |
| :---: | --: | --: | --: |
| 1 | 15 s | 100% | 100% |
| 2 | 22,5 s | 150% | 150% |
| 3 | 30 s | 200% | 200% |
| 4 | 37,5 s | 250% | 250% |

<!-- abilities:end -->

O Engine II e os escudos e motores de nível III (o Heavy Shield Core, o Engine III) não são vendidos: você os faz na [Montagem](/wiki/06-Items/Overview.md#upgrading-modules) a partir de um Engine I, de um Basic Shield Core e de um Engine II, com Thulium, drops e placas (4 Velkonite Reinforced Plates para o Engine II, 4 Dark Matter Plates e uma Ancient Control Unit para os outros: [Dark Matter e Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). O Emergency Repair tem um quarto nível, o Repair Drone IV.

## Tempos de recarga e limites {#cooldowns-and-limits}

- **O tempo de recarga começa quando você pressiona** a habilidade e inclui a duração dela. Assim, um Surge de 10 segundos com 90 segundos de recarga fica ativo no máximo 11% do tempo e indisponível por 80 segundos depois de terminar. Vários módulos não o encurtam (vale o do módulo de menor nível); até três Afterburners ficam ativos no máximo 33% do tempo.
- **Os tempos de recarga pertencem a você, não ao item.** Trocar de configuração, trocar o item, saltar para outro setor e se desconectar não os zeram. Uma nave destruída começa o próximo voo com todas as habilidades prontas.
- **Cada habilidade tem o seu próprio tempo de recarga.** Usar uma não bloqueia as outras.
- **Um efeito em andamento mantém os números com que começou.** Desequipar o item ou trocar de configuração não o muda nem o encerra. Um salto ou uma reconexão também não o encerra; se desconectar encerra, e o tempo de recarga continua.
- Os outros pilotos veem os temporizadores das suas habilidades no mapa, como sempre viram: um Surge gasto avisa a eles que os próximos minutos estão livres.

## Perícias do piloto {#pilot-skills}

Quatro das suas [perícias do piloto](/wiki/03-Mechanics/Pilot-Skills.md) mudam como as habilidades funcionam, inclusive a habilidade `F` (por padrão) do projeto da sua nave:

- **Reflexos** faz os tempos de recarga acabarem mais cedo, um pouco mais a cada nível. Um tempo de recarga continua começando quando você aperta e inclui a duração da habilidade.
- **Tática** faz uma habilidade durar mais. Um Shield Surge ou uma Emergency Repair dá os mesmos pontos por segundo durante o tempo mais longo, então devolve mais no total, e um Afterburner funciona por mais tempo. O tempo de recarga não cresce com ela, então a espera depois que a habilidade termina fica menor.
- **Sabotagem** reforça os venenos, como o Venom de uma Wraith RAPTOR, em dano e em duração, além da Tática.
- **Cura** fortalece as curas do seu próprio equipamento: uma Emergency Repair, um Repair Drone num slot extra (REP) e cada cura do Heal Pod que você solta (um Heal Pod mantém o nível que a sua Cura tinha quando você o soltou). Ela se multiplica com a Tática, que faz uma Emergency Repair e um Heal Pod durarem mais (um Heal Pod fica até um quinto a mais e cura durante todo esse tempo): com as duas no nível 100, uma Emergency Repair ou um Heal Pod cura 56% a mais no total. O Support Rocket sempre cura a mesma quantidade fixa. Um Channel Heal ou um Channel Shield que você abre dá às duas naves esse fator a mais (no Channel Shield, também a parte do escudo máximo). Na Miyuki, a Cura também encurta a espera do Heal Pod, do Channel Heal e do Channel Shield: 10% a menos no nível 100, em linha reta a partir do nível 1. O Heal Pod de qualquer outra nave mantém a espera inteira.

Os números de cada nível estão na tabela de [Perícias do piloto](/wiki/03-Mechanics/Pilot-Skills.md#the-stats).

## Teclas e botões {#keys-and-buttons}

Por padrão: `Q` Shield Surge, `W` Afterburner, `E` Emergency Repair e `F` a habilidade do design da sua nave; a Miyuki acrescenta `D` Channel Heal, `S` Channel Shield e, por último, o Revive (em `D` ou `S` enquanto tiver menos botões e, a partir do nível III, na tecla de menos `-`; todas reatribuíveis nas configurações). Cada botão aparece ao lado da barra de atalhos somente quando a sua configuração tem aquela habilidade (os botões das habilidades da sua nave, quando a nave que você pilota as tem), então o `E` de um piloto novo está lá desde o primeiro minuto. O anel em volta do ícone mostra em que estado a habilidade está: inteiro, na cor da habilidade, quando ela está pronta; esvaziando conforme os segundos restantes enquanto ela atua (o Emergency Repair também, agora que ele cura ao longo de dez segundos); e se enchendo de novo enquanto ela recarrega, com os segundos restantes no meio. Uma pilha de vários módulos traz a sua marca (`x2`, `x3`) no canto do botão. O botão do Emergency Repair fica esmaecido enquanto o seu casco está cheio, e o do Shield Surge em uma nave sem escudo algum. Passe o mouse sobre um botão para ver os números na sua nave, com a pilha contada (por exemplo, *Afterburner II x2: +30% de velocidade por 22,5 s*) e, enquanto um Surge ou um reparo atua, quanto ele dá por segundo e quanto ainda falta vir.

## No hangar {#in-the-hangar}

Arraste um escudo, um motor ou um drone de reparo para um slot de habilidade, ou clique com o botão direito nele no inventário para colocá-lo no primeiro slot livre. Um segundo e um terceiro do mesmo tipo vão para os próximos slots livres e se empilham. O nome e o nível da habilidade ficam sob cada slot preenchido, com a marca da pilha e os números de todos os seus módulos juntos (*Afterburner II x2*, *x2 · 22,5 s*; para um Repair Drone II em uma Wraith, *+81.000 de casco*), e passar o mouse sobre um slot mostra quanto ele vale na sua nave, com a pilha contada, e qual módulo da pilha define o nível. Todos os módulos de um tipo mostram a mesma habilidade, porque são uma só. Passar o mouse sobre o item em qualquer outro lugar mostra a habilidade com as parcelas da sua própria nave e uma frase sobre o que um módulo a mais acrescenta.

## O que todos veem {#what-everyone-sees}

Um Shield Surge é uma bolha em volta da nave enquanto dura, que pisca nos últimos dois segundos e se fecha quando termina. As barras de escudo (a sua, na janela da nave, e a do alvo, na janela do alvo) simplesmente se enchem conforme o Surge devolve escudo, e a barra pulsa de leve enquanto há espaço para ele. Um Afterburner faz os motores queimarem mais quentes enquanto dura, 15, 22,5, 30 ou 37,5 segundos, e envia um anel para fora da nave quando começa, mais largo para uma pilha. Um Emergency Repair envia um pulso verde quando começa, depois, durante os seus dez segundos, envolve o casco em um brilho verde suave com alguns sinais de mais subindo dele, mostra flutuando sobre a sua própria nave o casco que ele cura a cada segundo e termina com um último clarão. Enquanto ele atua, pequenos drones de reparo circulam a nave e a consertam: um para um Repair Drone I, dois para um II, três para um III ou IV, e mais um para cada Repair Drone adicional em uma pilha (nunca mais de três). Eles saem do casco, apontam feixes verdes suaves para as placas dele, enviam pulsos pelos feixes a partir do nível II e voltam para atracar quando os dez segundos terminam; um Shield Surge tem até dois drones azuis dentro da sua bolha. Todo piloto no mapa vê as três habilidades, os drones também (menores na nave de outro piloto, e em menor número nas configurações gráficas mais baixas, em que a qualidade Baixa mostra feixes e brilhos sem modelos de drones; e com um feixe um pouco mais largo a cada nível do drone), então um Surge gasto é um sinal para o inimigo tanto quanto para você. Os drones fazem três sons discretos próprios, bem abaixo do sino do reparo: um bipe suave quando saem do casco, outro quando atracam e um tom fraco sob os feixes enquanto trabalham (os drones de um Surge, um pouco mais agudos); você os ouve nas naves que estão na sua tela, no máximo alguns de cada vez, e o volume dos Efeitos sonoros os abaixa. Com *Reduzir movimento* ligado, o brilho fica constante, os sinais de mais são omitidos, o último clarão vira um esmaecer e os drones ficam estacionados ao lado da nave, com um feixe constante (os sons continuam). Um Repair Drone num slot extra (REP) também desenha os seus drones enquanto repara o casco: um para um Repair Drone I, dois para um II, três para um III ou IV, que giram em volta da nave e a atingem com feixes, e todos os pilotos do mapa os veem. Eles voltam a acoplar quando o reparo para. Ao ligá-lo com REP, também toca um pulso de reparo suave, parecido com o do Emergency Repair, só que um pouco mais grave e mais baixo, e, como um Emergency Repair, ele mostra flutuando sobre a sua própria nave o casco que cura a cada segundo.

## O que mudou {#what-changed}

Antes da atualização 0.4.3, os slots de habilidade aceitavam células de escudo (Regen. de escudo) e propulsores (Turbo). As células de escudo e os propulsores que estavam em slots de habilidade voltaram ao seu inventário quando o jogo foi atualizado, e você os mantém: eles continuam sendo módulos de escudos, motores e núcleos adaptativos. Desde então, o Shield Surge deixou de dar uma barreira de escudo extra e passou a reparar o seu escudo ao longo de dez segundos, o Emergency Repair cura ao longo de dez segundos em vez de na hora, e você pode encaixar vários módulos de um tipo para um Afterburner mais longo, um Surge maior ou um reparo maior. Desde a atualização 0.5.0, o Afterburner dá +20%, +30% e +40% de velocidade por 15 segundos (níveis I, II e III); antes dava +30%, +45% e +60% por 10 segundos: a mesma distância ganha, distribuída por mais tempo. As recargas não mudaram, e uma pilha de motores agora dura 22,5 segundos com dois e 30 com três.
