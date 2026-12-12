<!-- wiki-i18n source: ed99d1dbe4a69ab2 -->
<!-- wiki-i18n title: Ranked -->
# Ranked: a fila competitiva {#ranked-the-competitive-queue}

O **Competitivo** é a fila classificatória da [Arena](/wiki/03-Mechanics/Arena.md): partidas contra pilotos da sua força, uma pontuação que se move a cada partida, um rank com nome de minério e um prêmio no fim da temporada. É **a única classificação de PvP**: o antigo Hall da Fama dos pontos de abate agora é um arquivo ([A troca de classificação](#the-ranking-switch)).

**Em um minuto**

- Você precisa do **nível de piloto 8**, do jogo para computador e de um lugar onde estar: não em uma partida, não barrado da Arena. Em voo, você é tirado do voo primeiro ([Entrar durante o voo](/wiki/03-Mechanics/Arena.md#entering-from-flight)).
- Duas filas, **1v1** e **3v3**, cada uma com sua própria pontuação. Suas dez primeiras partidas de uma fila são de **classificação inicial**.
- Uma partida é **melhor de três rodadas**, uma vida por rodada. Tudo o que você tem pode ser pilotado: não há limites de equipamento.
- Uma partida move sua pontuação em no máximo 45 pontos. Nada é pago por partida: os prêmios vêm no fim de uma temporada.

## A busca {#searching}

Abra o cartão **Competitivo** na página da Arena, escolha a fila e a **região** (Europa, América do Norte ou Ásia, cada uma com o seu atraso até ela) e aperte **Procurar partida**. A busca mostra quanto você esperou e quantos pilotos procuram com você.

- **1v1** é você sozinho. **3v3** aceita você sozinho (você é colocado num time com outros pilotos que procuram) ou um **grupo de exatamente três** cujo líder aperta Procurar partida: o grupo todo entra na fila e joga como um time. As pontuações dos membros podem diferir em no máximo 600 pontos, e o grupo é procurado com a sua pontuação mais alta.
- A busca olha dentro de **75 pontos** da sua e se amplia em 25 a cada 10 segundos. Ela prefere um oponente diferente do último.
- As partidas são formadas **dentro da sua região**. Depois de 60 segundos sem uma partida, a busca também pode olhar a região mais próxima, e a **oferta** então informa o servidor e o seu atraso antes de você aceitar.
- Sua configuração é **congelada quando a busca começa**: a nave como está é a que você pilota. Para mudá-la, cancele e procure de novo.

Quando uma partida é encontrada, **aceite** em **11 segundos**. Se alguém recusar ou não responder, os outros voltam a procurar com o tempo que já tinham esperado, e quem recusou espera **30 segundos** antes de procurar de novo.

## A partida {#the-match}

As rodadas duram 3 minutos no 1v1 e 4 no 3v3; no fim do tempo, a maior parte de casco e escudo restante vence a rodada. Furtividade, camuflagem e EMP são permitidos, e no 3v3 uma **Miyuki** pode reviver um colega caído em até 30 segundos. A progressão conta: Flux, classe, copiloto, bifurcações, módulos e kit de nave valem todos. **Sair conta como derrota** (depois da janela de reconexão de 20 segundos), mesmo antes da primeira rodada. Uma partida em que todos caem é anulada e não muda nada. O resto é como em toda partida: [A partida](/wiki/03-Mechanics/Arena.md#the-match).

## Sua pontuação {#your-rating}

A pontuação é um número **Glicko-2**. Você começa em **1500** com uma incerteza alta, então as primeiras partidas a movem mais; o jogo diz **“A pontuação ainda está se ajustando.”** até que ela se ajuste.

- Uma partida muda a pontuação em **no máximo 45 pontos**, para cima ou para baixo. No 3v3, as pontuações médias dos times decidem o que era esperado, e cada membro se move pela própria incerteza. A pontuação em si não tem teto e **nunca cai abaixo de 600**.
- **Classificação inicial:** as dez primeiras partidas de uma fila mostram **“Partidas de classificação: n de 10”**. Você não tem rank até terminá-las, e não está no placar.
- **Oponentes repetidos** dentro de 24 horas contam 100%, 50%, 25% e depois 0% de uma mudança normal, então vencer o mesmo amigo várias vezes vale menos; uma partida que conta 0% não é de classificação inicial.
- Uma longa pausa aumenta a incerteza (“provisória”), mas **não tira nada** da sua pontuação.

## Os ranks {#the-ranks}

Oito níveis com nomes de minérios, cada um com três divisões de 100 pontos (o Leviathan não tem). Os nomes não são traduzidos.

| Nível | A partir da pontuação |
| :--- | ---: |
| Velkonite | 600 |
| Daraxium | 900 |
| Nyxite | 1200 |
| Cataclysite | 1500 |
| Quorvium | 1800 |
| Orvium | 2100 |
| Dark Matter | 2400 |
| Leviathan | 2700 |

A divisão 1 é a entrada de um nível e a 3 é o topo. Uma **promoção é imediata**; você cai para a divisão de baixo só quando sua pontuação fica **25 pontos abaixo** do início da sua. A aba **Placar** lista os 100 melhores de uma fila (pilotos que terminaram a classificação inicial), e a aba **Histórico** lista cada partida com a sua pontuação antes e depois. Sua posição também está no seu perfil de piloto e no resultado de toda partida classificatória.

## Temporadas e prêmios {#seasons-and-prizes}

Uma temporada classificatória é **a temporada do jogo** e termina com o [reset](/wiki/03-Mechanics/Wipe-Timeline.md). Até o primeiro reset depois da abertura da Arena, o Competitivo funciona como **pré-temporada**: suas pontuações são arquivadas e zeradas nesse reset, então a primeira temporada de verdade começa todos em 1500 com 10 partidas de classificação, e a pré-temporada não paga nada. Cerca de 20 minutos antes de um reset nenhuma nova partida classificatória começa, e as que estão rodando terminam.

No fim de uma temporada, em uma única etapa:

1. todo piloto que jogou é **arquivado** com a sua pontuação, posição e rank;
2. cada piloto que terminou a classificação inicial recebe **um prêmio, pelo melhor rank que tem em qualquer das duas filas**: créditos que crescem com o nível, um contêiner de saque a partir de Cataclysite e Quorvium e, para o Leviathan, um título. Os valores são definidos pela equipe e cada tipo tem um teto por temporada. Um piloto banido ou barrado da Arena não recebe nada;
3. cada pontuação **volta metade do caminho até 1500**, a incerteza aumenta, e um piloto que tinha terminado a classificação inicial joga **5** novas.

O que a temporada deu a você está no seu Relatório da temporada ([Temporadas e recompensas](/wiki/03-Mechanics/Seasons-and-Rewards.md#arena-seasons)). Seus equipamentos sobrevivem ao reset, sua pontuação não ([Equipamentos](/wiki/03-Mechanics/Loadouts.md#after-a-wipe)).

## A troca de classificação {#the-ranking-switch}

Com a troca ligada, **a pontuação da Arena é a única classificação de PvP.**

- **O Hall da Fama vira um arquivo.** O último placar de pontos de abate é mantido como estava, com o rótulo **Pontos PvP (arquivo)** na página de Classificações, no seu perfil e na página de Estatísticas. Os pontos não mudam mais.
- **Abates de PvP no mundo aberto não dão pontos de classificação.** Um abate ainda conta nas suas estatísticas de abates e nas conquistas, e as regras de abates repetidos continuam valendo, mas ele não acrescenta nada a nenhuma classificação.
- **A pontuação de PvP de um clã é a sua pontuação de torneios**, calculada só a partir de eventos de clã ([Clãs](/wiki/03-Mechanics/Clans.md#clan-score-from-tournaments)).
- **Veteranos.** Os pilotos do top 100 do placar arquivado de um mundo recebem o título **Veterano**, uma única vez.
- **As pontuações da Arena não partem dos antigos pontos de abate**: eles medem farm, não habilidade.

Três conquistas pertencem à Arena: **Estreia na Arena** (vencer a primeira partida), **Escalador do ranking** (vencer 10 partidas Competitivas) e **Entre os quatro melhores** (terminar entre os quatro primeiros de um torneio com mais de quatro inscritos) ([Conquistas](/wiki/03-Mechanics/Achievements.md)).
