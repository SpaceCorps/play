<!-- wiki-i18n source: 2f87816823bffe40 -->
<!-- wiki-i18n title: Masmorras -->
# Masmorras {#dungeons}

<!-- wiki-search: dungeon; dungeons; gate; gates; clan gate; clan gates; clan dungeon; summon; warlord; gate warlord; boss; maze; loot zone; chest; card; vote; stage; instance; gate delta; gate epsilon; gate zeta; gate eta; gate theta; gate iota; gate goombah; gate pirate; gate crystalys; portal; clan portal; join; clan gate alerts; clan dungeon window; clan dungeon alerts; dungeon goombah; dungeon pirate; dungeon crystalys; dungeon warlord; 75 percent; three quarters; start room; fog; guards; locked room; boss room; booster; boosters; swarm assist; focus most wanted; zone of chaos; rocket barrage; masmorra; masmorras; portão; portões; senhor da guerra; labirinto; fase; zona de saque; carta; portal; portal do clã; booster; névoa; guardiões; sala inicial; sala trancada; apoio do enxame; zona do caos; alertas de portão do clã; masmorra do clã; alertas de masmorra do clã; três quartos; 75 por cento; radiation donut; donut; rosquinha de radiação -->

Uma **masmorra** é um labirinto fechado com um **Senhor da guerra** no fim (antes da 0.5.2 o jogo a chamava de portão). Um vice-líder ou o líder de um [clã](/wiki/03-Mechanics/Clans.md) abre uma e a paga com o banco do clã, e os membros do clã voam juntos para dentro como um único [grupo](/wiki/03-Mechanics/Groups.md). Eles abrem caminho entre os alienígenas do labirinto, abrem zonas de saque para escolher uma carta em cada uma e derrubam o Senhor da guerra. Todos voam como um único grupo, e um grupo não escapa do dano em área de um foguete: a explosão de um Ember, de um Scatter ou de uma N.U.K.E. e a zona de radiação que uma N.U.K.E. deixa ferem você e os membros do seu grupo pela metade do que fazem a outra nave. Por isso, cuide para onde você atira (veja [Grupos](/wiki/03-Mechanics/Groups.md#rules-of-engagement)). Todo piloto que participou da luta é pago quando o Senhor da guerra cai, dentro dos limites mais abaixo. As masmorras ficam na aba **Masmorras** da página do clã.

Uma masmorra é uma luta só contra os alienígenas: ninguém pode atacar dentro dele um colega de clã nem qualquer outra pessoa. Os alienígenas pagam ao cair, como os alienígenas do jogo em que são baseados ([o que os alienígenas pagam](#what-the-aliens-pay)). A conclusão é do Senhor da guerra, então a única maneira de ser pago por ela é estar na luta quando ele cai.

Uma masmorra não é um [portão solo](/wiki/03-Mechanics/Solo-Gates.md). Um portão solo é uma arena em que só você voa, aberta com peças que você encontra no Materializador de Energia; os dois têm regras, pagamentos e limites separados.

## Em resumo {#at-a-glance}

<!-- dungeons-glance:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Abre**: A partir do dia 1 da temporada
- **Quem abre uma masmorra**: Um vice-líder ou o líder, que paga o preço com o banco do clã
- **Grupo**: De 3 a 10 membros do clã, em um só grupo
- **Masmorras por dia**: 6 por clã em um dia UTC, um aberto por vez
- **Masmorras ao mesmo tempo**: 6 em um mundo
- **Mapas**: Gate Delta, Gate Epsilon, Gate Zeta, Gate Eta, Gate Theta, Gate Iota
- **Labirintos**: 8; uma é sorteada quando uma masmorra é aberta
- **Sala do chefe**: Abre quando 75% dos Crystalys e de seus Twins são destruídos, arredondado para cima, e cada zona de saque é capturada
- **Reunião**: 10 min para reunir e iniciar. Uma masmorra que ninguém inicia se fecha, e o preço volta ao banco do clã
- **Limite de tempo**: Fase 1: 95 min, Fase 2: 130 min, Fase 3: 165 min, Masmorra corrompida: 200 min a partir do início. Quando esgota, a masmorra falha e a conclusão não paga nada
- **Vazio**: Uma masmorra sem ninguém dentro por 3 min falha
- **Depois que o Senhor da guerra cai**: A masmorra fica aberta por 2 min, para os pilotos que estão dentro
- **Voltar**: Um piloto que saiu ou foi destruído pode voltar a entrar voando quantas vezes quiser, com pelo menos 20 s entre duas voltas

<!-- dungeons-glance:end -->

## Como é uma partida {#how-a-run-goes}

1. **Invocar.** Na aba Masmorras, um [vice-líder ou o líder](/wiki/03-Mechanics/Clans.md#hierarchy-roles) escolhe uma fase e aperta **Invocar**. O preço sai do [banco do clã](/wiki/03-Mechanics/Clans.md#clan-economy-taxation), e a masmorra recebe um dos mapas listados acima. Uma masmorra que ninguém inicia se fecha, e o preço volta ao banco.
2. **Entrar.** Os membros do clã apertam **Entrar** na janela do Clã enquanto estão voando, saltam pelo portal do clã ou apertam **Entrar** no cartão de aviso (veja Entrar). Todos pousam na sala inicial, e os pilotos lá dentro formam o grupo da masmorra.
3. **Iniciar.** A sala inicial é uma sala pequena numa ponta do labirinto, e a porta dela fica fechada enquanto a masmorra se reúne. Não há alienígenas nela, então é seguro esperar ali. A masmorra **inicia sozinha** quando todos os pilotos que ela espera estão dentro e o grupo é grande o bastante. Ele espera os membros do clã que estão online, não ausentes e no grupo de um piloto que entrou, e inicia na hora quando o grupo está cheio. O piloto que abriu a masmorra, ou um oficial, pode apertar **Iniciar** para começar mais cedo com os pilotos que estiverem dentro, se forem o bastante. Um piloto que sai deixa de ser esperado, e o mesmo vale para quem ainda não entrou e saiu do grupo ou ficou offline. Quando a masmorra inicia, a porta se abre para sempre, e depois disso só podem voltar os pilotos que já estavam dentro.
4. **Abrir caminho pelo labirinto.** Você entra por uma ponta do labirinto e o Senhor da guerra espera na outra, numa sala trancada. O labirinto é escuro: você só vê o que o grupo explorou e o que está perto das naves dele. Os alienígenas esperam em bandos nos corredores, e um bando sai no momento em que um piloto voa para o trecho de corredor onde ele espera, e então caça o grupo pelo labirinto.
5. **Abrir as zonas de saque.** Anéis no labirinto marcam as zonas. Segure uma e o grupo vota numa carta, que é paga junto com o pagamento do Senhor da guerra. A porta da sala do Senhor da guerra só se abre quando cada zona é capturada.
6. **Destrancar a sala do chefe.** Destrua três quartos dos Crystalys e de seus Twins do labirinto e capture cada zona de saque, e a porta da sala do Senhor da guerra se abre. Até lá, o Senhor da guerra não pode ser ferido. Os outros alienígenas ficam onde estão, e você também pode destruí-los.
7. **Derrotar o Senhor da guerra.** Quebre seu escudo e seu casco e responda às suas habilidades. Quando ele cai, a masmorra está concluída.
8. **Ser pago.** O pagamento vem no momento em que o Senhor da guerra cai. A masmorra continua aberta um pouco mais para os pilotos lá dentro e depois se fecha.

## Entrar {#entering}

Para entrar em uma masmorra você precisa de uma **nave em voo**, então pressione **Jogar** primeiro e depois abra a janela do Clã, e de um [grupo](/wiki/03-Mechanics/Groups.md) com membros suficientes do clã. Você também precisa do **nível** que a fase pede, e não pode já estar dentro de outra masmorra. O grupo de uma masmorra tem um limite de tamanho: quando está cheio, ninguém mais entra.

Um vice-líder ou o líder abre uma masmorra, uma de cada vez para o clã, e só até o número de masmorras por dia. O banco do clã precisa ter o preço. Um clã só pode abrir uma fase depois de concluir a anterior.

Dentro de uma masmorra você não pode trocar de mundo, e a Jump CPU e a Base CPU não funcionam. O botão **Sair** da janela Masmorra do clã leva você para fora. Ele pede confirmação antes, a não ser que o Senhor da guerra já tenha caído: aí você sai na hora. Um piloto que saiu, ou que foi destruído, pode voltar a entrar; a lista em **Em resumo** diz quantas vezes e quanto ele espera entre duas voltas.

### O portal do clã e o aviso {#the-clan-portal-and-the-call}

Quando uma masmorra é aberta, o clã ganha um **portal** para ela no mapa de origem de cada corporação (`M-1`, `T-1` e `G-1`), um pouco fora da zona segura da estação. Só os pilotos do clã o veem: para todos os outros ele não existe. Ele não tem zona segura própria. Voe até ele e salte como em qualquer outro portal, e ele leva você à masmorra com as regras de **Entrar**: uma nave em voo, um grupo com membros suficientes do clã, o nível da fase e vaga no grupo. Depois que a masmorra inicia, só os pilotos que já estavam dentro podem usá-lo. O portal some quando a masmorra termina.

Enquanto a masmorra do seu clã se reúne e você voa em outro lugar, um **aviso** chega a você: um cartão no alto da tela de voo, com um som. Ele diz quem abriu a masmorra, quantos pilotos estão dentro e por quanto tempo a masmorra fica aberta. O botão **Entrar** do cartão leva você para dentro, como **Entrar** na aba Masmorras, e quando você sai da masmorra sua nave volta para onde estava. Esse botão fica esmaecido enquanto o seu grupo é pequeno demais. **Agora não** esconde o cartão dessa masmorra. Se o seu grupo já está dentro e a masmorra espera por você, o cartão diz isso. O cartão chega aos pilotos do clã que estão voando (não aos que estão ancorados numa estação) e que têm o nível que a fase pede. Você pode desligar o cartão e o som dele em **Alertas de masmorra do clã**, em Configurações › Geral › Grupos.

### A janela Masmorra do clã {#the-clan-dungeon-window}

Dentro de uma masmorra a partida tem uma janela própria, **Masmorra do clã**. Ela mostra o tempo que passou e o que resta, quantos alienígenas voam e quantos foram destruídos, o que o grupo deve fazer agora (explorar o labirinto, segurar uma zona, achar o chefe, destruir três quartos dos Crystalys e de seus Twins e capturar cada zona de saque, derrotar o Senhor da guerra), a barra de retenção enquanto você está numa zona, a habilidade do Senhor da guerra com a contagem regressiva e o botão **Sair**. É uma janela como as outras: arraste pela barra de título e feche com a luz vermelha no canto. Ela abre sozinha quando você entra numa masmorra, uma vez para cada masmorra: se você a fecha, ela fica fechada até a próxima masmorra. A barra de ferramentas tem um botão **Masmorra do clã** para ela enquanto você está numa masmorra. Com a janela fechada, uma habilidade do Senhor da guerra que está para começar ou em andamento aparece como uma faixa de uma linha com o nome e a contagem regressiva. Clique na faixa para abrir a janela de novo. Enquanto uma votação de recompensa ou uma escolha de booster está aberta e a sua janela fechada, a janela Masmorra do clã tem uma linha para ela, com o relógio e um botão **Escolher** que a abre de novo.

## As fases {#the-stages}

Uma masmorra tem uma fase, e a fase é a dificuldade dela. Uma fase mais alta tem alienígenas mais resistentes que batem mais forte, e paga mais. Os multiplicadores da tabela são os dos alienígenas. Dano quer dizer os lasers e foguetes deles. O Senhor da guerra não segue a tabela: ele tem números próprios para cada fase, mais abaixo. A tabela também diz quantos alienígenas uma fase envia em comparação com a primeira. O **preço** sai do banco do clã quando a masmorra é aberta.

<!-- dungeons-stages:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Fase | Requisito | Casco e escudo dos alienígenas | Número de alienígenas | Dano dos alienígenas | Preço da masmorra (créditos, do banco do clã) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| **Fase 1** | A partir do nível 6 | ×1 | ×1 | ×1 | 500.000 |
| **Fase 2** | A partir do nível 7 | ×1,5 | ×1 | ×1,5 | 1.000.000 |
| **Fase 3** | A partir do nível 8 | ×2 | ×1 | ×2 | 2.000.000 |
| **Masmorra corrompida** | A partir do nível 9 | ×2,5 | ×1 | ×4 | 4.000.000 |

<!-- dungeons-stages:end -->

## O labirinto {#the-maze}

Cada masmorra é um labirinto fechado num mapa próprio, um dos mapas da lista acima, e o labirinto é um de vários desenhos. O labirinto ocupa o mapa inteiro, de borda a borda: uma grade de salas e corredores com paredes sólidas. As naves não atravessam uma parede, e uma parede bloqueia os tiros, então é cobertura. Um meteoro cai de cima, e uma parede não o detém.

**Salas e portas.** A sala inicial, onde você pousa, e a sala do Senhor da guerra, na ponta oposta, têm cada uma uma porta. Uma porta fechada é uma parede para naves, tiros e alienígenas. A porta inicial abre quando a masmorra inicia. A do Senhor da guerra fica trancada até três quartos dos Crystalys e de seus Twins serem destruídos e cada zona de saque ser capturada (veja [A sala trancada](#the-locked-room)). Entre as duas, o labirinto tem uma sala de saque para cada zona de saque.

**Névoa.** O labirinto é escuro. Em voo você vê as paredes e os alienígenas dele só onde o grupo esteve, e um trecho curto em volta de cada nave do grupo. Uma sala conta como explorada assim que um de vocês está nela. O minimapa é igual: uma carta do andar inteiro que se preenche conforme o grupo explora, com a entrada, a porta do Senhor da guerra, as zonas que vocês acharam e o Senhor da guerra depois de achado. Os pilotos do seu próprio grupo sempre aparecem.

## Os alienígenas {#the-aliens}

Quatro tipos de alienígenas guardam o labirinto. Eles esperam em bandos nos corredores, nunca numa sala, e um bando sai no momento em que um piloto voa para o trecho de corredor onde ele espera. Não há nada no mapa onde nenhum piloto esteve, então nenhum bando fica atrás das paredes, no fundo do labirinto, antes de você chegar. Um bando não espera vaga: ele está no mapa nesse mesmo momento, por mais alienígenas que já estejam fora. Um trecho de corredor guarda um bando só, então no trecho para onde você voa há um bando para enfrentar e não a soma de vários (um grupo de dez tem mais bandos do que trechos, e ali um trecho guarda dois, que saem os dois). Um bando que saiu não espera por você: ele caça o grupo pelo labirinto, e um bando que perde todo mundo volta para onde saiu e se cura. Um bando sai uma vez só: o que você destrói não volta, e o que você deixa para trás voando continua no mapa. As ondas das zonas de saque são diferentes: a masmorra mantém só um certo número de alienígenas no ar de cada vez, e esse número cresce com o tamanho do grupo, então uma onda que passaria dele espera vaga, e um bando que você destrói deixa a próxima onda entrar. Um grupo maior encontra mais alienígenas, em proporção, um menor encontra menos, e um tipo de alienígena nunca cai abaixo de um.

<!-- dungeons-population:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Alienígenas, para um grupo de 5 | Fase 1 | Fase 2 | Fase 3 | Masmorra corrompida |
| :--- | ---: | ---: | ---: | ---: |
| Dungeon Goombah | 156 | 156 | 156 | 156 |
| Dungeon Pirate | 34 | 34 | 34 | 34 |
| Dungeon Crystalys | 34 | 34 | 34 | 34 |
| Dungeon Crystalys Twin | 11 | 11 | 11 | 11 |
| Total | 235 | 235 | 235 | 235 |
| Para abrir a sala do chefe | 34 | 34 | 34 | 34 |
| A onda de uma zona de saque | 12 × Dungeon Goombah e 1 × Dungeon Crystalys | 12 × Dungeon Goombah e 1 × Dungeon Crystalys | 12 × Dungeon Goombah e 1 × Dungeon Crystalys | 12 × Dungeon Goombah e 1 × Dungeon Crystalys |

- **A onda de uma zona de saque espera vaga**: Quando há 10 vivos por piloto do grupo, ou 70 no total

<!-- dungeons-population:end -->

Cada tipo por vez. O casco e o escudo são os valores de sempre vezes o multiplicador da fase da coluna.

<!-- dungeons-enemies:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

### Dungeon Goombah

- **Parece com**: Goombah
- **Voa em bandos de**: 6
- **Recompensa e saque como**: Goombah

|  | Fase 1 | Fase 2 | Fase 3 | Masmorra corrompida |
| :--- | ---: | ---: | ---: | ---: |
| Casco | {{guide:vitals.hull@Dungeon Goombah}} | {{guide:vitals.hull*1.5@Dungeon Goombah}} | {{guide:vitals.hull*2@Dungeon Goombah}} | {{guide:vitals.hull*2.5@Dungeon Goombah}} |
| Escudo | {{guide:vitals.shield@Dungeon Goombah}} | {{guide:vitals.shield*1.5@Dungeon Goombah}} | {{guide:vitals.shield*2@Dungeon Goombah}} | {{guide:vitals.shield*2.5@Dungeon Goombah}} |
| Dano dos lasers (uma salva por segundo) | {{guide:vitals.dps@Dungeon Goombah}} | {{guide:vitals.dps*1.5@Dungeon Goombah}} | {{guide:vitals.dps*2@Dungeon Goombah}} | {{guide:vitals.dps*4@Dungeon Goombah}} |
| Velocidade | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} | {{guide:vitals.speed@Dungeon Goombah}} |
| Alcance dos lasers | 800 | 800 | 800 | 800 |
| Raio de agressão | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} | {{guide:vitals.aggro@Dungeon Goombah}} |
| Recompensa e saque, múltiplo do original | ×1 | ×1,5 | ×2 | ×2,5 |
| Créditos por destruição | {{guide:spoils.pay.credits@Goombah#1}} | {{guide:spoils.pay.credits*1.5@Goombah#1}} | {{guide:spoils.pay.credits*2@Goombah#1}} | {{guide:spoils.pay.credits*2.5@Goombah#1}} |
| Thulium por destruição | {{guide:spoils.pay.thulium@Goombah#1}} | {{guide:spoils.pay.thulium*1.5@Goombah#1}} | {{guide:spoils.pay.thulium*2@Goombah#1}} | {{guide:spoils.pay.thulium*2.5@Goombah#1}} |
| Experiência por destruição | {{guide:spoils.pay.experience@Goombah#1}} | {{guide:spoils.pay.experience*1.5@Goombah#1}} | {{guide:spoils.pay.experience*2@Goombah#1}} | {{guide:spoils.pay.experience*2.5@Goombah#1}} |
| Honra por destruição | {{guide:spoils.pay.honor@Goombah#1}} | {{guide:spoils.pay.honor*1.5@Goombah#1}} | {{guide:spoils.pay.honor*2@Goombah#1}} | {{guide:spoils.pay.honor*2.5@Goombah#1}} |

### Dungeon Pirate

- **Parece com**: Pirate Boss
- **Voa em bandos de**: 2
- **Recompensa e saque como**: Pirate Boss
- **Foguete**: Um foguete reto a cada 5 s, alcance de 1.100 unidades

|  | Fase 1 | Fase 2 | Fase 3 | Masmorra corrompida |
| :--- | ---: | ---: | ---: | ---: |
| Casco | {{guide:vitals.hull@Dungeon Pirate}} | {{guide:vitals.hull*1.5@Dungeon Pirate}} | {{guide:vitals.hull*2@Dungeon Pirate}} | {{guide:vitals.hull*2.5@Dungeon Pirate}} |
| Escudo | {{guide:vitals.shield@Dungeon Pirate}} | {{guide:vitals.shield*1.5@Dungeon Pirate}} | {{guide:vitals.shield*2@Dungeon Pirate}} | {{guide:vitals.shield*2.5@Dungeon Pirate}} |
| Dano dos lasers (uma salva por segundo) | {{guide:vitals.dps@Dungeon Pirate}} | {{guide:vitals.dps*1.5@Dungeon Pirate}} | {{guide:vitals.dps*2@Dungeon Pirate}} | {{guide:vitals.dps*4@Dungeon Pirate}} |
| Dano do foguete | {{guide:behaviour.ability:rocket.damage@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*1.5@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*2@Dungeon Pirate}} | {{guide:behaviour.ability:rocket.damage*4@Dungeon Pirate}} |
| Velocidade | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} | {{guide:vitals.speed@Dungeon Pirate}} |
| Alcance dos lasers | 700 | 700 | 700 | 700 |
| Raio de agressão | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} | {{guide:vitals.aggro@Dungeon Pirate}} |
| Recompensa e saque, múltiplo do original | ×1 | ×1,5 | ×2 | ×2,5 |
| Créditos por destruição | {{guide:spoils.pay.credits@Pirate Boss#1}} | {{guide:spoils.pay.credits*1.5@Pirate Boss#1}} | {{guide:spoils.pay.credits*2@Pirate Boss#1}} | {{guide:spoils.pay.credits*2.5@Pirate Boss#1}} |
| Thulium por destruição | {{guide:spoils.pay.thulium@Pirate Boss#1}} | {{guide:spoils.pay.thulium*1.5@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2@Pirate Boss#1}} | {{guide:spoils.pay.thulium*2.5@Pirate Boss#1}} |
| Experiência por destruição | {{guide:spoils.pay.experience@Pirate Boss#1}} | {{guide:spoils.pay.experience*1.5@Pirate Boss#1}} | {{guide:spoils.pay.experience*2@Pirate Boss#1}} | {{guide:spoils.pay.experience*2.5@Pirate Boss#1}} |
| Honra por destruição | {{guide:spoils.pay.honor@Pirate Boss#1}} | {{guide:spoils.pay.honor*1.5@Pirate Boss#1}} | {{guide:spoils.pay.honor*2@Pirate Boss#1}} | {{guide:spoils.pay.honor*2.5@Pirate Boss#1}} |

### Dungeon Crystalys

- **Parece com**: Crystalys
- **Voa em bandos de**: 2
- **Recompensa e saque como**: Crystalys

|  | Fase 1 | Fase 2 | Fase 3 | Masmorra corrompida |
| :--- | ---: | ---: | ---: | ---: |
| Casco | {{guide:vitals.hull@Dungeon Crystalys}} | {{guide:vitals.hull*1.5@Dungeon Crystalys}} | {{guide:vitals.hull*2@Dungeon Crystalys}} | {{guide:vitals.hull*2.5@Dungeon Crystalys}} |
| Escudo | {{guide:vitals.shield@Dungeon Crystalys}} | {{guide:vitals.shield*1.5@Dungeon Crystalys}} | {{guide:vitals.shield*2@Dungeon Crystalys}} | {{guide:vitals.shield*2.5@Dungeon Crystalys}} |
| Dano dos lasers (uma salva por segundo) | {{guide:vitals.dps@Dungeon Crystalys}} | {{guide:vitals.dps*1.5@Dungeon Crystalys}} | {{guide:vitals.dps*2@Dungeon Crystalys}} | {{guide:vitals.dps*4@Dungeon Crystalys}} |
| Velocidade | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} | {{guide:vitals.speed@Dungeon Crystalys}} |
| Alcance dos lasers | 900 | 900 | 900 | 900 |
| Raio de agressão | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} | {{guide:vitals.aggro@Dungeon Crystalys}} |
| Recompensa e saque, múltiplo do original | ×1 | ×1,5 | ×2 | ×2,5 |
| Créditos por destruição | {{guide:spoils.pay.credits@Crystalys#1}} | {{guide:spoils.pay.credits*1.5@Crystalys#1}} | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*2.5@Crystalys#1}} |
| Thulium por destruição | {{guide:spoils.pay.thulium@Crystalys#1}} | {{guide:spoils.pay.thulium*1.5@Crystalys#1}} | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*2.5@Crystalys#1}} |
| Experiência por destruição | {{guide:spoils.pay.experience@Crystalys#1}} | {{guide:spoils.pay.experience*1.5@Crystalys#1}} | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*2.5@Crystalys#1}} |
| Honra por destruição | {{guide:spoils.pay.honor@Crystalys#1}} | {{guide:spoils.pay.honor*1.5@Crystalys#1}} | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*2.5@Crystalys#1}} |

### Dungeon Crystalys Twin

- **Parece com**: Crystalys, 1,4 vezes maior
- **Voa em bandos de**: 1
- **Recompensa e saque como**: Crystalys

|  | Fase 1 | Fase 2 | Fase 3 | Masmorra corrompida |
| :--- | ---: | ---: | ---: | ---: |
| Casco | {{guide:vitals.hull@Dungeon Crystalys Twin}} | {{guide:vitals.hull*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2@Dungeon Crystalys Twin}} | {{guide:vitals.hull*2.5@Dungeon Crystalys Twin}} |
| Escudo | {{guide:vitals.shield@Dungeon Crystalys Twin}} | {{guide:vitals.shield*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2@Dungeon Crystalys Twin}} | {{guide:vitals.shield*2.5@Dungeon Crystalys Twin}} |
| Dano dos lasers (uma salva por segundo) | {{guide:vitals.dps@Dungeon Crystalys Twin}} | {{guide:vitals.dps*1.5@Dungeon Crystalys Twin}} | {{guide:vitals.dps*2@Dungeon Crystalys Twin}} | {{guide:vitals.dps*4@Dungeon Crystalys Twin}} |
| Velocidade | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} | {{guide:vitals.speed@Dungeon Crystalys Twin}} |
| Alcance dos lasers | 900 | 900 | 900 | 900 |
| Raio de agressão | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} | {{guide:vitals.aggro@Dungeon Crystalys Twin}} |
| Recompensa e saque, múltiplo do original | ×2 | ×3 | ×4 | ×5 |
| Créditos por destruição | {{guide:spoils.pay.credits*2@Crystalys#1}} | {{guide:spoils.pay.credits*3@Crystalys#1}} | {{guide:spoils.pay.credits*4@Crystalys#1}} | {{guide:spoils.pay.credits*5@Crystalys#1}} |
| Thulium por destruição | {{guide:spoils.pay.thulium*2@Crystalys#1}} | {{guide:spoils.pay.thulium*3@Crystalys#1}} | {{guide:spoils.pay.thulium*4@Crystalys#1}} | {{guide:spoils.pay.thulium*5@Crystalys#1}} |
| Experiência por destruição | {{guide:spoils.pay.experience*2@Crystalys#1}} | {{guide:spoils.pay.experience*3@Crystalys#1}} | {{guide:spoils.pay.experience*4@Crystalys#1}} | {{guide:spoils.pay.experience*5@Crystalys#1}} |
| Honra por destruição | {{guide:spoils.pay.honor*2@Crystalys#1}} | {{guide:spoils.pay.honor*3@Crystalys#1}} | {{guide:spoils.pay.honor*4@Crystalys#1}} | {{guide:spoils.pay.honor*5@Crystalys#1}} |

<!-- dungeons-enemies:end -->

## O Senhor da guerra {#the-warlord}

O Senhor da guerra espera na sala do fim do labirinto, e a queda dele é o que paga a conclusão. Ele não paga por uma destruição própria, como os outros alienígenas pagam. É um Crystalys que cresceu enorme. O casco e o escudo dele crescem com o tamanho do grupo: quanto mais pilotos entram, mais resistente ele é, em proporção. Ele nunca sai da sala dele, com a porta fechada ou aberta: fica dentro das paredes da sala e não caça pelos corredores. Um piloto do lado de fora só consegue atraí-lo até a borda da sala, e por uma porta aberta ele ainda atira em tudo que o laser dele alcança. Ele usa as habilidades uma de cada vez, em ordem aleatória, cada uma com a sua própria recarga. A partir da fase 2, o laser dele dispara contra dois pilotos ao mesmo tempo: os dois mais próximos que ele consegue ver levam, cada um, uma salva inteira.

<!-- dungeons-boss:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Parece com**: Crystalys, 3 vezes maior
- **Recarga do escudo**: 3.000 por segundo, após 15 s sem dano

|  | Fase 1 | Fase 2 | Fase 3 | Masmorra corrompida |
| :--- | ---: | ---: | ---: | ---: |
| Casco | {{guide:vitals.hull@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} |
| Escudo | {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| Dano dos lasers (uma salva por segundo) | {{guide:vitals.dps*0.875~1.125@Dungeon Warlord}} | {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} em cada um de 2 pilotos | {{guide:vitals.dps*1.75~2.25@Dungeon Warlord}} em cada um de 2 pilotos | {{guide:vitals.dps*2.45~3.15@Dungeon Warlord}} em cada um de 2 pilotos |
| Velocidade | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} | {{guide:vitals.speed@Dungeon Warlord}} |
| Alcance dos lasers | 1.100 | 1.100 | 1.100 | 1.100 |

O casco e o escudo acima são para um grupo de 5. Eles crescem com o grupo: são o casco e o escudo do Senhor da guerra juntos, conforme o número de pilotos no grupo quando a masmorra começa.

| Pilotos no grupo | Fase 1 | Fase 2 | Fase 3 | Masmorra corrompida |
| :--- | ---: | ---: | ---: | ---: |
| 3 | {{guide:vitals.hull*0.6@Dungeon Warlord}} + {{guide:vitals.shield*0.6@Dungeon Warlord}} | {{guide:vitals.hull*0.9@Dungeon Warlord}} + {{guide:vitals.shield*0.9@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} |
| 4 | {{guide:vitals.hull*0.8@Dungeon Warlord}} + {{guide:vitals.shield*0.8@Dungeon Warlord}} | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*2.8@Dungeon Warlord}} + {{guide:vitals.shield*2.8@Dungeon Warlord}} |
| 5 | {{guide:vitals.hull@Dungeon Warlord}} + {{guide:vitals.shield@Dungeon Warlord}} | {{guide:vitals.hull*1.5@Dungeon Warlord}} + {{guide:vitals.shield*1.5@Dungeon Warlord}} | {{guide:vitals.hull*2.5@Dungeon Warlord}} + {{guide:vitals.shield*2.5@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} |
| 6 | {{guide:vitals.hull*1.2@Dungeon Warlord}} + {{guide:vitals.shield*1.2@Dungeon Warlord}} | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*4.2@Dungeon Warlord}} + {{guide:vitals.shield*4.2@Dungeon Warlord}} |
| 7 | {{guide:vitals.hull*1.4@Dungeon Warlord}} + {{guide:vitals.shield*1.4@Dungeon Warlord}} | {{guide:vitals.hull*2.1@Dungeon Warlord}} + {{guide:vitals.shield*2.1@Dungeon Warlord}} | {{guide:vitals.hull*3.5@Dungeon Warlord}} + {{guide:vitals.shield*3.5@Dungeon Warlord}} | {{guide:vitals.hull*4.9@Dungeon Warlord}} + {{guide:vitals.shield*4.9@Dungeon Warlord}} |
| 8 | {{guide:vitals.hull*1.6@Dungeon Warlord}} + {{guide:vitals.shield*1.6@Dungeon Warlord}} | {{guide:vitals.hull*2.4@Dungeon Warlord}} + {{guide:vitals.shield*2.4@Dungeon Warlord}} | {{guide:vitals.hull*4@Dungeon Warlord}} + {{guide:vitals.shield*4@Dungeon Warlord}} | {{guide:vitals.hull*5.6@Dungeon Warlord}} + {{guide:vitals.shield*5.6@Dungeon Warlord}} |
| 9 | {{guide:vitals.hull*1.8@Dungeon Warlord}} + {{guide:vitals.shield*1.8@Dungeon Warlord}} | {{guide:vitals.hull*2.7@Dungeon Warlord}} + {{guide:vitals.shield*2.7@Dungeon Warlord}} | {{guide:vitals.hull*4.5@Dungeon Warlord}} + {{guide:vitals.shield*4.5@Dungeon Warlord}} | {{guide:vitals.hull*6.3@Dungeon Warlord}} + {{guide:vitals.shield*6.3@Dungeon Warlord}} |
| 10 | {{guide:vitals.hull*2@Dungeon Warlord}} + {{guide:vitals.shield*2@Dungeon Warlord}} | {{guide:vitals.hull*3@Dungeon Warlord}} + {{guide:vitals.shield*3@Dungeon Warlord}} | {{guide:vitals.hull*5@Dungeon Warlord}} + {{guide:vitals.shield*5@Dungeon Warlord}} | {{guide:vitals.hull*7@Dungeon Warlord}} + {{guide:vitals.shield*7@Dungeon Warlord}} |

<!-- dungeons-boss:end -->

### A sala trancada {#the-locked-room}

A porta da sala do Senhor da guerra fica fechada desde o momento em que a masmorra é aberta, e enquanto está fechada o Senhor da guerra não pode ser ferido: nenhum laser, foguete ou explosão o atinge, e ele não usa habilidade nenhuma. A porta se abre para sempre quando **três quartos dos Crystalys e de seus Twins** com os quais a masmorra foi feita são destruídos, arredondados para cima (a tabela dos alienígenas acima os conta para um grupo de 5,  A porta também espera pelas zonas de saque: **cada zona de saque do labirinto precisa ser capturada**, e uma zona é capturada quando a barra de retenção está cheia e a votação foi aberta (veja [Zonas de saque](#loot-zones)). A porta só se abre quando as duas condições são cumpridas. Contam os Crystalys e os Twins dos bandos do labirinto, e quem quer que os destrua. Um bando só sai quando um piloto voa para o seu trecho de corredor, então o grupo precisa achar bandos suficientes para abrir a porta. Para a porta não contam os outros alienígenas, as ondas das zonas de saque, os Goombahs que o Senhor da guerra chama nem o próprio Senhor da guerra.

A janela Masmorra do clã conta quantos deles ainda faltam destruir para abrir a sala e diz, numa etiqueta, que o Senhor da guerra não pode ser ferido, e uma mensagem avisa quando a sala é destrancada. Um bando que ainda não saiu conta por inteiro, então o grupo precisa achar os Crystalys e seus Twins no labirinto e voar para os trechos de corredor deles. **Os outros alienígenas não somem quando a porta se abre.** Eles ficam no labirinto, saem quando um piloto voa para o trecho de corredor deles e podem ser destruídos como antes, então um grupo que quiser pode destruir todos antes de enfrentar o Senhor da guerra: a contagem de alienígenas na janela vai até todos os alienígenas com que a masmorra foi feita e aparece cheia quando não sobra nenhum. Eles pagam ao cair ([o que os alienígenas pagam](#what-the-aliens-pay)), e os que ainda estão vivos quando o Senhor da guerra cai vão embora com a masmorra. No minimapa a porta é uma linha vermelha enquanto está trancada e uma verde quando está aberta. Uma masmorra nunca é uma armadilha: o limite de tempo ainda encerra uma masmorra cuja porta continua fechada, e um administrador pode destrancar a sala de uma masmorra travada. A janela conta os alienígenas que ainda faltam destruir e também as zonas de saque que ainda faltam capturar, e a dica da porta no minimapa diz o que ela espera.

### Suas habilidades {#its-abilities}

- **O anel vermelho** da Aura de roubo de vida fere todo piloto dentro dele e cura o Senhor da guerra com esse dano. A Absorção de escudo também tem um anel vermelho: ele drena os escudos dos pilotos lá dentro e carrega o do Senhor da guerra. Nos dois casos, saia do anel ou fique atrás de uma parede.
- **Os anéis âmbar** da Queda de meteoros mostram onde os meteoros vão cair um instante depois. Continue se movendo e saia do anel antes que ele caia.
- **Foco no mais procurado** marca o piloto que causou mais dano ao Senhor da guerra, com um colchete dourado na nave dele, e o Senhor da guerra dispara nele um tiro extra a cada segundo enquanto dura. A mira dele não muda: ele continua atirando no piloto mais próximo que consegue ver, então um piloto marcado que também é o mais próximo leva os dois. O tiro extra precisa de linha livre e do alcance do laser do Senhor da guerra, então uma parede ou alguma distância o salva. Não começa enquanto ninguém causou dano.
- **A Barragem de foguetes** manda um foguete teleguiado contra cada piloto que o Senhor da guerra consegue ver e, enquanto dura, manda outra rodada a cada poucos segundos. Uma parede no caminho detém um foguete. Um anel mostra qual piloto um foguete segue. Uma EMP Charge ou uma camuflagem os despista.
- **O Apoio do enxame** é o Senhor da guerra chamando seus Goombahs. Enquanto eles vivem, ele não pode ser ferido, e não atira nem usa outra habilidade. Destrua todos: o estandarte conta quantos restam. Se passar um minuto, o Senhor da guerra volta a poder ser ferido e os Goombahs que sobraram ficam e continuam lutando. Eles não contam para a sala do chefe e não pagam nada.
- **A Zona do Caos** é um anel violeta no chão, em volta do Senhor da guerra, e enquanto dura vai aonde o Senhor da guerra for. Ninguém dentro do anel pode atacar, nem com lasers nem com foguetes, mas reparos, camuflagem e voo continuam funcionando, e o Senhor da guerra e seus alienígenas atiram como sempre. O anel aparece um instante antes de fazer efeito: saia dele e fique fora, porque ele segue o Senhor da guerra. Um piloto fora do anel ainda pode atirar, até onde suas armas alcançarem.
- **A Lança fantasma** faz o Senhor da guerra sumir por um segundo. Ele volta em outro ponto da sala dele com três ilusões de si mesmo. Enquanto uma ilusão vive, ela atira no piloto mais próximo que consegue ver com metade da salva do Senhor da guerra e cura a cada segundo o casco e o escudo do Senhor da guerra (os números estão na tabela das habilidades). As ilusões têm um casco próprio: destrua-as para parar a cura. Elas não pagam nada e vão embora com o Senhor da guerra quando ele cai. O Senhor da guerra pode ser destruído enquanto elas vivem.
- **A Rosquinha de radiação** acende três anéis de radiação ao redor do ponto onde o Senhor da guerra estava quando começou a habilidade, um após o outro a partir do Senhor da guerra para fora, com um a dois segundos entre dois anéis. Cada anel mostra suas duas bordas um instante antes de acender e depois queima todo piloto dentro dele por alguns segundos, direto do casco (a tabela das habilidades traz os tempos e a parte do casco por segundo). Um anel não se apaga quando o seguinte acende: dois anéis, e nas fases mais altas os três, podem queimar ao mesmo tempo. O buraco ao redor do Senhor da guerra, o chão entre os anéis e o chão depois do último são seguros: fique neles e saia de um anel antes que ele acenda. Uma parede não detém a radiação e uma camuflagem não salva o piloto dela; a Tecnologia de radiação reduz a dose.

<!-- dungeons-abilities:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Habilidade | Preparação | Duração | Recarga | Raio do anel (unidades) | O Senhor da guerra recupera, no máximo |
| :--- | ---: | :--- | ---: | ---: | :--- |
| **Aura de roubo de vida** | 2 s | 15 s | 2 min | 900 | 8% do casco e do escudo |
| **Queda de meteoros** | 1,5 s | 3 salvas, com 4 s entre elas | 2 min | 546 | – |
| **Foco no mais procurado** | 1 s | 20 s | 2 min | – | – |
| **Barragem de foguetes** | 1,5 s | 45 s | 2 min | – | – |
| **Absorção de escudo** | 2 s | 15 s | 2 min | 900 | 6% do escudo |
| **Apoio do enxame** | 2 s | Até 1 min | 3 min | – | – |
| **Zona do Caos** | 2 s | 15 s | 2 min | 900 | – |
| **Lança fantasma** | 1,5 s | 1 s | 2 min | – | – |
| **Rosquinha de radiação** | 1 s | Até 10 s | 75 s | 2.150 | – |

| Habilidade | Fase 1 | Fase 2 | Fase 3 | Masmorra corrompida |
| :--- | :--- | :--- | :--- | :--- |
| **Aura de roubo de vida** | {{guide:behaviour.ability:lifesteal.drainPerSec@Dungeon Warlord}} por segundo | {{guide:behaviour.ability:lifesteal.drainPerSec*1.25@Dungeon Warlord}} por segundo | {{guide:behaviour.ability:lifesteal.drainPerSec*1.5@Dungeon Warlord}} por segundo | {{guide:behaviour.ability:lifesteal.drainPerSec*1.75@Dungeon Warlord}} por segundo |
| **Queda de meteoros** | 6 meteoros por salva, {{guide:behaviour.ability:meteor.damage@Dungeon Warlord}} cada | 8 meteoros por salva, {{guide:behaviour.ability:meteor.damage*1.25@Dungeon Warlord}} cada | 10 meteoros por salva, {{guide:behaviour.ability:meteor.damage*1.5@Dungeon Warlord}} cada | 12 meteoros por salva, {{guide:behaviour.ability:meteor.damage*1.75@Dungeon Warlord}} cada |
| **Foco no mais procurado** | {{guide:vitals.dps*1.3125~1.6875@Dungeon Warlord}} por tiro extra no piloto que mais causou dano, um a cada 1 s | {{guide:vitals.dps*1.96875~2.53125@Dungeon Warlord}} por tiro extra no piloto que mais causou dano, um a cada 1 s | {{guide:vitals.dps*2.625~3.375@Dungeon Warlord}} por tiro extra no piloto que mais causou dano, um a cada 1 s | {{guide:vitals.dps*3.675~4.725@Dungeon Warlord}} por tiro extra no piloto que mais causou dano, um a cada 1 s |
| **Barragem de foguetes** | {{guide:behaviour.ability:barrage.damageMin@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage@Dungeon Warlord}} por foguete em cada piloto, um a cada 15 s | {{guide:behaviour.ability:barrage.damageMin*1.25@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.25@Dungeon Warlord}} por foguete em cada piloto, um a cada 15 s | {{guide:behaviour.ability:barrage.damageMin*1.5@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.5@Dungeon Warlord}} por foguete em cada piloto, um a cada 15 s | {{guide:behaviour.ability:barrage.damageMin*1.75@Dungeon Warlord}}–{{guide:behaviour.ability:barrage.damage*1.75@Dungeon Warlord}} por foguete em cada piloto, um a cada 15 s |
| **Absorção de escudo** | {{guide:behaviour.ability:absorb.drainPerSec@Dungeon Warlord}} de escudo por segundo | {{guide:behaviour.ability:absorb.drainPerSec*1.25@Dungeon Warlord}} de escudo por segundo | {{guide:behaviour.ability:absorb.drainPerSec*1.5@Dungeon Warlord}} de escudo por segundo | {{guide:behaviour.ability:absorb.drainPerSec*1.75@Dungeon Warlord}} de escudo por segundo |
| **Apoio do enxame** | 12 Goombahs | 18 Goombahs | 24 Goombahs | 30 Goombahs |
| **Zona do Caos** | Pilotos dentro do anel não podem atacar | Pilotos dentro do anel não podem atacar | Pilotos dentro do anel não podem atacar | Pilotos dentro do anel não podem atacar |
| **Lança fantasma** | 3 ilusões; cada uma dispara 50% da salva do Senhor da guerra e, enquanto vive, cura o Senhor da guerra em 50.000 de casco e 50.000 de escudo por segundo | 3 ilusões; cada uma dispara 50% da salva do Senhor da guerra e, enquanto vive, cura o Senhor da guerra em 50.000 de casco e 50.000 de escudo por segundo | 3 ilusões; cada uma dispara 50% da salva do Senhor da guerra e, enquanto vive, cura o Senhor da guerra em 50.000 de casco e 50.000 de escudo por segundo | 3 ilusões; cada uma dispara 50% da salva do Senhor da guerra e, enquanto vive, cura o Senhor da guerra em 50.000 de casco e 50.000 de escudo por segundo |
| **Rosquinha de radiação** | 3 anéis, acesos um após o outro; cada um queima por 2 s e tira 8% do casco de um piloto por segundo | 3 anéis, acesos um após o outro; cada um queima por 3 s e tira 8% do casco de um piloto por segundo | 3 anéis, acesos um após o outro; cada um queima por 4,5 s e tira 8% do casco de um piloto por segundo | 3 anéis, acesos um após o outro; cada um queima por 6 s e tira 8% do casco de um piloto por segundo |

<!-- dungeons-abilities:end -->

### As suas três etapas {#its-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

O Warlord tem três etapas ([como funcionam](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)); cada uma acontece uma vez.

- **Abaixo de dois terços**: O intervalo entre as habilidades cai para 4 s e as esperas delas para ×0,75.
- **Abaixo de um terço**: O intervalo cai para 2 s, as esperas para ×0,5 e o dano sobe para ×1,25; ele lança uma salva de Meteor grátis, e o Swarm dele nunca volta mais rápido que a cada 120 s.
- **Uma pausa em cada etapa.** Quando uma etapa começa, o Warlord não pode ser ferido por 3 s.

<!-- mob-ladder:end -->

## Zonas de saque {#loot-zones}

Um anel no chão do labirinto marca cada zona de saque assim que o grupo a encontra. Fique um instante dentro dele e a zona desperta, e uma onda de alienígenas vai até ela. Então o grupo tem de **segurar** a zona: manter um piloto dentro até a barra encher. Quanto mais pilotos no anel, mais rápido a barra enche: um número ao lado da barra diz quantas vezes mais rápido, e a tabela abaixo dá os tempos. Alienígenas suficientes no anel param a barra (a lista abaixo diz quantos), e ela recua enquanto ninguém está dentro, então limpe a onda primeiro. Quando a zona abre, o grupo vê três cartas diferentes e **vota** em uma. Uma zona abre uma vez só, e a onda dela não volta. A votação é uma pequena janela própria no lado direito da tela, com uma linha para cada recompensa: a imagem, o nome, quantas você recebe e quantos votos ela tem. Aponte para uma linha para ler o que é e quem a recebe, e clique numa linha para votar nela (clique em outra linha para mudar o seu voto). A janela abre sozinha a cada votação e não cobre a luta, então você pode continuar voando enquanto o grupo escolhe. Arraste-a para onde quiser ou feche-a com a luz vermelha; o botão **Escolher** da janela Masmorra do clã a abre de novo. O seu voto continua valendo, e o relógio continua correndo, enquanto a janela está fechada.

<!-- dungeons-zones:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Zonas de saque**: 6 em cada labirinto
- **Raio**: 450 unidades
- **Despertar**: Fique dentro do anel por 2 s
- **Manter**: Mantenha um piloto dentro por 30 s. A barra para enquanto houver 3 ou mais alienígenas no anel e recua enquanto não houver ninguém
- **Escolher**: O grupo tem 45 s para votar. A votação termina mais cedo se todos os pilotos presentes votaram ou se uma carta tem mais da metade dos votos

Mais pilotos no anel mantêm a zona mais rápido. Quanto tempo leva para manter uma zona:

| Pilotos no anel | Tempo para manter a zona |
| :--- | ---: |
| 1 | 30 s |
| 2 | 20 s |
| 3 | 15 s |
| 4 | 12 s |
| 5 ou mais | 10 s |

<!-- dungeons-zones:end -->

### Boosters

Nas fases 2 e 3 o grupo ganha boosters destruindo os alienígenas da masmorra. Um booster cai a cada décimo deles: quando um décimo dos alienígenas é destruído, depois dois décimos, e assim por diante até todos, dez quedas no total. Conta cada alienígena com que a masmorra foi feita, não importa quem o destrua (é a contagem de alienígenas destruídos da janela Masmorra do clã); as ondas das zonas de saque e os alienígenas que o Senhor da guerra chama não contam, então uma zona não traz booster nenhum. A cada queda cada piloto ganha uma janela de meio minuto para escolher um booster temporário para si entre três que o jogo sorteia de cinco: **Dano** (seus lasers batem mais forte), **Pontos de vida** (sua nave aguenta mais casco), **Escudo** (seu escudo aguenta mais), **Velocidade** (sua nave voa mais rápido) e **Recarga do escudo** (seu escudo recarrega mais rápido). Aperte uma carta para escolhê-la. Se você não responder a tempo, o jogo escolhe Pontos de vida por você, ou o primeiro dos três se Pontos de vida não estiver entre eles. Uma escolha vale 3% na fase 3 e 1,5% na fase 2, então dez escolhas somam no máximo trinta por cento na fase 3 e quinze por cento na fase 2, sejam de que tipo forem. A fase 1 não tem boosters. Os três boosters são as linhas de uma pequena janela própria, como a votação de recompensa: ela abre sozinha a cada queda no lado direito da tela, e o meio minuto é o seu relógio. Aponte para uma linha para ler o que o tipo faz e quanto dele você já tem. Arraste a janela, feche-a com a luz vermelha ou abra-a de novo com o botão **Escolher** da janela Masmorra do clã.

A décima queda vem com o último alienígena. Um grupo que destrói todos os alienígenas antes de lutar contra o Senhor da guerra ganha as dez quedas; um grupo que abre a sala do Senhor da guerra e segue em frente ganha as quedas dos alienígenas que destruiu até ali, e os que sobram ficam e ainda podem ser destruídos. Depois que a luta contra o Senhor da guerra começou, nenhum booster cai mais.

Um booster dura até a masmorra ser concluída. Se você sai da masmorra, ou é destruído, perde seus boosters, e os recebe de volta quando voa para dentro de novo. Uma etiqueta sob a janela Masmorra do clã lista o que você tem.

### As cartas {#the-cards}

As cartas são sorteadas uma a uma do conjunto abaixo. A chance é a de uma carta em um sorteio. Toda carta vai para todo piloto que é pago, as de equipamento também: uma carta com muitas cópias dá a cada um todas essas cópias, e uma carta de equipamento dá a cada um uma peça própria, forjada para ele. Um piloto que não é pago também não recebe carta, e uma zona aberta em uma masmorra que fracassa não paga nada.

<!-- dungeons-cards:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Carta | Fase 1 | Fase 2 | Fase 3 | Masmorra corrompida | Chance | Vai para |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thulium | 4.000 | 6.000 | 10.000 | 10.000 | 23,9% | Todo piloto pago |
| Velkonite Reinforced Plate | 10 | 15 | 25 | 25 | 13,65% | Todo piloto pago |
| Velkonite | 200 | 300 | 500 | 500 | 13,65% | Todo piloto pago |
| Orvium | 200 | 300 | 500 | 500 | 13,65% | Todo piloto pago |
| Ultra Core | 5.000 | 7.500 | 12.500 | 12.500 | 11,4% | Todo piloto pago |
| Experimental Fusion Core | 3.000 | 4.500 | 7.500 | 7.500 | 9,1% | Todo piloto pago |
| Dark Matter | 10 | 16 | 24 | 24 | 9,1% | Todo piloto pago |
| Dark Matter Plate | 4 | 6 | 8 | 8 | 4,55% | Todo piloto pago |
| Starfire-III | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Helios Beam | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Engine III | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Adaptive Core III | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Heavy Shield Core | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Momentum Thruster IV | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Impulse Thruster IV | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Hull Plating II | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Hull Plating III | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Damage Amp IV | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Crit Amp IV | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Penetration Amp IV | – | – | 1 | 1 | 0,07% | Todo piloto pago |
| Capacity Shield Cell IV | – | – | 1 | 1 | 0,08% | Todo piloto pago |
| Absorption Shield Cell IV | – | – | 1 | 1 | 0,08% | Todo piloto pago |

- **Equipamento**: As cartas com uma só cópia são equipamento: juntas, 1% das cartas

<!-- dungeons-cards:end -->

As cartas com uma única cópia são **equipamento**, e só uma masmorra de fase 3 pode oferecê-las. Uma peça de equipamento é forjada para cada piloto pago na hora do pagamento: cada um sorteia o seu [grau de encantamento](/wiki/06-Items/Overview.md#item-enchants) com as mesmas chances de uma peça que você constrói na Montagem, então a maioria sai Padrão, e um grau mais alto, até Ascendente, com bônus, é um achado raro. Cada peça também sorteia a sua [integridade](/wiki/06-Items/Forge.md#integrity-and-fractures), como uma peça fabricada.

## Pagamento {#pay}

Quando o Senhor da guerra cai, todo piloto que mereceu é pago, uma vez por partida. As cartas escolhidas pelo grupo vêm além do pagamento da fase. Não há multiplicador de mundo: o pagamento é o mesmo em todos os mundos.

As **Orvium Reinforced Plates** e as **Echo Shards** e **Lattice Shards** da Forja não são uma carta da votação. Elas fazem parte do pagamento da fase, e cada piloto pago as recebe uma vez pela conclusão. As **Heartshards** são pagas de outro modo: a linha abaixo da tabela explica como. Os itens que a conclusão paga não são vendáveis: você não pode [vendê-los no Leilão](/wiki/03-Mechanics/Auction.md#marketable-items).

<!-- dungeons-pay:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Fase | Honra | Experiência | Créditos | Thulium | Munição x4 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | Pontos de ranking PvE |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Fase 1** | 25.000 | 600.000 | 5.000.000 | 8.000 | 4.000 | 5 | 24 | 10 | 850 |
| **Fase 2** | 50.000 | 1.500.000 | 10.000.000 | 18.000 | 9.000 | 10 | 16 | 12 | 2.000 |
| **Fase 3** | 100.000 | 2.400.000 | 17.500.000 | 30.000 | 15.000 | 15 | 16 | 14 | 3.400 |
| **Masmorra corrompida** | 200.000 | 3.300.000 | 25.000.000 | 42.000 | 21.000 | 20 | 16 | 16 | 5.300 |

- **Heartshards**: 1 na primeira conclusão paga de cada etapa na temporada, e 5% de chance de mais um a cada conclusão paga.

<!-- dungeons-pay:end -->

### Quem é pago {#who-is-paid}

Estas regras decidem quem é pago **pela conclusão**. Uma partida é jogada por inteiro mesmo quando não paga nada, e a tela de resultado diz por quê. A entrada nunca é recusada porque você já foi pago por uma fase: a conclusão em si simplesmente não paga, e os alienígenas que você feriu continuam pagando ([o que os alienígenas pagam](#what-the-aliens-pay)). Os alienígenas leem as mesmas regras, destruição por destruição, menos a parte na luta e os dois limites.

<!-- dungeons-rules:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

- **Um dia**: Uma fase paga um piloto uma vez por dia UTC: o dia em que o Senhor da guerra cai
- **Uma semana**: Um piloto recebe por no máximo 14 fases concluídas por semana UTC, de segunda a domingo
- **Dentro**: Pelo menos 2 min no total
- **Parte na luta**: Pelo menos uma destas: causou 0,1% do casco e do escudo do Senhor da guerra; destruiu 10 alienígenas da masmorra; curou outros pilotos em 50.000 durante a luta contra o Senhor da guerra

<!-- dungeons-rules:end -->

### Quanto valem um dia e uma semana {#what-a-day-and-a-week-are-worth}

O que um piloto pode receber pelas conclusões em um dia e na melhor semana que os limites permitem (o pagamento dos alienígenas vem além disso). A última coluna é o que o pagamento soma aos seus [pontos PvE](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points).

<!-- dungeons-totals:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Pagamento por piloto | Honra | Experiência | Créditos | Thulium | Munição x4 | Orvium Reinforced Plates | Echo Shards | Lattice Shards | Pontos de ranking PvE |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Um dia, cada fase uma vez | 375.000 | 7.800.000 | 57.500.000 | 98.000 | 49.000 | 50 | 72 | 52 | 11.550 |
| A melhor semana: 7 × Masmorra corrompida e 7 × Fase 3 | 2.100.000 | 39.900.000 | 297.500.000 | 504.000 | 252.000 | 245 | 224 | 210 | 60.900 |

A experiência e a honra de uma fase concluída e paga contam para os seus pontos de ranking PvE: um ponto a cada 1.000 de experiência e um a cada 100 de honra.

<!-- dungeons-totals:end -->

### O que os alienígenas pagam {#what-the-aliens-pay}

Cada alienígena de uma masmorra paga ao cair e solta saque, como o alienígena do jogo em que é baseado: um Dungeon Goombah como um [Goombah](/wiki/04-Aliens/Goombah.md), um Dungeon Crystalys e seu Twin como um [Crystalys](/wiki/04-Aliens/Crystalys.md), um Dungeon Pirate como o Pirate Boss do [Enxame Pirate](/wiki/05-Swarms/Pirate-Swarm.md). O que uma destruição paga e solta é o do original **vezes a proporção entre o casco e o escudo dos dois juntos**: um alienígena tão resistente quanto o original paga o que o original paga, um duas vezes mais resistente paga o dobro e solta o dobro de cada item, e assim por diante. A seção de cada tipo de alienígena em [Os alienígenas](#the-aliens) traz a proporção e o pagamento de uma destruição em cada fase.

- **Quem é pago.** Os pilotos que feriram o alienígena, conforme o dano que causaram, como nos alienígenas dos enxames: um piloto ou grupo que só o raspou não recebe nada, um grupo é pago como um só, e dentro de um grupo os membros que estão perto dos destroços e atiraram há pouco dividem por nível o que é pago. Um piloto que não causou dano ao alienígena não recebe nada por ele, por mais perto que tenha voado, e um alienígena que nenhum piloto feriu não paga ninguém. Quem saiu ou não ficou dentro por tempo suficiente não recebe nada pelos alienígenas, e os outros ficam com a parte dele. Quem já foi pago hoje pela fase ou já teve todas as conclusões pagas da semana é pago também pelos alienígenas, pela taxa do original (veja **Os limites**), e isso nunca tira nada dos pilotos que as regras acima pagam. Uma destruição não pede a parte na luta: ter ferido o alienígena é a parte. Se o membro de um grupo que mais causou dano foi destruído ou não está mais no mapa, os membros que estão perto dos destroços e atiraram há pouco dividem o pagamento sem ele.
- **O que é pago.** Créditos, Thulium, experiência e honra, uma vez por destruição. O pagamento é o que o original paga em Alpha, em todos os mundos: uma masmorra não tem multiplicador de mundo. Seus boosters, a formação e os bônus do seu clã valem como em qualquer destruição, e a experiência conta para seus [pontos PvE](/wiki/03-Mechanics/Ranks.md#how-you-earn-pve-points) como a da conclusão.
- **O saque.** É sorteado com as chances do original, exceto o Echo Shard, que tem o dobro da chance e cai de dois em dois, e depois cada quantidade é multiplicada pela proporção (uma fração de unidade é uma chance de mais uma). Cai como uma caixa nos destroços, primeiro para o piloto que mais causou dano e seu clã, depois para qualquer um no mapa, e então some. Se o [grupo](/wiki/03-Mechanics/Groups.md) do piloto que mais causou dano tiver dois ou mais pilotos que [ganharam uma parte](/wiki/03-Mechanics/Cargo.md#personal-crates) e podem recebê-la, o saque é dividido igualmente em [caixas pessoais](/wiki/03-Mechanics/Cargo.md#personal-crates), uma para cada um, primeiro só do seu piloto e depois de qualquer um no mapa. Um membro do grupo que não ganhou parte ou não está lá dentro há tempo suficiente não recebe caixa, nem um piloto retido pelo limite diário ou semanal quando um piloto pago pelas regras acima também feriu o alienígena (veja **Os limites**). Os outros grupos e os pilotos que voam sozinhos são pagos pela sua parte e não recebem caixa desse saque. O mapa comporta só um certo número de caixas por vez, então pegue-as pelo caminho, e o que ficar no mapa quando a masmorra fechar vai embora com ela. Ao contrário dos itens da conclusão, são drops comuns de alienígena: podem ser [vendidos no Leilão](/wiki/03-Mechanics/Auction.md#marketable-items) quando o item é vendável.
- **O que não paga.** O Senhor da guerra não paga destruição, só a conclusão. Os Goombahs que ele chama não pagam nada, porque o chamado volta enquanto a luta durar. Para as [missões](/wiki/03-Mechanics/Quests.md#where-it-counts) elas contam do mesmo jeito, como qualquer Dungeon Goombah.
- **Não é uma destruição do jogo.** Uma destruição numa masmorra não conta para conquistas, contadores de destruições, pontos de reset, os pontos PvE de uma destruição, drones nem P.E.T.s. Para as missões ela só conta em dois casos ([Onde conta](/wiki/03-Mechanics/Quests.md#where-it-counts)): para uma etapa que pede os alienígenas próprios da masmorra, como Dungeon Goombahs, e para uma etapa de abate que não indica nenhum setor, em que um Dungeon Goombah conta como um Goombah e um Dungeon Crystalys ou seu Twin como um Crystalys.
- **Os limites.** Os limites do dia e da semana acima seguram **a conclusão** e a taxa própria da masmorra para os seus alienígenas, mas não o pagamento dos alienígenas. Um piloto que já foi pago hoje pela fase, ou que já teve todas as conclusões pagas da semana, continua sendo pago por cada alienígena que fere pelo que o original paga: sem a proporção entre casco e escudo (o Twin e os alienígenas das fases seguintes são mais resistentes que os originais, então pagam a esse piloto menos do que aos outros), sem bônus de Echo Shard e sem multiplicador de mundo, como para todos aqui. A parte dele é a sua fatia de todo o dano causado por ele e pelos pilotos que as regras acima pagam: um quinto do dano é um quinto do que o original paga e, como em toda parte, uma fatia abaixo de um vigésimo não é nada. Ela é paga além do que os outros pilotos recebem, cuja parte não muda. Quando só esses pilotos feriram o alienígena, eles dividem todo o seu pagamento conforme o dano, e o saque é deixado como o de qualquer alienígena aqui: a caixa do piloto que mais causou dano ou, dentro do seu grupo, uma caixa pessoal para cada piloto que [ganhou uma parte](/wiki/03-Mechanics/Cargo.md#personal-crates); quando um piloto que as regras acima pagam também o feriu, o saque é dele e o deles é só o pagamento. Uma masmorra que não é concluída paga as suas destruições como acima, e nada pela conclusão.

## A recompensa do banco do clã {#clan-bank-reward}

O banco do clã também é pago, em créditos e não em Thulium, na primeira vez que o clã conclui uma fase em uma temporada. O clã precisa ser antigo o bastante, e pilotos suficientes dessa partida precisam ser pagos. O banco é pago uma vez por fase em uma temporada.

<!-- dungeons-clan:begin -->
<!-- Generated from server/Resources/Dungeons.json (and DungeonMazes.json, client/locales/<language>/dungeon.toml) by scripts/dungeons-wiki.sh: don't edit by hand. -->

| Fase | Créditos para o banco do clã |
| :--- | ---: |
| **Fase 1** | 10.000.000 |
| **Fase 2** | 20.000.000 |
| **Fase 3** | 30.000.000 |
| **Masmorra corrompida** | 40.000.000 |

- **Idade do clã**: Pelo menos 3 d
- **Pilotos pagos**: Pelo menos 3 na masmorra

<!-- dungeons-clan:end -->

## Dicas {#tips}

- Elimine a onda de uma zona antes de tentar segurá-la, e lute dentro do anel se os alienígenas entrarem.
- Leve o grupo todo a uma zona: quanto mais pilotos no anel, mais rápido ela é segurada.
- Procure os Crystalys e seus Twins no labirinto e capture cada zona de saque: a porta do Senhor da guerra se abre quando três quartos deles estão mortos e cada zona foi capturada, e não antes. Os outros alienígenas podem esperar, ou ser destruídos também.
- Use as paredes: os lasers não as atravessam, os anéis vermelhos das auras do Senhor da guerra param nelas, e uma parede detém também os foguetes dele.
- Guarde uma EMP Charge para a Barragem de foguetes.
- Quando o Senhor da guerra chamar seus Goombahs, destrua-os primeiro: ele não pode ser ferido até eles sumirem. Na Zona do Caos, saia do anel antes de atirar.
- Fique de olho no relógio da janela Masmorra do clã. Quando o tempo acaba, a masmorra fracassa e a conclusão não paga nada.
