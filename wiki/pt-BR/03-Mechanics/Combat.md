<!-- wiki-i18n source: ae7b9ab7b5433b9f -->
<!-- wiki-i18n title: Combate -->
# Mecânica de combate {#combat-mechanics}

Esta seção detalha como o dano é calculado, aplicado e reparado durante os combates em SpaceCorps.

![The death screen: respawn at the nearest portal or on the spot, each with its lock](../../img/wiki-img/shots/death.jpg)
![The flight screen in a fight: ship and pilot windows, the target, the hotbar, the chat, the log and the minimap](../../img/wiki-img/shots/hud-fight.jpg)
![The Target window: the alien, its distance, hull and shield](../../img/wiki-img/shots/hud-target.jpg)

## Cálculo do dano {#damage-calculation}

Quando uma nave dispara os lasers, o servidor calcula o dano causado na sequência a seguir:

### 1. Dano base e variação aleatória {#1-base-damage-random-variance}

O dano base de todos os lasers equipados (incluindo os lasers dos drones) e dos amplificadores de laser encaixados neles é somado.
- **Sorteio aleatório**: o dano real de uma rajada é sorteado entre **80%** e **100%** do dano base total.
  - Fórmula: `Roll = (0.8 + (Random * 0.2)) * BaseDamage`

### 2. Acertos críticos {#2-critical-hits}

Toda rajada tem uma chance de ser um acerto crítico.
- **Chance de crítico**: a chance de crítico média dos lasers equipados mais a soma das chances de crítico de todos os amplificadores de laser equipados.
- **Multiplicador de crítico**: se um disparo é crítico, o sorteio de dano é multiplicado por **1,5x**. O número de dano de uma rajada crítica aparece em ciano gelo, maior, com um “!” (veja [Números de dano e de cura](#damage-and-heal-numbers)).
- Os Quantum Laser I e II têm 1% de chance de crítico própria: os amplificadores deles a aumentam.
- **Dano crítico fixo**: qualquer dano crítico fixo dos amplificadores de laser é somado depois do multiplicador.
  - Fórmula: `CritDamage = (Roll * 1.5) + FixedCritDamage`

### 3. Multiplicadores globais {#3-global-multipliers}

Por fim, os multiplicadores globais (como boosters ativos, por exemplo os +10% de um Laser Damage Booster, ou multiplicadores de munição de laser como x2, x3, x4) são aplicados para obter o dano final:
- Fórmula: `FinalDamage = Damage * AmmoMultiplier * (1.0 + BoosterDamagePercent)`
- Uma [formação de drones](/wiki/03-Mechanics/Formations.md) em uso pode multiplicar o resultado mais uma vez: por exemplo, Auger +21% de dano de laser, Gyre −11% e, contra alienígenas, Culler +16% (um fator à parte, que não faz parte da porcentagem dos boosters).
- A [Tecnologia laser](#laser-tech) de um piloto multiplica a rajada mais uma vez: o dano base e, com ele, o dano fixo de um acerto crítico.
- A munição **Siphon Battery** tem o multiplicador x1, mas um alvo diferente: o dano dela sai só do escudo do alvo (nunca do casco, seja qual for a absorção) e vai para o seu próprio escudo, até o seu máximo. Veja [Lasers e munição](/wiki/06-Items/Lasers.md).
- A **Dark Matter Ammo** (0.5.0) muda a própria rajada: a Dark Matter Ammo I sorteia o multiplicador (de x1,5 a x5) a cada rajada, e a Dark Matter Ammo II acerta com x6 só uma vez a cada 1,5 segundo e devolve a você um quarto do dano que o escudo do alvo sofreu. A **Antimatter Battery** atravessa 20% da absorção do alvo. Veja [Munição Antimatter e Dark Matter](/wiki/06-Items/Lasers.md#antimatter-and-dark-matter-ammo).

### 3b. Foguetes {#3b-rockets}

Um [foguete](/wiki/06-Items/Rockets.md) tem o seu próprio dano (um Lancet I causa de 1.700 a 2.100, um Lancet III de 5.200 a 6.200, uma N.U.K.E. de 45.000 a 50.000), sorteado uma vez ao ser disparado e igual para todas as naves: os seus lasers, amplificadores, boosters e munição não o alteram, e ele não causa acerto crítico. Todos os foguetes compartilham um único temporizador de **3 segundos**. Um foguete de alvo único tem uma **penetração de escudo**: ela é descontada da absorção do seu alvo (veja Sofrer dano, abaixo); uma explosão atinge todas as naves dentro do seu raio, o número inteiro no centro e, na borda, 66% dele num Ember ou num Scatter e metade dele na N.U.K.E. Nada limita o que um foguete tira da nave de um piloto: primeiro o escudo, depois o casco. Os foguetes seguem as regras de PvP dos lasers: uma trava de alvo ou um impacto direto nunca alcança o seu próprio [grupo](/wiki/03-Mechanics/Groups.md), sejam quais forem as corporações dos membros (uma explosão, sim: fere você e os membros do seu grupo pela metade do que faz a outra nave), e os foguetes machucam um colega de corporação onde o PvP está ativo, como um laser (destruir um custa 100 de honra). Uma [formação de drones](/wiki/03-Mechanics/Formations.md) em uso muda as duas: uma formação de foguetes aumenta o dano de cada foguete (até +55%), e algumas alongam ou encurtam o temporizador. A sua [Tecnologia de foguetes](/wiki/06-Items/Rockets.md#rocket-tech), uma habilidade de piloto, também escala o dano (1,00 no nível 1, 1,30 no nível 100) e pode fazer um foguete falhar. Os [asteroides](/wiki/03-Mechanics/Asteroid-Mining.md) sofrem dano de foguetes e, dos lasers, 5% do que uma rajada faz a uma nave (contam os seus amplificadores, boosters, munição e acertos críticos, e depois a blindagem do asteroide é descontada); drones não fazem nada com eles, e um asteroide no caminho de um disparo recebe o acerto no lugar da nave que está atrás ([Cobertura](/wiki/03-Mechanics/Asteroid-Mining.md#cover)), e uma [Energetic Wall](/wiki/06-Items/Extras.md#energetic-wall) também.

### 3c. Tecnologia laser {#laser-tech}

A sua **Tecnologia laser**, uma [perícia do piloto](/wiki/03-Mechanics/Pilot-Skills.md), muda duas coisas numa rajada contra uma nave. Ela multiplica o dano da rajada por um fator que é 1 no nível 1 e sobe com o nível (o dano base e o dano fixo de um acerto crítico, os dois). E define a chance de a rajada acertar. Uma rajada que passa longe mostra um “Miss” flutuante sobre o alvo, não causa dano e **ainda gasta a munição**; ela não é testada também contra a chance de esquiva do próprio alvo. O fator e a chance em cada nível estão na tabela de [Perícias do piloto](/wiki/03-Mechanics/Pilot-Skills.md#the-stats). A [Tecnologia de foguetes](/wiki/06-Items/Rockets.md#rocket-tech) faz o mesmo com os foguetes. As **Laser Optics** (veja [Extras](/wiki/06-Items/Extras.md#laser-optics)), itens que você coloca em um slot de extras, somam de 2 a 10 pontos a essa chance, sem nunca passar de 100%; só vale a melhor que você tem equipada. Com uma equipada, a dica do cartão do laser e do bloco de dano do Hangar ganha uma linha com a chance total.

### 4. Ficar de frente para o alvo {#4-facing-the-target}

Uma nave ou um alienígena que está com o alvo travado e atirando gira para ficar de frente para o alvo, seja qual for o rumo em que está voando (circulando, recuando ou parado), e volta ao seu curso quando para de atirar.

### 5. Alcance {#5-range}

Uma nave dispara uma rajada por segundo enquanto o alvo está dentro do seu **alcance**, e segura o fogo enquanto o alvo está mais longe: o fogo deixa de gastar munição até o alvo chegar perto o bastante de novo, e o painel do alvo mostra “Fora de alcance”. O alcance é **a média dos alcances de todos os seus lasers** (os lasers dos drones também), arredondada para a unidade mais próxima, e é um único número para a nave inteira: dentro dele todo laser dispara, fora dele nenhum dispara. Um laser de longo alcance ao lado de lasers curtos, portanto, não amplia o seu alcance: um Starfire-III (850) e dois Quantum Laser II (700) dão 750. Um bônus de alcance da Forja conta no próprio laser antes da média. Uma nave sem laser não pode disparar os lasers, e o hangar não mostra alcance para ela (um traço); os foguetes dela ainda disparam, cada um com o seu próprio alcance (veja [Foguetes](/wiki/06-Items/Rockets.md)). Veja [Lasers e munição](/wiki/06-Items/Lasers.md) para o alcance de cada laser.

## Números de dano e de cura {#damage-and-heal-numbers}

Um acerto aparece como um número que flutua sobre a nave que ele atinge. **Os seus próprios números** sempre aparecem: o dano que você causa, o dano que você sofre e os seus próprios reparos. **A nave sob o seu círculo de trava** mostra mais: cada acerto e cada cura que ela recebe, **de qualquer fonte**. Isso inclui os lasers, foguetes e drones de outros pilotos, os alienígenas, os Clan Wardens e os reparos e a regeneração de escudo da própria nave. Quando outra pessoa atira no seu alvo, você vê o dano dela.

- **Cores.** Dourado: dano num alienígena ou num piloto inimigo. Vermelho com um sinal de menos: dano numa nave que você protege (um piloto da sua própria corporação ou do seu grupo) e o dano que você mesmo sofre. Verde com um sinal de mais: uma cura, como uma Emergency Repair, um Repair Drone ou um escudo que volta. “Miss” em prata clara: um acerto direto que não causou dano, porque a sua rajada passou longe ([Tecnologia laser](#laser-tech)) ou porque o alvo o esquivou (a esquiva de uma formação, a [Evasão](#grit-and-evasion) de um piloto). Uma rajada crítica é maior e termina com um “!” (ciano gelo quando atinge um alienígena ou um inimigo).
- **Os seus continuam mais claros.** Os números de outros no seu alvo são um pouco menores e mais fracos e ficam numa coluna à direita da nave, para nunca cobrirem os seus.
- **Um número para uma multidão.** Os acertos que chegam juntos são somados num único número com a contagem depois dele (`×35`). Quarenta pilotos atirando numa nave fazem cerca de dois números por segundo, e nunca mais de sete. As curas aparecem uma vez por segundo.
- **Só a nave sob o círculo.** Qualquer outra nave mostra só os seus acertos e os acertos que você recebe. A radiação do buraco negro e o dreno de escudo de uma formação não têm números: aparecem nas barras.
- **A configuração.** Configurações › Interface › **Mostrar o dano de outros no meu alvo**, ativada por padrão. Desativada, você vê só os seus números. **Reduzir movimento** deixa todos os números parados: nenhum surge de repente nem sobe.

---

## Recompensas de abate: o primeiro acerto reivindica {#kill-rewards-first-hit-claims}

As recompensas de um alienígena vão para o piloto que atirou nele primeiro, não para quem dá o último golpe.

- **Reivindicar**: o primeiro piloto cujo tiro causa dano a um alienígena o reivindica. Cada acerto seu renova a sua reivindicação.
- **Perder a reivindicação**: se você não acerta o alienígena por **10 segundos**, a sua reivindicação expira e o próximo piloto a acertá-lo a reivindica. A sua reivindicação também termina quando a sua nave é destruída ou você sai do mapa (por um portal ou desconectando), e voltar dentro dos 10 segundos não a recupera.
- **O abate**: quando o alienígena é destruído, o piloto que detém a reivindicação dele recebe tudo: créditos, Thulium, XP, honra, o abate para missões e pontos de reset, e a caixa de [carga](/wiki/03-Mechanics/Cargo.md). Um piloto que termina um alienígena reivindicado por outro não recebe nada, e o Registro do jogo avisa. Quando a sua reivindicação paga e outro piloto dá o último golpe, o Registro do jogo cita esse piloto e diz que a sua reivindicação paga a você.
- **Pontos de ranking**: o abate também soma pontos PvE ao ranking do piloto que detém a reivindicação, mais quanto mais resistente é o alienígena: 1 por um Seeker, 2 por um Phantasm, 4 por um Bulwark, 7 por um Goombah e 16 por um Crystalys (o artigo de cada alienígena traz o seu). Eles são só de quem fez o abate: a divisão das recompensas de um grupo não os inclui.
- **Ver a reivindicação**: quando você seleciona um alienígena que outro piloto reivindicou, a janela do alvo mostra *Reivindicado por* esse piloto e *Sem recompensa*.
- Os [pilotos de corporação](/wiki/03-Mechanics/Company-Pilots.md) nunca reivindicam um alienígena, e um alienígena que eles terminam ainda paga ao piloto que detém a reivindicação dele.
- Um piloto em um [grupo](/wiki/03-Mechanics/Groups.md) divide o que a sua reivindicação paga com os colegas de grupo que estão por perto e atirando; a reivindicação em si é só do piloto.
- **Os líderes dos [enxames](/wiki/05-Swarms/Swarms.md), as Dormant Pulses e os [Clan Wardens](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot) são a exceção**: um chefe de enxame, cada Dormant Pulse e cada Clan Warden pagam pelo dano que cada piloto causou a eles, não pelo primeiro acerto, e a caixa de carga deles vai para o piloto que mais causou dano ([como o abate de um chefe paga](/wiki/05-Swarms/Swarms.md#how-a-boss-kill-pays)). Os demais seguidores, os Pirate Scouts e os Seeker Slaves, pagam pela reivindicação, como qualquer alienígena. Os pontos PvE de uma nave de enxame estão na página Enxames. Quando o grupo de quem mais causou dano tem dois ou mais pilotos que danificaram o chefe, a caixa dele é dividida em uma caixa pessoal para cada um deles ([Carga](/wiki/03-Mechanics/Cargo.md#personal-crates)).

---

## Alienígenas que só revidam {#aliens-that-only-fight-back}

O Seeker e o Goombah nunca começam uma luta. Cada um se volta contra um piloto que o acerta (um acerto que causa dano; o fogo de outro alienígena nunca o provoca), luta contra o piloto indicado em [Contra quem um alienígena luta](#who-an-alien-fights) e desiste **10 segundos** depois de qualquer um o ter acertado pela última vez. Deixado em paz por **30 segundos**, o casco dele se recupera 2% do máximo por segundo. Os outros alienígenas (Phantasm, Bulwark, Crystalys) vão atrás de qualquer piloto desprotegido que chegue ao raio de agressão deles (700, 700 e 900 unidades) e nunca recuperam o casco; o escudo de todo alienígena volta a recarregar 15 segundos depois do último acerto dele. Uma [habilidade especial](/wiki/03-Mechanics/Special-Abilities.md) é a única exceção: um alienígena com Regeneração ou Dreno de vida conserta o casco uma vez, no meio da luta.

---

## Contra quem um alienígena luta {#who-an-alien-fights}

Um alienígena continua lutando contra **o primeiro piloto que atirou nele**, enquanto ainda puder perseguir esse piloto: o piloto está no mapa, fora de uma zona segura, não está camuflado nem dentro da janela do próprio EMP, está vivo e o acertou nos últimos **10 segundos** (cada acerto reinicia os 10 segundos: uma rajada de laser, um foguete ou a borda de uma explosão, tanto faz). Enquanto isso vale, os tiros de outros pilotos nunca o desviam, por mais perto que estejam ou por mais vezes que acertem, de modo que um piloto pode segurar um alienígena enquanto outros atiram nele.

Quando o primeiro piloto sai da luta (sai do mapa, chega a uma zona segura, se camufla ou dispara um EMP, é destruído ou deixa de acertar o alienígena por 10 segundos), o alienígena se volta contra o **próximo** piloto que entrou na luta, na ordem em que atiraram nele pela primeira vez, e não contra o que o acertou por último. Um piloto que saiu da luta e atira nele de novo entra no fim da fila. Um alienígena acompanha os primeiros **32** pilotos que atiraram nele; um 33º atirador não faz parte da fila até que um deles saia da luta e, em uma multidão de qualquer tamanho, o alienígena continua no primeiro.

Os [pilotos de corporação](/wiki/03-Mechanics/Company-Pilots.md) contam depois de todos os jogadores: um alienígena só luta contra um piloto de corporação enquanto nenhum jogador que ele ainda possa perseguir tiver atirado nele, um jogador que atira em um alienígena que um piloto de corporação está combatendo toma o lugar desse piloto, e um piloto de corporação nunca desvia um alienígena de um jogador. Nada disso muda quem recebe as recompensas do alienígena: isso cabe à reivindicação ([Recompensas de abate](#kill-rewards-first-hit-claims)).

---

## Alienígenas perdem o interesse {#aliens-lose-interest}

Nenhum alienígena segue você pelo mapa inteiro. Mas um alienígena que você está **acertando** não está perdendo o interesse, ele está lutando contra você: por **10 segundos** depois do seu último acerto (cada acerto reinicia os 10 segundos, seja uma rajada de laser, um foguete ou a borda de uma explosão), ele voa na sua direção, na velocidade dele, sempre que você está além do seu alcance de ataque (Seeker 600, Phantasm e Bulwark 700, Goombah 800, Crystalys 900), e continua se aproximando e atirando até você estar ao alcance. Não há limite para a distância que ele percorre enquanto você continuar a acertá-lo. Um laser que alcança mais longe que a arma do alienígena (um Starfire-III alcança 850 unidades, um Helios Beam 900) não deixa você acertá-lo de onde ele não pode responder, e uma nave mais rápida só o mantém atrás de você enquanto você continuar atirando. Ele ainda desiste de você na hora se você chega a uma zona segura, se camufla ou sai do mapa.

Quando vários pilotos acertam o mesmo alienígena, ele continua no primeiro que atirou nele (veja [Contra quem um alienígena luta](#who-an-alien-fights)): ele se aproxima desse piloto e atira, de modo que um grupo parado ao redor dele, logo fora do alcance, não consegue mantê-lo correndo de um para o outro sem nunca responder.

Um alienígena que escolheu você como alvo (um Phantasm, Bulwark ou Crystalys de que você se aproximou, ou qualquer alienígena em que você atirou) e que você não acerta há 10 segundos desiste assim que uma destas condições é verdadeira:

- **Você nunca atirou nele:** você está a mais de **1.200 unidades** dele, ou ele voou **2.000 unidades** a partir de onde a perseguição começou.
- **Você atirou nele no último minuto:** você está a mais de **2.500 unidades** dele, ou ele voou **3.000 unidades** a partir de onde a perseguição começou. Uma luta que você começou continua justa.

Um alienígena que desiste passa a vagar de onde está, nunca indo para onde viu você pela última vez (nem quando você se camufla ou dispara um EMP), e não escolhe você como alvo de novo por **8 segundos**, a menos que você atire nele. Cada alienígena decide por si, então um bando misto vai se desfazendo conforme você se afasta voando. Os alienígenas nunca seguem você para dentro de uma zona segura nem por um portal, e os que perderam você perto de um se afastam dele, cada um para o seu lado, para não ficarem esperando amontoados. O interesse de um alienígena nunca fica abaixo do alcance de ataque e do raio de agressão dele, mais 100 unidades.

Os alienígenas não se empurram entre si: uma matilha atrás de um piloto se aproxima sem deixar espaço entre as suas naves, e uma matilha que perdeu o piloto só se dispersa quando cada alienígena escolhe o próprio caminho. Um alienígena, porém, fica afastado de uma **nave**: ele nunca acaba dentro do casco de um piloto, e um piloto que para em cima de um o empurra.

Voar mais rápido só ajuda até certo ponto: uma Protos (180) é só um pouco mais rápida do que um Phantasm (160) ou um Bulwark (175), não é mais rápida do que um Goombah (180) e é mais lenta do que um Crystalys (230), então o limite de distância, e não a sua velocidade, encerra a perseguição.

---

## Sofrer dano e zonas seguras {#taking-damage-safe-zones}

Quando a sua nave é atingida por um inimigo ou NPC, o dano é processado assim:

### 1. Absorção do escudo {#1-shield-absorption}

O dano recebido é dividido entre os escudos e os pontos de vida pela **Absorção média** da sua nave: a média da absorção dos seus escudos, cada um contado com as suas células de escudo, mais o Shield Absorbance Boost da Loja de PR (veja [Mecânica dos escudos](/wiki/03-Mechanics/Shields.md)). Ela **não tem teto de 100%**: o que os escudos recebem de um impacto é a sua absorção **menos a penetração de escudo de quem ataca**, entre 0% e 100%.
- **A absorção** (por exemplo, 91% para o melhor escudo com as melhores células, 62% para um Basic Shield Core com duas Absorption Shield Cell I) de cada impacto é recebida pelos escudos, menos a penetração do impacto: os 35% de um Lancet III deixam 56% nos escudos de uma nave de 91%, e o resto (44% nesse caso) atinge os HP diretamente.
- A **penetração de escudo** vem dos foguetes de alvo único (10 a 35%) e da munição de laser x3 e x4 (5% e 10%); os alienígenas não têm nenhuma. Uma nave acima de 100% (112%, por exemplo) segura um impacto inteiro contra uma penetração de até a diferença (12% nesse caso). Os Penetration Amps dos lasers de quem atira (+5,6% a +24% por slot) e uma formação de drones se somam a ela, e nada limita o total.
- Um escudo baixo demais para a sua parte passa a diferença para os HP; se os escudos estão totalmente esgotados, **100%** de todo o dano restante atinge os HP.
- Os alienígenas não têm atributo de absorção: os escudos deles recebem 85% de cada impacto (menos a penetração do impacto), e o casco, o resto. As criaturas da Deep Void são a exceção: os escudos delas recebem 95%.
- **Formações de drones.** Rampart aumenta a sua absorção em 17% (Shrike a reduz em 10%), e Asterism dá a cada acerto direto em você 7% de chance de não causar dano nenhum (um “Errou” flutuante aparece), e os acertos que chegam são divididos entre escudo e casco como de costume. Gemini (+12 pontos) soma penetração à sua própria munição e aos foguetes diretos, e Stiletto (+25 pontos de penetração de foguetes) só aos foguetes diretos, sem limite ([Formações de drones](/wiki/03-Mechanics/Formations.md)). Para um laser, os amps dele também contam.

### 2. Imunidade na zona segura {#2-safe-zone-immunity}

A base de origem de cada corporação (mapas X-1) tem zonas seguras.
- Entrar em uma zona segura deixa a sua nave completamente imune a dano.
- **Quebra de agressão**: atacar um inimigo remove imediatamente a sua imunidade de zona segura, mesmo que você esteja fisicamente dentro de uma.
- Um anel ao redor da estação de cada base de origem e de cada portal protege você depois que se passaram 5 segundos desde que você foi atingido e 15 desde que você atirou. Enquanto ele protege você e você está fora de combate, a janela do hangar permite trocar de nave sem sair do jogo: veja [O hangar em voo](/wiki/03-Mechanics/Hangar.md).
- As estações existem nas bases de origem (`x-1`) e nas fronteiras (`x-4`), mas só a estação de uma base de origem tem anel: a estação do Mission Control de uma fronteira não protege ninguém. Os setores de perigo (`DS-1` a `DS-4`) não têm nenhuma: ali, os anéis ao redor dos portais são as únicas zonas seguras.

### 3. Sob ataque em um setor de perigo {#3-under-attack-in-a-danger-sector}

Um salto por um portal leva 3 segundos (veja [Viagem pelo mapa espacial](/wiki/01-General/Spacemap%20Travel.md)). Nos setores de perigo (`DS-1` a `DS-4`), um piloto cuja nave foi atingida por outro piloto ou por um alienígena nos últimos **10 segundos** não pode iniciar um, e um acerto cancela um salto em andamento. Em todos os outros lugares, os ataques nunca interrompem um salto, e nada interrompe a coleta de uma caixa de [carga](/wiki/03-Mechanics/Cargo.md).

### 4. Tenacidade e Evasão {#grit-and-evasion}

Três [perícias do piloto](/wiki/03-Mechanics/Pilot-Skills.md) mudam o que um acerto faz com você, além dos seus escudos e da sua formação:

- **Tenacidade** tira uma parte do dano de cada acerto que você recebe, antes que o escudo e o casco o dividam entre si, e por isso reduz os dois. A parte cresce com o nível da perícia.
- **Evasão** soma-se à chance de um acerto direto não causar nenhum dano (aparece um “Miss” flutuante). A nave de todo piloto já tem uma pequena chance própria; a Evasão se soma a ela, e uma [formação de drones](/wiki/03-Mechanics/Formations.md) com evasão se soma às duas. A chance não pode passar de 100%. Uma explosão em área não tem mira e nunca é esquivada.
- **Tecnologia de escudos** soma pontos à [absorção](/wiki/03-Mechanics/Shields.md#2-shield-absorbance-damage-split-) dos seus escudos, a parte de cada acerto que eles recebem no lugar do seu casco, e faz com que recarreguem mais rápido.

Os números de cada nível estão na tabela de [Perícias do piloto](/wiki/03-Mechanics/Pilot-Skills.md#the-stats).

---

## Recuperação e reparo {#recovery-repair}

Para se recuperar do combate, os pilotos podem contar com a regeneração passiva e com bots utilitários ativos:

### 1. Regeneração passiva do escudo {#1-shield-passive-regeneration}

- **Funcionamento**: restaura pontos de escudo iguais à taxa de recarga do seu escudo por segundo.
- **Atraso**: interrompida pelo combate; a regeneração passiva só volta depois de **15 segundos** sem receber dano.
- **Formações de drones**: Adamant e Redoubt devolvem escudo a cada segundo, inclusive em combate (veja [Formações de drones](/wiki/03-Mechanics/Formations.md)).

### 1b. Siphon Battery

A munição [Siphon Battery](/wiki/06-Items/Lasers.md) soma na hora ao seu escudo o escudo que drena de um alvo, até o seu máximo. Ganhar escudo não é sofrer dano, então isso não atrasa a sua regeneração passiva.

### 2. Drones de reparo (reparo do casco) {#2-repair-drones-hull-repair-}

- **Funcionamento**: se você equipa um Repair Drone (nos extras do hangar), você o liga na barra de atalhos (arraste-o do seletor de Extras para um slot) e ele repara o seu casco (HP). Qualquer acerto o desliga, e ele para quando o casco está cheio. Com uma [Auto-Repair CPU](/wiki/06-Items/Extras.md#auto-repair-cpu) equipada, você não precisa ligá-lo de novo: a CPU o lança sozinha assim que o atraso indicado abaixo passa, a menos que você o tenha parado à mão.
- **Taxa de reparo**: restaura uma porcentagem dos seus pontos de vida máximos por segundo (só conta o melhor drone equipado, eles não se somam):
  - **Repair Drone I**: 2% dos HP máx. / s
  - **Repair Drone II**: 3% dos HP máx. / s
  - **Repair Drone III**: 4% dos HP máx. / s
  - **Repair Drone IV**: 5% dos HP máx. / s
- **Atraso**: os drones de reparo só começam a remendar o casco depois de **10 segundos** sem receber dano.
- **Em um slot de habilidade**, um Repair Drone não repara sozinho: ele dá a você o **Emergency Repair**, um botão que cura uma parte dos seus pontos de vida máximos ao longo de dez segundos, mesmo sob fogo (veja [Habilidades](/wiki/03-Mechanics/Abilities.md)).

---

## Camuflagem e o EMP {#cloaking-and-the-emp}

Um tiro precisa de uma trava. Uma Cloaking CPU (um [extra](/wiki/06-Items/Extras.md)) e a EMP Charge (um [consumível](/wiki/06-Items/Rockets.md#emp-charge) levado como um foguete) tiram a sua:

- **Cloaking CPU**: enquanto você está camuflado (não há limite de tempo), os pilotos de outras corporações, os alienígenas e os pilotos de corporação não veem a sua nave e não conseguem travar nela; eles veem um simples ponto vermelho no minimapa onde você está. A sua primeira rajada encerra a camuflagem, e você não pode se camuflar de novo por um minuto, nem dentro de 10 segundos depois de um acerto ou de um tiro.
- **EMP Charge**: por 3 segundos ninguém pode travar em você, e toda trava que já está em você se rompe na hora. Ele encerra toda camuflagem a até 1.500 unidades do piloto que o dispara, exceto as do próprio grupo do piloto. Ele não esconde você, e não é invulnerabilidade: ele impede o que precisa de trava.

Um foguete também é um tiro: ele encerra a sua própria camuflagem, e a explosão em área do foguete de outra pessoa ainda machuca uma nave camuflada e encerra a camuflagem dela, porque uma explosão não precisa de trava (veja [Foguetes](/wiki/06-Items/Rockets.md)). O EMP detém lasers travados e foguetes guiados, não uma explosão.

Nenhum dos dois altera uma reivindicação de abate: uma reivindicação é o histórico de quem acertou um alienígena, não uma trava, e a camuflagem libera a sua.
