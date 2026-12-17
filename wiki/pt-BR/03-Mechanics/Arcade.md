<!-- wiki-i18n source: 25fb5a83c21182df -->
<!-- wiki-i18n title: Arcade -->
# O Arcade {#the-arcade}

O **Arcade** reúne os modos de jogo da [Arena](/wiki/03-Mechanics/Arena.md): partidas com regras próprias, jogadas por diversão. Um modo é feito de **dados**, uma lista de regras com um limite para cada número, de modo que a equipe pode acrescentar modos sem uma nova versão do jogo. O Arcade **nunca é classificatório e não paga nada**, toda partida é gravada ([Replays](/wiki/03-Mechanics/Replays.md)) e pode ser assistida, e ele é jogado no seu **servidor de origem**.

**Em um minuto**

- Abra o cartão **Arcade** na página da Arena. Os modos são listados por **Mais curtidos**, **Mais novos** ou **Mais jogados**; uma caixa abre um modo pelo seu **código** (de 3 a 8 letras e dígitos).
- **Jogar** ou **Entrar**: você pilota a sua própria nave, uma cópia, com a **progressão do seu piloto**, como em toda partida da Arena. Os outros pilotos têm **meio minuto** para entrar, e os bots ocupam todas as vagas restantes.
- Os modos do próprio jogo são **Deathmatch por equipes**, **Todos contra todos** e **Last Ship Flying**.
- A equipe publica os modos primeiro; a publicação por pilotos de nível 8 ou mais é um interruptor que está desligado.

## O lobby {#the-lobby}

Um modo com pilotos esperando mostra **Entrar** em vez de Jogar. A **sala de espera** lista quem está dentro, quantas vagas a partida tem e o tempo que resta. A partida começa **30 segundos** depois de a sala abrir, **na hora quando toda vaga tem um piloto**, ou quando o piloto que esperou mais tempo aperta **Começar agora**. **Sair** abre mão da sua vaga. A dificuldade dos bots (Fácil, Normal ou Difícil) e o mapa são de quem abriu. Em um modo de equipes, os pilotos ocupam por turnos uma vaga de cada time, então dois amigos jogam em lados **opostos**; você não pode escolher um lado. Sua partida abre de qualquer página da estação, e também durante o voo ([Entrar durante o voo](/wiki/03-Mechanics/Arena.md#entering-from-flight)).

Você pode **curtir** um modo (e tirar a curtida) ou **denunciá-lo** como **Não funciona**, **Nome ou texto ofensivo**, **Regras injustas** ou **Outro motivo**. Os modos do próprio jogo não podem ser curtidos nem denunciados.

## Os modos do jogo {#the-games-modes}

| Modo | Formato | Vitória |
| :--- | :--- | :--- |
| Deathmatch por equipes | 2 times de até 3 | o primeiro time a chegar a 25 abates, ou quem tiver mais aos 5 minutos |
| Todos contra todos | de 2 a 8 pilotos | o primeiro a chegar a 15 abates, ou quem tiver mais aos 5 minutos |
| Last Ship Flying | 16 pilotos, cada um sozinho | o último piloto em voo, ou a maior parte de casco e escudo aos 10 minutos |

Nos dois primeiros você volta depois de alguns segundos (3 por padrão), então a luta é por abates; eles usam a sua própria nave em um dos dois mapas pequenos. O cartão de um modo conta tudo em palavras: os limites, as vidas, os multiplicadores de casco, escudo, dano e velocidade, as naves permitidas, se **Furtividade** e **EMP** estão desligados e se uma Miyuki pode reviver um colega.

## Last Ship Flying

Dezesseis pilotos pousam na borda de um mapa grande, a **Vastidão**, e lutam até sobrar um. **Todos pilotam a mesma nave padrão**, uma Protos com um fraco Quantum Laser I e sem escudo, então a sua nave e o seu equipamento ficam para trás (a progressão do seu piloto continua valendo, menos o kit de nave). Os números abaixo são valores iniciais e podem mudar.

- **Pouso.** Cerca de 60 segundos, com as **armas travadas** até a primeira etapa do anel se fechar.
- **Contêineres.** Cerca de 120 estão espalhados pelo mapa: **Comuns**, **Raros** e **Épicos**, com itens melhores nos melhores. Voe para perto de um e **pegue-o** (ou aperte a tecla dele): cada item dentro é **equipado na hora** em uma vaga livre, ou no lugar de um item mais fraco do mesmo tipo, e a caixa diz o que mudou. O que não cabe em lugar nenhum fica na caixa.
- **Destroços e suprimentos.** Uma nave destruída deixa um **destroço** com os melhores itens equipados (até quatro). Um **lançamento de suprimentos** com itens de primeira cai a cada cerca de 75 segundos, anunciado um minuto antes.
- **O anel.** Um círculo se fecha em **cinco etapas** e queima o casco de toda nave do lado de fora, também as camufladas, de 1% a 12% do casco por segundo, subindo a cada etapa. Ele para o Drone de reparo. A tela mostra a etapa, o tempo até fechar e um aviso.
- **O fim.** O último piloto em voo vence. Aos 10 minutos vence a maior parte de casco e escudo. As colocações vão por quem ainda voa, depois pelos caídos, o último a cair primeiro. A furtividade funciona, mas o anel queima do mesmo jeito.

Nada de uma partida de Last Ship Flying chega ao seu inventário, carga, missões, pagamento ou estatísticas: uma caixa contém definições de itens, não os seus itens.

## Copas de Last Ship Flying {#last-ship-flying-cups}

Uma **copa de Last Ship Flying** é um [torneio](/wiki/03-Mechanics/Tournaments.md) que não é uma chave, e sim uma **tabela de pontos ao longo de várias partidas de Last Ship Flying** (3 por padrão, de 1 a 5). Os pilotos se inscrevem e fazem check-in sozinhos, são distribuídos em mesas de até 16 (equilibradas em força) e apertam **Pronto** para cada partida; os **bots** preenchem as outras vagas e nunca pontuam. Todos pilotam a nave padrão do modo.

- **Pontos por padrão:** 15, 12, 10, 8, 6, 4, 4, 4, 2, 2, 2 e 2 para as posições 1 a 12 e nada depois, mais **2 por abate**. Uma morte no anel não credita ninguém.
- A tabela ordena os pilotos por pontos, depois pela **melhor colocação individual**, depois por **abates**, depois pela **inscrição mais antiga**.
- Antes de cada partida seguinte as mesas são redistribuídas **pela classificação**, então os líderes se encontram. Um piloto que não estava pronto não voa nessa partida e marca 0 nela.
- Os prêmios vão pela colocação final na tabela. As mesmas regras da Arena valem para todos, e nenhuma pontuação se move.
