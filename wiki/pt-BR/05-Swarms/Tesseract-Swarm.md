<!-- wiki-i18n source: a6cac910afb7b46d -->
<!-- wiki-i18n title: Enxame Tesseract -->
# Enxame Tesseract {#tesseract-swarm}

O enxame Tesseract é uma única nave-mãe enorme, o **Tesseract**, e os **Facets** que ele solta enquanto é atingido. O Tesseract vive num lugar fixo do [setor de perigo](/wiki/01-General/Danger-Sectors.md) `DS-4`, não tem arma própria e nunca sai do seu setor. Ele é feito para um grupo muito grande dos pilotos mais fortes: o casco e o escudo dele superam de longe um Crystalys, e ele se conserta sozinho assim que é deixado em paz. Os setores de perigo são setores PvP, então a luta pode atrair rivais além dos Facets.

## Resumo rápido {#at-a-glance}

<!-- tesseract-glance:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

- **Onde**: O setor de perigo `DS-4`
- **Quantos**: Um em cada mundo
- **Aparece**: Do dia 4 da temporada até o reset (Beta e Gamma: do dia 1 da temporada)
- **Líder**: Tesseract
- **Posição**: Até 2.500 unidades do ponto 25.900, 11.900 do mapa do setor
- **Regeneração**: 125.000 HP por segundo em Alpha, primeiro o casco e depois o escudo, depois de 5 s sem dano
- **Seguidores**: Até 100 × Facet, mais 20 a cada 5 s enquanto o líder é atingido
- **Chegada dos seguidores**: Só enquanto o líder foi atingido nos últimos 5 s, a até 400 unidades dele
- **Caçadores**: Cada Facet voa trechos próprios ao redor do líder, a até 3.600 unidades dele, e não persegue ninguém. Atira no piloto mais próximo que atingiu o líder quando esse piloto está ao seu alcance. Sem ninguém para atirar, continua voando ao redor do líder e vai embora 20 s depois do último acerto
- **Líder destruído**: Os seguidores vão embora 1 min depois que o líder é destruído, estejam atacando ou não
- **Volta**: {{guide:vitals.respawn@Tesseract#1;Tesseract#2;Tesseract#3}} depois que o líder é destruído, no mesmo setor
- **Chamá-lo de volta**: Escaneie-o 5 vezes para o [Guia do Viajante](/wiki/03-Mechanics/Travelers-Guide.md) (um Scanner II conta em dobro) e depois chame-o de volta pela entrada dele enquanto estiver morto. Uma chamada custa 6 Reinforced Hull Plate, 6 Velkonite Reinforced Plate, 2 Orvium Reinforced Plate, 3 Power Core, 2 Ancient Control Unit e 14 Dark Matter do seu hangar, mais 870.500 créditos e 1.741 Thulium em Alpha (2 vezes isso em Beta, 3 vezes isso em Gamma). O chefe chega 1 min após a chamada, no nível do seu mundo, e o setor não pode ser chamado de novo por 5 min. Um chefe que ninguém toca vai embora após 10 min e a chamada é devolvida. Um que foi atingido e ainda está vivo vai embora após 1 h, e a chamada não é devolvida.
- **Avisos**: Os pilotos do setor são avisados quando o líder aparece e quando é destruído. São linhas do Sistema: aparecem na aba **Sistema** do chat, com uma contagem de linhas não lidas, e não em **Global** nem em **Local**. O registro de baixas nomeia o piloto a quem o abate é creditado.

<!-- tesseract-glance:end -->

## Os membros {#the-members}

- **Tesseract**: uma nave-mãe em forma de cubo, muitas vezes maior que um Crystalys, de ferro forjado escuro com veios de brasa incandescentes e com o nome acima dela. Uma baía na parede frontal se abre enquanto ele é atingido, e um cubo luminoso gira dentro de uma gaiola no teto. É passivo: ele flutua devagar dentro da sua área enquanto ninguém o fere, e assim que um piloto o acerta, para e mantém a posição. Não dispara nada e não persegue ninguém; a defesa dele é o tamanho, o conserto e os Facets que solta.
- **Facet**: uma nave pequena e rápida do mesmo ferro escuro, com bordas incandescentes, uma lente acesa no nariz e duas placas de asa flutuantes. Só existe enquanto o Tesseract é atingido. Não persegue ninguém: fica junto do Tesseract, voa trechos curtos próprios para lugares aleatórios ao redor dele e atira no piloto mais próximo que atingiu o Tesseract assim que um estiver ao seu alcance. Vai embora quando o Tesseract é deixado em paz. É mais rápido do que qualquer nave, então fugir do enxame não adianta, mas um piloto que fica longe do Tesseract nunca é alvejado.

## Como a luta transcorre {#how-the-fight-goes}

- **Leve um grupo muito grande e ataquem juntos.** O casco e o escudo do Tesseract são uma reserva de milhões de pontos, então a luta demora mesmo para um grupo grande de naves fortes, e o pagamento é dividido pelo dano: cada piloto presente conta.
- **Nunca o deixe em paz.** Se ninguém o fere pelo tempo da lista *Resumo rápido*, ele conserta o casco e depois o escudo nessa velocidade, então uma pausa de poucos segundos pode desfazer um longo minuto de trabalho. Um Tesseract totalmente consertado esquece quem o feriu: o pagamento e o saque seguem o dano da luta que o destrói.
- **Cada acerto chama os Facets.** Enquanto o Tesseract é atingido, um grupo de Facets chega perto dele a cada poucos segundos, até o limite da lista *Resumo rápido*. Se ninguém o atinge, nenhum vem, e os que já estão lá esperam e vão embora.
- **Os Facets voam ao redor do Tesseract e atiram em quem estiver ao alcance.** Não vão atrás de quem causa mais dano nem de um piloto só: cada Facet voa trechos curtos próprios para lugares aleatórios de um anel largo em volta do Tesseract, em todas as direções, e assim que um piloto que atingiu o Tesseract está ao seu alcance, atira no mais próximo deles. Um grupo que fica junto está ao alcance de menos Facets por vez e divide o fogo deles, ao contrário de um grupo espalhado ao redor do Tesseract. Um Facet tem pouco casco e escudo, e abater um paga o que paga um [Phantasm](/wiki/04-Aliens/Phantasm.md), mas tira uma salva dos pilotos perto dele. Um piloto que não atingiu o Tesseract não é o alvo deles.
- **Quem fica longe o bastante é deixado em paz.** Os Facets nunca se afastam do Tesseract além da distância da lista *Resumo rápido*; um piloto que fica além dessa distância e do alcance do laser de um Facet não é alvejado, por mais dano que tenha causado. Um Facet sem ninguém para atirar continua voando ao redor do Tesseract e vai embora quando o Tesseract é deixado em paz.
- **Beta e Gamma são mais duros.** Os enxames desses mundos são mais fortes ([Mundos](/wiki/05-Swarms/Swarms.md#the-worlds)), e também o conserto do Tesseract e a salva de cada Facet.
- **Os setores de perigo são PvP.** Um rival pode atacar o grupo no meio da luta. Não há nenhuma caixa nos destroços para ele esperar: o saque fica em [caixas privadas](/wiki/03-Mechanics/Cargo.md#private-boxes), uma para cada piloto de um lado pago que ganhou uma parte, que só esse piloto pode ver e pegar. Não vá sozinho.
- **O Tesseract volta** depois do tempo da lista *Resumo rápido*, com força total, no seu lugar.

## As três etapas do líder {#the-leaders-three-steps}

<!-- mob-ladder:begin -->
<!-- Generated from server/Resources/MobAbilities.json (and the client's locales/<language>/mobs.toml) by scripts/mob-abilities-wiki.sh: don't edit by hand. -->

A luta tem três etapas ([como funcionam](/wiki/03-Mechanics/Special-Abilities.md#the-bosses-three-steps)); cada uma acontece uma vez, e recomeçam depois que ele se repara por completo.

- **Abaixo de dois terços**: Chegam de uma vez mais 20 Facets, acima do número habitual.

<!-- mob-ladder:end -->

## Recompensas e saque {#rewards-and-drops}

O Tesseract paga pela luta que ele é: tanto quanto muitos Crystalys juntos, e mais, pelo dano que aguenta, do que um Crystalys, o alienígena mais bem pago. O pagamento é dividido pelo dano entre os pilotos que lutaram contra ele ([como o abate de um chefe paga](/wiki/05-Swarms/Swarms.md#how-a-boss-kill-pays)). Não há caixa para o piloto que mais causa dano. Cada piloto de um lado pago que ganhou uma parte recebe a sua própria [caixa privada](/wiki/03-Mechanics/Cargo.md#private-boxes), que só ele vê e pode pegar, por 10 minutos, com Reinforced Hull Plates, Velkonite e Orvium Reinforced Plates, Power Cores, Ancient Control Units e Dark Matter. Ela é sorteada para a parte dele no dano, como o saque de um [Clan Warden](/wiki/03-Mechanics/Clans.md#warden-pay-and-loot): quem causou um quinto do dano recebe cerca de um quinto das quantidades da tabela, e num grupo os pilotos que [ganharam uma parte](/wiki/03-Mechanics/Cargo.md#personal-crates) dividem igualmente a parte do grupo. A Dark Matter tem um limite por piloto: de um abate ele recebe 5 no máximo, por maior que seja a sua parte (num grupo a parte de cada piloto é separada primeiro, e o limite é o de cada um), e o que passa do limite se perde, não é dado aos outros. Um Facet paga o que paga um [Phantasm](/wiki/04-Aliens/Phantasm.md) em Créditos, Thulium, XP e Honra, e o abate dele conta como abate (nas suas estatísticas, para as conquistas e para a experiência dos seus drones e P.E.T.s), mas não larga nada e não soma pontos PvE.

## Os números {#the-numbers}

Os números das naves do enxame nos três mundos ([Mundos](/wiki/05-Swarms/Swarms.md#the-worlds)).

<!-- tesseract-members:begin -->
<!-- Generated from server/Resources/Swarms.json (and Rockets.json, Values/ranking-config.json, Data/Seeds/items.json) by scripts/swarms-wiki.sh: don't edit by hand. -->

### Tesseract

Base: Crystalys, com 1.250% do casco; não tem arma, e o escudo e a velocidade são próprios.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Casco | {{guide:vitals.hull@Tesseract#1}} | {{guide:vitals.hull@Tesseract#2}} | {{guide:vitals.hull@Tesseract#3}} |
| Escudo | {{guide:vitals.shield@Tesseract#1}} | {{guide:vitals.shield@Tesseract#2}} | {{guide:vitals.shield@Tesseract#3}} |
| Dano dos lasers (uma salva por segundo) | nenhum | nenhum | nenhum |
| Velocidade | {{guide:vitals.speed@Tesseract#1}} | {{guide:vitals.speed@Tesseract#2}} | {{guide:vitals.speed@Tesseract#3}} |
| Alcance dos lasers | – | – | – |
| Raio de agressão | só quando atacado | só quando atacado | só quando atacado |
| Conserta, por segundo, depois de 5 s sem dano (primeiro o casco, depois o escudo) | 125.000 | 187.500 | 250.000 |
| Créditos | {{guide:spoils.pay.credits@Tesseract#1}} | {{guide:spoils.pay.credits@Tesseract#2}} | {{guide:spoils.pay.credits@Tesseract#3}} |
| Thulium | {{guide:spoils.pay.thulium@Tesseract#1}} | {{guide:spoils.pay.thulium@Tesseract#2}} | {{guide:spoils.pay.thulium@Tesseract#3}} |
| Experiência (XP) | {{guide:spoils.pay.experience@Tesseract#1}} | {{guide:spoils.pay.experience@Tesseract#2}} | {{guide:spoils.pay.experience@Tesseract#3}} |
| Honra | {{guide:spoils.pay.honor@Tesseract#1}} | {{guide:spoils.pay.honor@Tesseract#2}} | {{guide:spoils.pay.honor@Tesseract#3}} |
| Pontos PvE por abate | 42 | 42 | 42 |

**Saque para cada piloto de um lado pago que ganhou uma parte**: uma caixa para cada um, só para ele, com a parte dele destas quantidades.

| Item |
| :--- |
| {{guide:spoils.box@Tesseract#1;Tesseract#2;Tesseract#3}} |

### Facet

Base: Seeker, com 2.500% do casco e 556% do dano dos lasers; o escudo, a velocidade e o alcance são próprios.

| | Alpha | Beta | Gamma |
| :--- | ---: | ---: | ---: |
| Casco | {{guide:vitals.hull@Facet#1}} | {{guide:vitals.hull@Facet#2}} | {{guide:vitals.hull@Facet#3}} |
| Escudo | {{guide:vitals.shield@Facet#1}} | {{guide:vitals.shield@Facet#2}} | {{guide:vitals.shield@Facet#3}} |
| Dano dos lasers (uma salva por segundo) | {{guide:vitals.dps@Facet#1}} | {{guide:vitals.dps@Facet#2}} | {{guide:vitals.dps@Facet#3}} |
| Velocidade | {{guide:vitals.speed@Facet#1}} | {{guide:vitals.speed@Facet#2}} | {{guide:vitals.speed@Facet#3}} |
| Alcance dos lasers | 900 | 900 | 900 |
| Raio de agressão | só quando atacado | só quando atacado | só quando atacado |
| Créditos | {{guide:spoils.pay.credits@Facet#1}} | {{guide:spoils.pay.credits@Facet#2}} | {{guide:spoils.pay.credits@Facet#3}} |
| Thulium | {{guide:spoils.pay.thulium@Facet#1}} | {{guide:spoils.pay.thulium@Facet#2}} | {{guide:spoils.pay.thulium@Facet#3}} |
| Experiência (XP) | {{guide:spoils.pay.experience@Facet#1}} | {{guide:spoils.pay.experience@Facet#2}} | {{guide:spoils.pay.experience@Facet#3}} |
| Honra | {{guide:spoils.pay.honor@Facet#1}} | {{guide:spoils.pay.honor@Facet#2}} | {{guide:spoils.pay.honor@Facet#3}} |
| Pontos PvE por abate | 0 | 0 | 0 |

**Saque**: nenhum. O abate paga só os seus créditos, Thulium, XP e honra.

<!-- tesseract-members:end -->
