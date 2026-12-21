<!-- wiki-i18n source: 74bb4fdfd85c5479 -->
<!-- wiki-i18n title: Portões solo -->
# Portões solo {#solo-gates}

<!-- wiki-search: solo gates; solo gate; gate; gates; galaxy gates; rift; rifts; alpha rift; beta breach; gamma foundry; delta siege; omega vault; chrono gate; chrono-gate; materializer; energy materializer; scan; spin; gate part; gate parts; guarantee; pity; consolation; wave; waves; nuke wave; skip; boss; lives; resume; abandon; speedrun; no death; challenge; achievement; thulium cap; davidski's nightmare; nightmare; evil davidski; angry davidski; evil ships; golden ships; portões solo; portão solo; portões galácticos; peça; peças; materializador de energia; giro; garantia; onda; ondas; vidas; retomar; abandonar; sem morrer; desafio; conquista; limite de thulium; naves evil; naves douradas; davidski furioso -->

Os **portões solo** são cinco portões dos Portões Galácticos que você pilota sozinho: **Alpha Rift**, **Beta Breach**, **Gamma Foundry**, **Delta Siege** e **Omega Vault**. Cada um é uma arena vazia própria onde ondas de alienígenas vêm até você uma após a outra e um chefe espera no fim. **Davidski's Nightmare** é um sexto portão, à parte desses cinco: as ondas dele não são de alienígenas, mas de **naves Evil**, naves do jogo que voam contra você, e é o portão mais caro de construir. Você constrói um portão com as suas **peças**, que encontra girando o Materializador de Energia com Thulium, e uma vitória paga Créditos, Thulium, experiência, honra, minério, placas e munição.

Um portão solo não é uma [masmorra de clã](/wiki/03-Mechanics/Dungeons.md). Uma masmorra é um labirinto que um clã abre para um grupo, com um Senhor da guerra no fim; um portão solo é uma arena em que só você está, e ninguém mais pode entrar com você. Os dois têm regras, pagamentos e limites separados. A página dos Portões Galácticos também tem o **Chrono-Gate**, que não é um lugar para voar, mas o portão que abre o seu [Cache de Transporte](/wiki/03-Mechanics/Wipe-Timeline.md#transport-cache-travel-capsule-) para o reset: as peças dele se encontram com os mesmos giros.

## Em resumo {#at-a-glance}

<!-- solo-glance:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **Portões**: 7: o Chrono-Gate e 6 portões solo, Alpha Rift, Beta Breach, Gamma Foundry, Delta Siege, Omega Vault e Davidski's Nightmare
- **Giro**: 100 Thulium por giro, e 1, 5, 10, 100 ou 1.000 giros por vez
- **Chance de uma peça**: 13% por giro, em qualquer categoria que você gire. A peça pertence a um dos portões dessa categoria, todos igualmente prováveis: o Chrono-Gate sozinho fica com tudo, Alpha Rift, Beta Breach e Gamma Foundry ficam com 4,33% cada um, e Delta Siege e Omega Vault ficam com 6,5% cada um. Quando o Chrono-Gate está completo, não há mais nada a girar na categoria dele
- **Garantia**: Depois de 24 giros seguidos sem peça, a chance sobe a cada giro, e depois de 47 o giro seguinte sempre encontra uma. Uma peça de qualquer portão reinicia a contagem
- **Vidas**: 3 por tentativa; cada morte custa uma
- **Contagem regressiva**: 5 s antes de cada onda, também a primeira e a do chefe. Uma onda não tem cronômetro, nem uma partida
- **Arena**: Espaço aberto de 8.000 × 6.000 unidades sem rochas, e você está sozinho nele. Um mundo tem 16 delas, e quando todas estão ocupadas você não pode entrar
- **Alienígenas ao mesmo tempo**: No máximo 60 de uma onda estão vivos ao mesmo tempo, e 250 em uma onda opcional. O resto espera espaço
- **Chefes**: Um chefe não pode ser ferido por 3 s quando muda de fase
- **Limite de Thulium**: Um portão devolve no máximo 50% do Thulium que você gastou em giros. O resto é cortado, e o resultado diz quanto

<!-- solo-glance:end -->

## Encontrar peças de portão {#finding-gate-parts}

Abra a página dos **Portões Galácticos** e gire o Materializador de Energia. Cada giro é pago em Thulium e encontra no máximo uma peça. Escolha primeiro uma **categoria**: o **Chrono-Gate**, **Alpha–Gamma** (Alpha Rift, Beta Breach e Gamma Foundry), **Delta–Omega** (Delta Siege e Omega Vault) ou **Davidski's Nightmare**, que tem uma categoria só para ele. A chance de uma peça é a mesma em toda categoria, e a peça pertence a um dos portões da categoria escolhida, todos igualmente prováveis. Você precisa de um número de peças de um portão para construí-lo, e as peças são suas até você usá-las. Um giro que não encontra peça não se perde: ele paga um prêmio ([abaixo](#a-spin-without-a-part)). Todo giro é cobrado. Quando o Chrono-Gate está completo, a entrada dele fica fechada, porque não há mais nada a encontrar nele, e as outras duas categorias mantêm a própria chance, então uma peça de um portão solo custa o mesmo com ou sem ele.

A tabela dá o custo de cada portão em peças e o que elas custam em média **com a garantia** quando você gira a categoria em que o portão está (um giro é uma loteria, então um piloto sortudo paga menos e um azarado mais, até a mais longa sequência de giros que a garantia permite).

<!-- solo-parts:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Portão | Peças para completá-lo | Chance de uma peça por giro | Giros em média | Thulium em média |
| :--- | ---: | ---: | ---: | ---: |
| **Chrono-Gate** | 13 | 13% | 99 | 9.851 |
| **Alpha Rift** | 14 | 4,33% | 318 | 31.825 |
| **Beta Breach** | 33 | 4,33% | 750 | 75.016 |
| **Gamma Foundry** | 68 | 4,33% | 1.546 | 154.579 |
| **Delta Siege** | 96 | 6,5% | 1.455 | 145.486 |
| **Omega Vault** | 119 | 6,5% | 1.803 | 180.343 |
| **Davidski's Nightmare** | 238 | 13% | 1.803 | 180.343 |

<!-- solo-parts:end -->

As peças do Chrono-Gate voltam a zero no reset, e você as encontra de novo a cada temporada. **As peças dos portões solo ficam**, e também a contagem da garantia e o registro do que você gastou em giros e do que os portões devolveram; o reset não leva nenhum deles ([Portões e o reset](#gates-and-the-wipe)).

### Um giro sem peça {#a-spin-without-a-part}

A maioria dos giros não encontra peça. Cada um deles paga um prêmio, escolhido pelas chances abaixo: munição laser do segundo multiplicador ou melhor, um lote de foguetes do segundo ou terceiro nível e, de vez em quando, um [item especial](/wiki/06-Items/Special-Items.md) ou um [contêiner](/wiki/06-Items/Containers.md). Um prêmio que não pode ser dado (os itens especiais ou os contêineres estão desativados, por exemplo) vira um lote de munição ou de foguetes pelo mesmo sorteio, então um giro nunca paga menos que a sua tabela. O prêmio vale claramente menos do que o giro custa: os portões são um ralo de Thulium.

<!-- solo-prizes:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Prêmio | Chance por giro |
| :--- | ---: |
| Um contêiner: Chroma Archive | 0,01% |
| Um item especial: Magic Hammer | 0,2% |
| Um item especial: Schematics | 0,2% |
| Um item especial: Philosopher's Stone | 0,2% |
| Um item especial: Forger's Seal | 0,2% |
| Um item especial: Workforce Contract | 0,2% |
| Um item especial: Tinkerer's Badge | 0,1% |
| Munição laser: Advanced Plasma ×75 | 12,88% |
| Munição laser: Antimatter Battery I ×62 | 8,59% |
| Munição laser: Ultra Core ×40 | 8,59% |
| Munição laser: Antimatter Battery II ×29 | 4,29% |
| Munição laser: Dark Matter Ammo I ×31 | 4,29% |
| Munição laser: Experimental Fusion Core ×17 | 2,15% |
| Munição laser: Dark Matter Ammo II ×17 | 2,15% |
| Foguetes: Lancet II ×4 | 8,59% |
| Foguetes: Rivet II ×4 | 8,59% |
| Foguetes: Ember II ×4 | 8,59% |
| Foguetes: Scatter II ×4 | 8,59% |
| Foguetes: Lancet III ×1 | 2,15% |
| Foguetes: Rivet III ×1 | 2,15% |
| Foguetes: Ember III ×1 | 2,15% |
| Foguetes: Scatter III ×1 | 2,15% |

<!-- solo-prizes:end -->

## Entrar {#going-in}

Você **constrói** um portão na página dos Portões Galácticos e **salta** para dentro pelo portal dele. Construir é feito pela estação, com a nave atracada, e também em voo: a **janela dos Portões Galácticos**, que o botão dos portões da barra de ferramentas abre, gira, constrói e escolhe o destino como a página. É preciso:

- as peças do portão: elas são tiradas **uma só vez, quando você o constrói**, e uma construção recusada não tira nada;
- o portão ainda não construído: você pode ter **todos** os portões construídos ao mesmo tempo, com um portal para cada um, e joga um de cada vez; um portão já construído é retomado pelo portal dele ou abandonado antes de você construí-lo de novo;
- o servidor principal (um portão só é construído no servidor principal: em um servidor regional você volta primeiro à base).

O portão construído fica no seu **setor-base** (`M-1`, `T-1` ou `G-1`, conforme a sua corporação) como um portal com o nome dele, e a página dos Portões Galácticos diz onde ele está. **Pressione Jogar, voe até o portal e salte** por ele como por qualquer portal. É preciso haver uma fenda livre no seu mundo quando você entrar: cada mundo tem um número delas, e quando todas estão ocupadas você espera. Você vê apenas os **seus próprios** portões: os portais dos portões de outros pilotos no mesmo setor não são mostrados a você. Você pode ter **os cinco portões construídos ao mesmo tempo**, cada um com o seu portal, e joga um de cada vez: **enquanto você está em uma arena, não há nenhum dos seus portais**, e eles voltam quando você sai.

**Nos servidores regionais (Singapore, US East).** Um portão construído também é jogado ali. O portal dele fica no seu setor-base em um servidor regional como no servidor principal, e você é avisado quando chega. **Salte por ele e você entra em uma arena daquele servidor**, com a latência dele em vez da do servidor principal. Um servidor regional tem só **duas arenas em cada mundo**, contra muito mais no servidor principal: quando as duas estão ocupadas, você espera, como espera uma fenda livre no servidor principal. O servidor principal continua sendo o único lugar que guarda a sua partida, as suas peças e o seu pagamento: o pagamento chega à sua carteira quando o servidor principal contou a partida, poucos segundos depois do fim, e a **carteira da sua janela de voo se atualiza quando você atraca**. Você só entra na partida seguinte depois que a última foi contada. Uma partida que você deixa na arena é retomada pelo portal; para desistir dela, você o faz na arena ou na estação. Se a arena de um servidor regional estiver desativada, o portal dele leva você de volta ao servidor principal, onde você entra no seu portão como descrito acima. O que mais funciona em um servidor regional está em [Servidores](/wiki/03-Mechanics/Servers.md).

Você pousa sozinho no meio de uma arena vazia. Ninguém pode atacar você nela, e a Jump CPU e a Base CPU não funcionam.

## Como uma partida transcorre {#how-a-run-goes}

1. **Antes de cada onda há uma contagem regressiva**, também antes da primeira e antes da do chefe. Uma onda não tem cronômetro, nem a partida: ela leva o tempo que você precisar.
2. **Uma onda** aparece em um anel ao seu redor e voa até você, no ritmo do portão. Só vivem ao mesmo tempo tantos dela, e o resto espera espaço. Ela termina quando o último alienígena morre.
3. **O seu progresso é salvo depois de cada onda.** Se você sair, uma onda em andamento recomeça inteira quando você voltar.
4. **Uma onda opcional** é uma onda enorme de Seekers, e o Delta Siege e o Omega Vault têm uma cada. Durante a contagem regressiva dela você pode pulá-la: ela passa a contar como feita, e **não paga nada**. Se você a combater, as baixas dela pagam como as de qualquer onda.
5. **A última onda é o chefe.** Ele muda de fase conforme o casco cai, e não pode ser ferido por um instante a cada mudança. Quando o chefe morre, a partida está vencida, e a vitória é paga na hora.

**Vidas.** Uma morte custa uma vida e manda você para a sua base como qualquer outra morte; a partida espera por você, sem relógio correndo. Enquanto a partida está aberta e você está fora da arena, **o portal de cada portão que você construiu fica no seu setor-base**, e um salto por um deles leva você de volta à onda salva com as vidas que restam, como **Retomar**; ele não pede peças novas. Quando a sua última vida acaba, a tentativa termina, mas a partida fica aberta na última onda vencida, e entrar de novo devolve as suas vidas. **Sair**, um logoff ou uma troca de mundo pausa a partida sem custar uma vida. Um reinício do servidor também mantém a sua partida aberta. **Abandonar** desiste da partida: as peças dela se perdem, e os alienígenas que você matou são pagos como estão. **Retomar** só funciona a partir de uma nave em voo: depois de uma morte, o botão dele na tela de resultado espera, com uma linha que diz por quê, até você reaparecer. Uma nave que reaparece volta com o casco limitado; por isso, quando o seu casco está abaixo da metade, a tela de resultado avisa, e **Retomar** ainda assim leva você de volta do jeito que está. As naves de reparo da sua base reparam você dentro da aura delas.

Todo mundo enfrenta o mesmo portão: a força e o pagamento dos alienígenas não dependem do mundo em que você voa.

### As ondas {#the-waves}

Os alienígenas são os do jogo (Seeker, Phantasm, Bulwark, Goombah e Crystalys), feitos mais duros ou mais moles pelo portão. As ondas de **Davidski's Nightmare** são de **naves Evil**: uma para cada casco que um piloto pode pilotar, com a pintura do Enxame Dormant. Os cascos pequenos vêm primeiro, e cada onda traz mais deles e maiores, até a última onda antes do chefe. Uma nave Evil leva o que a nave de um piloto leva: lasers, um **foguete** que dispara contra você a cada poucos segundos e um **drone de reparo** que conserta o casco dela enquanto nada a atinge, então uma nave que você deixa em paz se cura. O tempo previsto é o que o portão é construído para levar com um piloto no nível inicial de Tecnologia laser ([Perícias do piloto](/wiki/03-Mechanics/Pilot-Skills.md)); um piloto que subiu a Tecnologia laser termina antes.

Algumas ondas trazem um **enxame**: um NPC chefe do jogo (um Boss Seeker, Boss Phantasm, Boss Goombah ou Boss Crystalys) com os seus guardas, que atacam como um só grupo. Cada nave de um enxame faz parte da sua onda, e a onda termina quando a última delas morre. Elas pagam como as outras naves da onda, com os valores da [tabela dos alienígenas](#the-aliens). **Um NPC chefe larga o seu saque como nos setores do jogo**: minério, placas, munição e foguetes (o que cada um larga está nas [páginas dos enxames](/wiki/05-Swarms/Swarms.md)). Em um portão não há caixa para pegar: o saque chega com o pagamento, direto no seu inventário, e uma só vez por partida, como o pagamento. Os seus guardas não largam nada, no portão como nos setores, e nem curam o chefe nem voltam. A tabela abaixo diz quais ondas de cada portão trazem um enxame.

<!-- solo-waves:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Portão | Ondas, a do chefe incluída | Alienígenas nas ondas | Chefes NPC e enxames | Chefe | Tempo previsto |
| :--- | ---: | :--- | :--- | :--- | :--- |
| **Alpha Rift** | 10 | 44 Seeker, 140 Phantasm | onda 5: 1 Seeker Swarm, 1 Phantasm Swarm | Enhanced Phantasm | 10 a 15 min |
| **Beta Breach** | 14 | 64 Seeker, 158 Phantasm, 80 Bulwark, 20 Goombah | onda 4: 2 Seeker Swarm; onda 9: 1 Phantasm Swarm | Enhanced Bulwark | 15 a 25 min |
| **Gamma Foundry** | 18 | 78 Phantasm, 117 Bulwark, 91 Goombah, 8 Crystalys | onda 4: 1 Phantasm Swarm; onda 9: 1 Goombah Swarm; onda 14: 1 Goombah Swarm | Elite Crystalys | 25 a 35 min |
| **Delta Siege** | 22 | 250 Seeker, 200 Phantasm, 141 Bulwark, 130 Goombah, 12 Crystalys | onda 5: 2 Phantasm Swarm; onda 10: 2 Goombah Swarm; onda 15: 1 Goombah Swarm; onda 20: 1 Crystalys Swarm | Siege Construct | 35 a 45 min |
| **Omega Vault** | 26 | 250 Seeker, 236 Phantasm, 170 Bulwark, 174 Goombah, 25 Crystalys | onda 6: 1 Goombah Swarm; onda 11: 2 Goombah Swarm; onda 16: 1 Crystalys Swarm; onda 22: 1 Phantasm Swarm | Omega Guardian | 50 a 60 min |
| **Davidski's Nightmare** | 13 | 50 Evil Protos, 66 Evil Kitefin, 31 Evil Ostirion, 19 Evil Nomad, 22 Evil Paragon, 7 Evil Storm, 8 Evil Wraith, 2 Evil Ironclad |  | Evil Davidski | 45 a 60 min |

- **Delta Siege**: a onda 18 (250 Seeker) é opcional: você pode pulá-la enquanto a contagem regressiva dela corre, e ela não paga nada
- **Omega Vault**: a onda 17 (250 Seeker) é opcional: você pode pulá-la enquanto a contagem regressiva dela corre, e ela não paga nada; as ondas 22 a 24 são de elite, com ×1,5 de casco, escudo e dano

<!-- solo-waves:end -->

### Os chefes {#the-bosses}

Um chefe é a nave de um alienígena aumentada, com um casco, um escudo e uma rajada próprios, que nenhuma configuração do portão ou do mundo muda. Uma fase começa quando o casco do chefe cai até o número da tabela: o escudo dele pode ser reajustado, a rajada ou todo o dano dele muda, e ele pode iniciar um movimento. Todo movimento é anunciado: um círculo, um anel ou uma marca na sua nave mostra um instante antes de cair. Os alienígenas que um chefe chama não pagam nem soltam nada. Um movimento que já começou quando o chefe muda de fase não é cancelado: cai como foi anunciado. Um círculo, um anel ou um meteoro atinge você também sob camuflagem e na janela do seu EMP, e a camuflagem termina com o acerto; só a proteção de um reaparecimento poupa você.

**Evil Davidski**, o chefe de Davidski's Nightmare, pilota o Ironclad do próprio Davidski em um dourado mais escuro. Ele dispara Dormant Lance, foguetes guiados que seguem você por uma longa distância, e luta com meteoros, um anel e naves Evil que ele chama. Com um terço do casco ele vira o **DAVIDSKI FURIOSO**: a música dele toca, ele bate mais forte e uma **nave dourada de cada nave do jogo** aparece ao redor dele. Enquanto qualquer uma das naves douradas estiver viva, ele não pode ser ferido de jeito nenhum: seus lasers e foguetes não conseguem travar nele e nada do que você faz toca o casco ou o escudo dele, então você abre caminho primeiro por elas. Quando a última cai, a proteção some para sempre. Ele zomba de você da própria janela no início de cada onda. Matá-lo conta como uma morte de Davidski para as missões que pedem uma, num portão como nos Setores de perigo. Um jogo que não está atualizado não mostra o portão.

<!-- solo-bosses:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Chefe | Portão | Casco | Escudo | Rajada de laser |
| :--- | :--- | ---: | ---: | ---: |
| **Enhanced Phantasm** | Alpha Rift | {{guide:vitals.hull@Enhanced Phantasm}} | {{guide:vitals.shield@Enhanced Phantasm}} | {{guide:vitals.dps*0.9007633587786259~1.099236641221374@Enhanced Phantasm}} |
| **Enhanced Bulwark** | Beta Breach | {{guide:vitals.hull@Enhanced Bulwark}} | {{guide:vitals.shield@Enhanced Bulwark}} | {{guide:vitals.dps*0.9019607843137255~1.0980392156862746@Enhanced Bulwark}} |
| **Elite Crystalys** | Gamma Foundry | {{guide:vitals.hull@Elite Crystalys}} | {{guide:vitals.shield@Elite Crystalys}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Elite Crystalys}} |
| **Siege Construct** | Delta Siege | {{guide:vitals.hull@Siege Construct}} | {{guide:vitals.shield@Siege Construct}} | {{guide:vitals.dps*0.8974358974358975~1.1025641025641026@Siege Construct}} |
| **Omega Guardian** | Omega Vault | {{guide:vitals.hull@Omega Guardian}} | {{guide:vitals.shield@Omega Guardian}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Omega Guardian}} |
| **Evil Davidski** | Davidski's Nightmare | {{guide:vitals.hull@Evil Davidski}} | {{guide:vitals.shield@Evil Davidski}} | {{guide:vitals.dps*0.896551724137931~1.103448275862069@Evil Davidski}} |

| Chefe | Fase | Casco restante | O que faz |
| :--- | :--- | :--- | :--- |
| **Enhanced Phantasm** | Enhanced Phantasm | 100% a 66% | Só atira. |
|  | Reinforced | 66% a 33% | O escudo dele é ajustado para ×1 do próprio do chefe. A cada 10 min ele chama 4 Phantasm, no máximo 4 vivos; não pagam nem soltam nada. |
|  | Second attack | 33% a 0% | A rajada dele é ×1,3. A cada 30 s uma explosão de {{guide:behaviour.ability:phases.ringBlast@Enhanced Phantasm}} atinge tudo a até 500 unidades do chefe; o anel aparece 2 s antes de cair. |
| **Enhanced Bulwark** | Shielded | 100% a 66% | O escudo dele é ajustado para ×4 do próprio do chefe. |
|  | Rocket barrage | 66% a 33% | Ele dispara 4 foguetes Dormant Lance contra você, de {{guide:behaviour.ability:phases.rocketBarrage@Enhanced Bulwark}} cada, um a cada 0,5 s, em uma saraivada a cada 30 s. |
|  | Second attack | 33% a 0% | A rajada dele é ×1,3. A cada 10 min ele chama 4 Phantasm, no máximo 4 vivos; não pagam nem soltam nada. |
| **Elite Crystalys** | Elite | 100% a 66% | Só atira. |
|  | Renewed shield | 66% a 33% | O escudo dele é ajustado para ×1 do próprio do chefe. |
|  | Reinforced | 33% a 0% | O escudo dele é ajustado para ×2 do próprio do chefe. A cada 10 min ele chama 10 Goombah, no máximo 10 vivos; não pagam nem soltam nada. |
| **Siege Construct** | Siege Construct | 100% a 66% | A cada 1 min ele faz cair 3 saraivadas de 8 meteoros, de {{guide:behaviour.ability:phases.meteors@Siege Construct}} cada sobre tudo a até 420 unidades de onde caem, 50% deles mirados em você; cada círculo aparece 3 s antes de cair. |
|  | Rocket barrage | 66% a 33% | A cada 1 min ele faz cair 3 saraivadas de 8 meteoros, de {{guide:behaviour.ability:phases.meteors2@Siege Construct}} cada sobre tudo a até 420 unidades de onde caem, 50% deles mirados em você; cada círculo aparece 3 s antes de cair. Ele dispara 6 foguetes Dormant Lance contra você, de {{guide:behaviour.ability:phases.rocketBarrage@Siege Construct}} cada, um a cada 0,5 s, em uma saraivada a cada 1 min. |
|  | Frenzy | 33% a 0% | A cada 30 s ele faz cair 3 saraivadas de 8 meteoros, de {{guide:behaviour.ability:phases.meteors3@Siege Construct}} cada sobre tudo a até 420 unidades de onde caem, 50% deles mirados em você; cada círculo aparece 3 s antes de cair. Ele dispara 6 foguetes Dormant Lance contra você, de {{guide:behaviour.ability:phases.rocketBarrage2@Siege Construct}} cada, um a cada 0,5 s, em uma saraivada a cada 30 s. |
| **Omega Guardian** | Shield Fortress | 100% a 66% | O escudo dele é ajustado para ×1,5 do próprio do chefe. A cada 40 s ele chama 6 Bulwark, no máximo 12 vivos; não pagam nem soltam nada. |
|  | Swarm Protocol | 66% a 33% | A cada 25 s ele chama 12 Phantasm, no máximo 24 vivos; não pagam nem soltam nada. A cada 30 s uma explosão de {{guide:behaviour.ability:phases.ringBlast@Omega Guardian}} atinge tudo a até 700 unidades do chefe; o anel aparece 2 s antes de cair. |
|  | Overload | 33% a 0% | O escudo dele é ajustado para ×0,1 do próprio do chefe. Todo o dano dele é ×2,5. Depois de 2 min na fase, todo o dano dele é mais ×2. A cada 25 s uma explosão de {{guide:behaviour.ability:phases.ringBlast2@Omega Guardian}} atinge tudo a até 700 unidades do chefe; o anel aparece 2 s antes de cair. |
| **Evil Davidski** | Evil Davidski | 100% a 66% | Só atira. |
|  | Davidski attacks | 66% a 33% | Ele dispara 6 foguetes Dormant Lance contra você, de {{guide:behaviour.ability:phases.rocketBarrage@Evil Davidski}} cada, um a cada 0,5 s, em uma saraivada a cada 30 s. A cada 1 min ele faz cair 2 saraivadas de 8 meteoros, de {{guide:behaviour.ability:phases.meteors@Evil Davidski}} cada sobre tudo a até 400 unidades de onde caem, 50% deles mirados em você; cada círculo aparece 3 s antes de cair. A cada 40 s ele chama 5 Evil Protos, no máximo 10 vivos; não pagam nem soltam nada. |
|  | Angry | 33% a 0% | O escudo dele é ajustado para ×0,5 do próprio do chefe. Todo o dano dele é ×1,5. Depois de 8 min na fase, todo o dano dele é mais ×2. Ele dispara 6 foguetes Dormant Lance contra você, de {{guide:behaviour.ability:phases.rocketBarrage2@Evil Davidski}} cada, um a cada 0,4 s, em uma saraivada a cada 30 s. A cada 1 min ele faz cair 3 saraivadas de 8 meteoros, de {{guide:behaviour.ability:phases.meteors2@Evil Davidski}} cada sobre tudo a até 420 unidades de onde caem, 50% deles mirados em você; cada círculo aparece 3 s antes de cair. A cada 45 s uma explosão de {{guide:behaviour.ability:phases.ringBlast@Evil Davidski}} atinge tudo a até 700 unidades do chefe; o anel aparece 2 s antes de cair. A cada 40 s ele chama 3 Evil Kitefin, no máximo 6 vivos; não pagam nem soltam nada. |

<!-- solo-bosses:end -->

## O que uma vitória paga {#what-a-clear-pays}

Uma vitória paga a sua tabela **uma vez**, de uma só vez, no momento em que o chefe morre: os Créditos, o Thulium, a experiência e a honra, o minério, as placas e os Power Cores, e a munição. A experiência e a honra contam para os seus pontos PvE, como as de uma masmorra.

<!-- solo-pay:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Portão | Créditos | Thulium | XP | Honra |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 450.000 | 5.000 | 70.000 | 1.000 |
| **Beta Breach** | 1.500.000 | 12.000 | 180.000 | 2.500 |
| **Gamma Foundry** | 4.000.000 | 25.000 | 400.000 | 5.500 |
| **Delta Siege** | 8.000.000 | 40.000 | 800.000 | 10.000 |
| **Omega Vault** | 15.000.000 | 60.000 | 1.500.000 | 20.000 |
| **Davidski's Nightmare** | 15.000.000 | 60.000 | 1.500.000 | 20.000 |

- **Alpha Rift**: Ship Fragment ×300, Nyxite ×300, Daraxium ×400, Echo Shard ×4, Lattice Shard ×6; munição: Advanced Plasma ×15.000, Ultra Core ×3.750, Experimental Fusion Core ×15.000
- **Beta Breach**: Ship Fragment ×700, Nyxite ×750, Daraxium ×800, Cataclysite ×400, Quorvium ×100, Echo Shard ×9, Lattice Shard ×13; munição: Advanced Plasma ×37.500, Ultra Core ×15.000, Experimental Fusion Core ×22.500
- **Gamma Foundry**: Ship Fragment ×1.150, Nyxite ×1.000, Cataclysite ×900, Quorvium ×400, Power Core ×15, Echo Shard ×18, Lattice Shard ×27; munição: Advanced Plasma ×22.500, Ultra Core ×45.000, Experimental Fusion Core ×37.500
- **Delta Siege**: Ship Fragment ×2.000, Nyxite ×1.750, Cataclysite ×1.500, Quorvium ×1.000, Reinforced Hull Plate ×70, Power Core ×40, Ancient Control Unit ×3, Echo Shard ×29, Lattice Shard ×44; munição: Advanced Plasma ×30.000, Ultra Core ×67.500, Experimental Fusion Core ×56.250
- **Omega Vault**: Ship Fragment ×3.250, Nyxite ×2.750, Cataclysite ×2.250, Quorvium ×1.600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54; munição: Advanced Plasma ×37.500, Ultra Core ×75.000, Experimental Fusion Core ×75.000
- **Davidski's Nightmare**: Ship Fragment ×3.250, Nyxite ×2.750, Cataclysite ×2.250, Quorvium ×1.600, Reinforced Hull Plate ×150, Power Core ×80, Ancient Control Unit ×10, Echo Shard ×34, Lattice Shard ×54; munição: Advanced Plasma ×37.500, Ultra Core ×75.000, Experimental Fusion Core ×75.000
- **Heartshards**: 1 na primeira conclusão de cada portão na temporada, e 5% de chance de 1 a mais a cada conclusão.

<!-- solo-pay:end -->

**O Thulium é cortado em um limite.** Os portões não podem devolver mais que uma parte do Thulium que você gastou em giros, contada sobre todos os seus portões e todos os seus giros (a parte está na lista do topo). O que uma vitória e os alienígenas dela pagariam acima disso é cortado, e a tela de resultado diz quanto. Créditos, experiência, honra, minério, placas e munição nunca são cortados.

### Os alienígenas {#the-aliens}

Todo alienígena que você mata em um portão paga com os números que tem no Alpha, em qualquer mundo em que você voe: nenhum multiplicador de mundo, nenhum booster e nenhum bônus Premium os muda. Uma onda paga pelos seus alienígenas **uma vez** por partida, por mais vezes que você saia e volte. O pagamento chega no fim de cada trecho da partida: quando você sai, morre, fica sem vidas, abandona ou vence. As baixas de um trecho ficam sem pagamento apenas no reset e em um reinício do servidor enquanto você está dentro (a sua partida continua aberta, mas as baixas desse trecho se perdem). As baixas de um portão contam para as [missões](/wiki/03-Mechanics/Quests.md#where-it-counts) que não indicam nenhum setor (como as grandes caçadas da linha de Desafios), no momento em que acontecem (uma onda conta para elas **uma vez** por partida, assim como paga uma vez só). Os cinco alienígenas que têm [marcos de pontos de reset](/wiki/03-Mechanics/Wipe-Timeline.md#earning-wipe-points) (Seeker, Phantasm, Bulwark, Goombah e Crystalys) contam também para os pontos de reset, como as mesmas baixas em um mapa, uma onda **uma vez** por partida: um Boss Seeker, um Seeker Slave e o último chefe de um portão não são nenhum dos cinco, como em um mapa. As baixas de um portão não contam para os contadores das conquistas, o registro de baixas nem a experiência dos seus drones e P.E.T.s. Contam, porém, para as suas estatísticas de baixas e para os seus pontos PvE: cada alienígena é contado com o próprio nome (um Boss Seeker e um Seeker Slave também) quando o pagamento chega, com os mesmos pontos do mesmo alienígena em um mapa, uma onda **uma vez** por partida. A experiência e a honra que elas pagam também contam para os pontos, como as de uma vitória. As naves Evil do Davidski's Nightmare e o último chefe de um portão não dão pontos de baixa. O saque dos alienígenas chega com o pagamento, direto no seu inventário.

<!-- solo-kills:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

| Alienígena | Créditos | Thulium | XP | Honra |
| :--- | ---: | ---: | ---: | ---: |
| **Seeker** | {{guide:spoils.pay.credits@Seeker#1}} | {{guide:spoils.pay.thulium@Seeker#1}} | {{guide:spoils.pay.experience@Seeker#1}} | {{guide:spoils.pay.honor@Seeker#1}} |
| **Phantasm** | {{guide:spoils.pay.credits@Phantasm#1}} | {{guide:spoils.pay.thulium@Phantasm#1}} | {{guide:spoils.pay.experience@Phantasm#1}} | {{guide:spoils.pay.honor@Phantasm#1}} |
| **Bulwark** | {{guide:spoils.pay.credits@Bulwark#1}} | {{guide:spoils.pay.thulium@Bulwark#1}} | {{guide:spoils.pay.experience@Bulwark#1}} | {{guide:spoils.pay.honor@Bulwark#1}} |
| **Goombah** | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.honor@Goombah#1}} |
| **Crystalys** | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.honor@Crystalys#1}} |
| **Boss Seeker** | {{guide:spoils.pay.credits@Boss Seeker#1}} | {{guide:spoils.pay.thulium@Boss Seeker#1}} | {{guide:spoils.pay.experience@Boss Seeker#1}} | {{guide:spoils.pay.honor@Boss Seeker#1}} |
| **Seeker Slave** | {{guide:spoils.pay.credits@Seeker Slave#1}} | {{guide:spoils.pay.thulium@Seeker Slave#1}} | {{guide:spoils.pay.experience@Seeker Slave#1}} | {{guide:spoils.pay.honor@Seeker Slave#1}} |
| **Boss Phantasm** | {{guide:spoils.pay.credits@Boss Phantasm#1}} | {{guide:spoils.pay.thulium@Boss Phantasm#1}} | {{guide:spoils.pay.experience@Boss Phantasm#1}} | {{guide:spoils.pay.honor@Boss Phantasm#1}} |
| **Phantasm Guard** | {{guide:spoils.pay.credits@Phantasm Guard#1}} | {{guide:spoils.pay.thulium@Phantasm Guard#1}} | {{guide:spoils.pay.experience@Phantasm Guard#1}} | {{guide:spoils.pay.honor@Phantasm Guard#1}} |
| **Boss Goombah** | {{guide:spoils.pay.credits@Boss Goombah#1}} | {{guide:spoils.pay.thulium@Boss Goombah#1}} | {{guide:spoils.pay.experience@Boss Goombah#1}} | {{guide:spoils.pay.honor@Boss Goombah#1}} |
| **Goombah Guard** | {{guide:spoils.pay.credits@Goombah Guard#1}} | {{guide:spoils.pay.thulium@Goombah Guard#1}} | {{guide:spoils.pay.experience@Goombah Guard#1}} | {{guide:spoils.pay.honor@Goombah Guard#1}} |
| **Boss Crystalys** | {{guide:spoils.pay.credits@Boss Crystalys#1}} | {{guide:spoils.pay.thulium@Boss Crystalys#1}} | {{guide:spoils.pay.experience@Boss Crystalys#1}} | {{guide:spoils.pay.honor@Boss Crystalys#1}} |
| **Crystalys Guard** | {{guide:spoils.pay.credits@Crystalys Guard#1}} | {{guide:spoils.pay.thulium@Crystalys Guard#1}} | {{guide:spoils.pay.experience@Crystalys Guard#1}} | {{guide:spoils.pay.honor@Crystalys Guard#1}} |
| **Evil Protos** | {{guide:spoils.pay.credits@Evil Protos}} | {{guide:spoils.pay.thulium@Evil Protos}} | {{guide:spoils.pay.experience@Evil Protos}} | {{guide:spoils.pay.honor@Evil Protos}} |
| **Evil Kitefin** | {{guide:spoils.pay.credits@Evil Kitefin}} | {{guide:spoils.pay.thulium@Evil Kitefin}} | {{guide:spoils.pay.experience@Evil Kitefin}} | {{guide:spoils.pay.honor@Evil Kitefin}} |
| **Evil Ostirion** | {{guide:spoils.pay.credits@Evil Ostirion}} | {{guide:spoils.pay.thulium@Evil Ostirion}} | {{guide:spoils.pay.experience@Evil Ostirion}} | {{guide:spoils.pay.honor@Evil Ostirion}} |
| **Evil Nomad** | {{guide:spoils.pay.credits@Evil Nomad}} | {{guide:spoils.pay.thulium@Evil Nomad}} | {{guide:spoils.pay.experience@Evil Nomad}} | {{guide:spoils.pay.honor@Evil Nomad}} |
| **Evil Paragon** | {{guide:spoils.pay.credits@Evil Paragon}} | {{guide:spoils.pay.thulium@Evil Paragon}} | {{guide:spoils.pay.experience@Evil Paragon}} | {{guide:spoils.pay.honor@Evil Paragon}} |
| **Evil Storm** | {{guide:spoils.pay.credits@Evil Storm}} | {{guide:spoils.pay.thulium@Evil Storm}} | {{guide:spoils.pay.experience@Evil Storm}} | {{guide:spoils.pay.honor@Evil Storm}} |
| **Evil Wraith** | {{guide:spoils.pay.credits@Evil Wraith}} | {{guide:spoils.pay.thulium@Evil Wraith}} | {{guide:spoils.pay.experience@Evil Wraith}} | {{guide:spoils.pay.honor@Evil Wraith}} |
| **Evil Ironclad** | {{guide:spoils.pay.credits@Evil Ironclad}} | {{guide:spoils.pay.thulium@Evil Ironclad}} | {{guide:spoils.pay.experience@Evil Ironclad}} | {{guide:spoils.pay.honor@Evil Ironclad}} |

| Portão | Créditos | Thulium | XP | Honra |
| :--- | ---: | ---: | ---: | ---: |
| **Alpha Rift** | 514.000 | 2.099 | 55.296 | 1.018 |
| **Beta Breach** | 1.298.500 | 5.939 | 187.744 | 2.470 |
| **Gamma Foundry** | 3.064.500 | 13.693 | 541.944 | 4.696 |
| **Delta Siege** | 5.239.625 | 22.338 | 882.676 | 7.850 |
| **Omega Vault** | 7.088.125 | 29.196 | 1.196.828 | 10.022 |
| **Davidski's Nightmare** | 7.081.950 | 29.124 | 1.196.445 | 9.968 |

<!-- solo-kills:end -->

## Desafios e conquistas {#challenges-and-achievements}

Dois desafios opcionais podem ser vencidos em qualquer vitória, e cada um paga uma conquista e **nenhum Thulium**. Uma vitória **sem morrer** é uma sem nenhuma morte em toda a partida, somando todas as vezes em que você entrou. Um **speedrun** é uma vitória dentro do menor tempo previsto do portão, contado pelo tempo que você passa dentro da arena. As outras seis conquistas são por vencer cada portão, e os cinco:

<!-- solo-achievements:begin -->
<!-- Generated from server/Resources/SoloGates.json (and Rockets.json, SpecialItems.json, Containers.json, Achievements.json, Data/Seeds/aliens.json, client/locales/<language>/achievements.toml) by scripts/solo-gates-wiki.sh: don't edit by hand. -->

- **Fenda fechada** (Comum): Complete o Alpha Rift sozinho.
- **Brecha selada** (Incomum): Complete o Beta Breach sozinho.
- **Fundição desativada** (Raro): Complete a Gamma Foundry sozinho.
- **Cerco rompido** (Raro): Rompa o Delta Siege sozinho.
- **Cofre arrombado** (Épico): Arrombe o Omega Vault sozinho.
- **Guardião dos portões** (Lendário): Complete os cinco portões solo: Alpha, Beta, Gamma, Delta e Omega.
- **Intocável** (Raro): Complete um portão solo sem perder uma vida.
- **Contra o relógio** (Raro): Complete um portão solo em seu menor tempo ou menos: 10, 15, 25, 35 ou 50 minutos, de Alpha a Omega.

<!-- solo-achievements:end -->

## Itens de um portão {#items-from-a-gate}

O que um portão dá a você é **negociável**: o minério, as placas, os Power Cores, a munição e o saque dos alienígenas podem ser anunciados no [Leilão](/wiki/03-Mechanics/Auction.md) como um drop ou uma recompensa de missão, com as mesmas exceções de qualquer item. Os prêmios de um giro sem peça não são: eles vêm de um giro, não de um portão.

## Portões e o reset {#gates-and-the-wipe}

- **O reset encerra qualquer partida aberta** e devolve as peças dela. Uma partida não continua na temporada seguinte.
- **Mantidos no reset:** as peças dos cinco portões solo, a contagem da garantia e o registro do que você gastou em giros e do que os portões devolveram, então o limite do Thulium continua de temporada em temporada. As conquistas são suas para sempre.
- **Perdidas no reset:** as peças do Chrono-Gate, como antes. Os seus giros as compram de novo.
- **Excluir uma conta** exclui as peças, a contagem e o registro.
