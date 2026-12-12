<!-- wiki-i18n source: 2aa05cb06886fabf -->
<!-- wiki-i18n title: Davidski -->
# Davidski

Davidski é um comerciante que voa. É uma nave NPC pacífica que sai uma vez por dia, em um horário que ninguém anuncia, e patrulha um [setor de perigo](/wiki/01-General/Danger-Sectors.md) por vez, tem o melhor equipamento do jogo e vende todo item que o [leilão](/wiki/03-Mechanics/Auction.md) lista, com estoque sem fim, por muitas vezes o preço da loja. Não pertence a nenhuma corporação, não aparece em nenhum ranking e nunca atira primeiro. Você compra dele no leilão e pode enfrentá-lo no espaço.

## Onde ele está {#where-he-is}

- **Uma vez por dia, sem aviso**: em cada [mundo](/wiki/03-Mechanics/Wipe-Timeline.md#worlds-alpha-beta-and-gamma) ele sai uma vez por dia UTC, em um momento entre 00:00 e 20:00 UTC que é diferente em cada mundo e em cada dia. Ninguém é avisado: nem no chat, nem no registro do jogo, nem por uma notificação. Ele voa até ser destruído ou o dia acabar.
- **Um setor de perigo por dia**: ele voa por `DS-1`, `DS-2` e `DS-3` em rodízio, um por dia, e em cada mundo a nave dele fica no mesmo setor.
- **Como encontrá-lo**: olhando. Só os pilotos no setor em que ele voa o veem: o nome dele é dourado, com uma loja na frente, e o minimapa o desenha como um ponto dourado dentro de um anel. O mapa galáctico não o mostra. Os detalhes de uma das linhas dele no leilão dizem apenas se ele está fora hoje: **Voando hoje**, **Não saiu hoje** ou **Destruído hoje**. Nunca dizem onde nem quando.
- **No fim do dia** ele sai quando ninguém o atinge há um minuto. Uma luta nunca é cortada pela meia-noite: depois de 15 minutos ele vai embora, aconteça o que acontecer. O Davidski do dia seguinte sai no momento do dia seguinte, no próximo setor.
- **Depois de um reset** a nave dele é refeita, mas o dia dele é lembrado: se estava fora e não tinha sido destruído, ele volta na hora; se tinha sido destruído, continua fora até o dia seguinte.

## A nave dele {#his-ship}

Uma **Ironclad TITANIC** pintada de dourado, no tamanho próprio da TITANIC, com o melhor de cada tipo de peça, forjado até Ascendente:

| O quê | Item |
|---|---|
| Lasers | 10 Helios Beam, cada um com um Damage Amp IV, um Crit Amp IV e um Penetration Amp IV |
| Escudos e motores | 11 Heavy Shield Core e 4 Adaptive Core, cada um com Capacity e Absorption Shield Cell IV ou Impulse e Momentum Thruster IV |
| Extras | um Repair Drone IV, uma Auto-Repair CPU e uma Base CPU II |
| Casco | 15 Hull Plating III |

Na força de Alpha ele tem **{{guide:vitals.hull@Davidski}} de casco**, **{{guide:vitals.shield@Davidski}} de escudo** (recarrega {{guide:vitals.shieldRecharge@Davidski}} por segundo após 15 segundos sem levar um tiro), {{guide:vitals.absorbance@Davidski}} de absorção, velocidade {{guide:vitals.speed@Davidski}}, alcance 945 e uma salva de **{{guide:vitals.dps@Davidski}} por segundo**. Beta tem 1,5 vez esses números e Gamma 2 vezes, como todo alienígena.

## Combatê-lo {#fighting-him}

- **Ele é pacífico.** Voa a sua rota e não ataca ninguém. Um piloto dentro de um anel seguro, ou um piloto camuflado, não é alvo para ele.
- **Ele revida.** Quem o fere vira alvo: ele voa até o primeiro dos agressores que consegue alcançar, dispara a salva e desiste dez segundos depois do último tiro que levou. Deixado em paz por um minuto e meio, ele está inteiro de novo (o escudo recarrega após 15 segundos e o casco se repara 2% por segundo a partir de 30 segundos depois do último tiro).
- **Atire nele de propósito.** Um clique duplo não abre fogo contra ele, como na nave de um piloto de corporação: selecione-o e use a tecla de ataque ou um espaço de munição.
- **Os pilotos de corporação ficam de fora**: como qualquer nave de enxame, ele não é problema deles.
- **Enquanto o Evento de Inverno durar, ele é Santa Davidski.** A nave dele é vermelha com detalhes brancos e quatro renas voam com ele. Elas não atacam ninguém até que ele ou uma delas seja atingida; então as quatro vão atrás do piloto que atirou primeiro. Não pagam nada e não soltam nada, e o pagamento e os limites do próprio Davidski não mudam. Um piloto sozinho não consegue vencer essa luta: leve uma tripulação.

### Destruído {#destroyed}

Ele paga como um chefe, pelo dano que cada piloto causou (uma parcela abaixo de 5% do dano não rende nada, como em qualquer chefe de enxame) e deixa uma [caixa de carga](/wiki/03-Mechanics/Cargo.md) para o piloto que mais causou dano:

| | Alpha | Beta | Gamma |
|---|---:|---:|---:|
| Créditos | {{guide:spoils.pay.credits@Davidski}} | {{guide:spoils.pay.credits*2@Davidski}} | {{guide:spoils.pay.credits*3@Davidski}} |
| Thulium | {{guide:spoils.pay.thulium@Davidski}} | {{guide:spoils.pay.thulium*2@Davidski}} | {{guide:spoils.pay.thulium*3@Davidski}} |
| Experiência | {{guide:spoils.pay.experience@Davidski}} | {{guide:spoils.pay.experience*2@Davidski}} | {{guide:spoils.pay.experience*3@Davidski}} |
| Honra | {{guide:spoils.pay.honor@Davidski}} | {{guide:spoils.pay.honor*2@Davidski}} | {{guide:spoils.pay.honor*3@Davidski}} |

| Sua caixa |
|---|
| {{guide:spoils.box@Davidski}} |

Uma destruição **não soma nenhum ponto PvE** ao seu ranking (ele está fora dos rankings, veja abaixo); a experiência que ela paga conta como qualquer outra experiência, e a destruição é registrada com o nome Davidski nas suas estatísticas de abates.

- **Ele é destruído no máximo uma vez por dia.** Depois da morte ele fica fora até o próximo dia UTC, quando sai de novo no momento desse dia, com o casco cheio. Ninguém é avisado de que ele caiu; os pilotos que lutaram contra ele veem o próprio pagamento.
- **Ele paga a um piloto por duas destruições por dia e a um mundo por oito** (UTC). Com um Davidski por dia em cada mundo, esses limites quase não importam; passando deles você é avisado e não recebe nada pela destruição.

## Comprar dele {#buying-from-him}

O estoque dele está na lista do **Mercado** do leilão, depois dos anúncios dos pilotos: uma linha para cada um dos 84 tipos que o leilão lista, em créditos e em Thulium (168 linhas), com o preço de um lote, com o nome dele em dourado, um selo **NPC** e um sinal de infinito na quantidade e no tempo restante. A busca, as categorias e os filtros de encantamento e de moeda do Mercado reduzem as linhas dele como qualquer anúncio (os itens dele são Padrão), e qualquer ordenação da lista as coloca depois do último anúncio de um piloto (por preço, elas vão, entre si, da mais barata à mais cara). Escolha uma para ver os detalhes e **Comprar por …**; a compra vai para ele, não para um piloto. Os preços:

- **100 vezes o preço da loja em créditos e 40 vezes em Thulium** para os itens que a loja vende; um preço da loja em uma moeda conta na outra a 200 créditos por Thulium. Um Repair Drone I (5.000 créditos na loja) custa 500.000 créditos ou 1.000 Thulium, um Quantum Laser I 800.000 créditos ou 1.600 Thulium, os foguetes de 50.000 a 100.000 créditos cada. Os dois preços não valem o mesmo: a 200 créditos por Thulium, 1.000 Thulium seriam só 200.000 créditos.
- **O equipamento que a loja não vende é o último recurso dele: 200 vezes o valor de referência em créditos e 80 vezes em Thulium**, pelo menos 50 vezes o que custa o caminho mais barato para obtê-lo (fazer você mesmo ou o preço de outro piloto). Um Quantum Laser III custa 84.966.000 créditos ou 169.932 Thulium, um Helios Beam 682.192.400 créditos ou 1.364.388 Thulium e um Hull Plating III 1.271.074.400 créditos ou 2.542.152 Thulium. Essas linhas levam um pequeno selo **Último recurso**, como os recursos raros abaixo.
- **Os recursos raros usados na criação custam ainda 1.000 vezes mais**, nas duas moedas: os recursos que as receitas pedem como ingredientes (Ship Fragment, Cataclysite, Power Core, Quorvium, Daraxium, Nyxite, Reinforced Hull Plate, Velkonite Reinforced Plate, Orvium Reinforced Plate e Dark Matter) e o Experimental Fusion Core. Um Power Core custa 20.000.000 créditos ou 40.000 Thulium, um lote de dez Quorvium 16.000.000 créditos ou 32.000 Thulium, um Experimental Fusion Core 44.000.000 créditos ou 88.000 Thulium, uma Velkonite Reinforced Plate 1.491.000.000 créditos ou 2.982.000 Thulium e uma Orvium Reinforced Plate 4.558.200.000 créditos ou 9.118.000 Thulium. Todo o resto que a loja vende mantém os preços da primeira linha (a outra munição, os foguetes, o equipamento de primeiro nível). Se você apontar o preço de um recurso raro, uma nota avisa isso.
- **O estoque dele não acaba.** Uma compra leva até 1.000 lotes (25 peças de um item que não é pilha), e um foguete é carregado até o limite da sua pilha, como em qualquer lugar.
- **Sem limite diário.** O limite diário de compra do leilão e o limite entre dois pilotos valem para pilotos que compram de pilotos; ele não é ninguém e nada passa para ninguém. Não há imposto nem depósito: o que você paga some do jogo.
- **O que você recebe é um item comum**: não [vendável](/wiki/03-Mechanics/Auction.md#marketable-items), então não pode ser anunciado para outro piloto.
- **As regras do leilão valem**: nível 5, a pausa, um banimento e os dias de fechamento do leilão. As linhas dele são as mesmas esteja ele voando ou não, e não há nada a cancelar nem a dar lance.

## Rankings

Ele não está em **nenhum ranking**. O **Hall da Fama** da página Rankings lista só pilotos, nas duas tabelas (PvE e PvP) de cada mundo, e a posição no perfil de um piloto conta só pilotos.

- **Uma destruição dele não vale nenhum ponto PvE.** A lista ao lado dos pontos PvE na página Rankings não o mostra, e a tabela de [Patentes](/wiki/03-Mechanics/Ranks.md) não tem nenhuma linha dele. A experiência que uma destruição paga conta como qualquer outra experiência, então o seu nível, e os pontos que vêm com ele, sobem como depois de qualquer destruição.
- **Ele não tem linha nem perfil.** Ele não tem conta e não tira o lugar de nenhum piloto: as tabelas e as posições nos perfis são as mesmas que se ele não existisse.
- **Ele não pertence a nenhuma corporação**, então não está em nenhuma escada de corporação das [patentes](/wiki/03-Mechanics/Ranks.md) e não pode usar a coroa.
