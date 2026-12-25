<!-- wiki-i18n source: ac0b49af3a6d25a4 -->
<!-- wiki-i18n title: Escudos -->
# Mecânica dos escudos {#shield-mechanics}

Os escudos absorvem a maior parte do dano recebido e protegem o casco da sua nave do dano direto.

## Cálculos do escudo {#shield-calculations}

Os parâmetros finais de escudo da sua nave são calculados assim:

\[\text{Capacidade final do escudo} = \text{Capacidade base total} \times (1,0 + \text{Percentual total de bônus de escudo})\]
\[\text{Taxa final de recarga do escudo} = \text{Recarga base total} \times (1,0 + \text{Percentual total de bônus de escudo})\]

### 1. Eficiência do slot e retornos decrescentes {#1-slot-efficiency-diminishing-returns}

Assim como os motores, os escudos equipados (e os geradores híbridos) são ordenados do melhor ao pior e sujeitos à eficiência do slot (núcleo: 100%, suporte: 75%, auxiliar: 50%, o slot de um drone: 100%, como um slot de núcleo) e a uma curva de retornos decrescentes conforme a posição deles. Um escudo é ordenado pelo que dele conta: a capacidade dele vezes a parcela do slot. A recarga tem uma ordem própria (o valor dela vezes a parcela do slot), e contam os **quatro melhores** bônus de escudo. Um escudo em um dos seus [drones](/wiki/03-Mechanics/Drones.md) é ordenado junto com os da própria nave:

- **1º ao 4º escudo**: eficiência marginal de **100%** (1,0).
- **5º escudo**: eficiência marginal de **85%** (0,85).
- **6º escudo**: eficiência marginal de **70%** (0,70).
- **7º escudo**: eficiência marginal de **55%** (0,55).
- **8º em diante**: eficiência marginal de **50%** (0,50). (Até a versão 0.4.7 eram 25%, como nos motores; os motores continuam em 25%, veja [Velocidade](/wiki/03-Mechanics/Speed.md).)

**Colocar mais nunca baixa o seu escudo.** Acrescentar um escudo ou uma célula de escudo nunca baixa a sua capacidade de escudo nem a sua recarga: cada número é ordenado do melhor ao pior pelo que conta, então uma peça nova ocupa a posição que merece. A absorção é a média dos seus escudos, então um escudo novo mais fraco que a sua média a baixa; uma célula, nunca.

**O hangar mostra.** Um escudo, motor ou núcleo adaptativo que não conta com toda a sua força leva uma pequena porcentagem no slot (por exemplo, `64%`: o 5º escudo, a 85%, em um slot de suporte, a 75%), e passar o cursor por cima mostra o detalhamento. Passe o cursor pelos blocos Escudos e Velocidade das estatísticas de combate para ver seus itens por posição e quanto contaria mais um. A janela Nave em voo mostra as mesmas listas quando você passa o cursor pela barra de escudo e pela velocidade.

### 2. Absorção do escudo (divisão do dano) {#2-shield-absorbance-damage-split-}

A absorção é a parte de cada impacto que os seus escudos recebem; o resto vai direto para os pontos de vida (HP).
- **Por escudo**: a absorção de um escudo mais a das células de escudo encaixadas nele. Um escudo sozinho tem **45 a 55%** (Light 45%, Basic 50%, Heavy 55%); as células somam de 3 a 12 pontos cada (Capacity Shield Cell I a IV +3%, +4%, +5%, +6%; Absorption Shield Cell I a IV +6%, +8%, +10%, +12%).
- **Absorção média**: a absorção da sua nave é a média simples dos escudos nos slots de núcleo, suporte e auxiliares e nos seus drones. Os núcleos adaptativos não têm absorção própria e não entram na média (as células em um núcleo adaptativo somam só capacidade e recarga). Sem nenhum escudo equipado, a sua absorção é 0%: o casco recebe todos os impactos, e os pontos de escudo das células em um núcleo adaptativo ficam sem uso, então equipe também um escudo.
- **O máximo de fábrica é 91%**: o melhor escudo com as melhores células, um Heavy Shield Core com três Absorption Shield Cell IV em cada slot. Misturar escudos mais fracos reduz a média. Nenhum bônus da Loja de PR nem da Forja entra nesse número.
- **Exemplo**: um Basic Shield Core (50%) com duas Absorption Shield Cell I dá 62%; somando um Light Shield Core (45%), a média é 53,5%.
- **O atributo não tem teto de 100%.** É o que os escudos receberiam de um impacto, antes de descontar a *penetração de escudo* de quem ataca, então uma nave pode ter mais do que um impacto inteiro: 112% ainda recebe um impacto inteiro de um atacante com até 12% de penetração.

#### Penetração de escudo {#shield-penetration}

Alguns ataques têm uma **penetração de escudo**: pontos que são descontados da sua absorção naquele impacto. A parte que os seus escudos recebem é

\[\text{Parte do escudo} = \text{limitar}(\text{Absorção} - \text{Penetração},\ 0,\ 100\%)\]

- Os escudos recebem no máximo `round(damage x share)` do impacto; o casco recebe o resto. Um escudo baixo demais para a sua parte passa a diferença para os HP, e se os escudos estão em 0, todo o dano atinge os HP diretamente.
- **De onde vem a penetração**: a *Penetração de escudo* de um foguete de alvo único (Lancet I 10%, Lancet II 25%, Lancet III 35%, Rivet I 5%, Rivet II 25%, Rivet III 35%, N.I.K.E. 35%; as explosões em área não têm, veja [Foguetes](/wiki/06-Items/Rockets.md)) e a da munição de laser (Ultra Core 5%, Experimental Fusion Core 10%; veja [Lasers e munição](/wiki/06-Items/Lasers.md)). Os alienígenas não têm, e a munição x1 e x2 também não. Um acerto de laser também tira os Penetration Amps dos lasers de quem atira (+5,6% a +24% por slot, níveis I a V, a média dos lasers dele) e a penetração de uma formação de drones (Gemini +12%; o Stiletto dá +25% só a um foguete direto); um foguete direto soma a da formação à sua. **Nada limita o total**: os escudos recebem a absorção menos tudo isso, até não receberem nada do impacto ([como um acerto de laser se soma](/wiki/06-Items/Lasers.md#shield-penetration-of-a-laser-hit)).
- **Exemplos**: 91% de absorção contra um Lancet III (35%): os escudos recebem 56% do impacto, o casco 44%. 100% contra ele: 65% e 35%. 112% contra 12% de penetração: o impacto inteiro. 45% (um Light Shield Core sozinho) contra 35%: 10% no escudo, o resto no casco. Um foguete sozinho não penetra completamente nenhum núcleo, mas um Lancet III com um Stiletto (35% + 25% = 60%) não deixa nada do impacto para um Light Shield Core sozinho (45%), e o melhor laser (82%) também não: contra esse laser, o melhor escudo (91%) recebe 9% do impacto e o casco 91%.
- Os alienígenas não têm atributo de absorção: eles dividem cada impacto em 85% / 15%, menos a penetração do impacto. As criaturas da Deep Void são a exceção: elas dividem cada impacto em 95% / 5%.
- O dano de uma Siphon Battery sai só do escudo: a absorção e a penetração não entram na conta.

**Onde os escudos não recebem nada.** Uma penetração igual ou maior que a absorção não deixa nada do impacto para os escudos: o casco leva tudo. A tabela mostra o que os escudos recebem de um impacto do melhor laser (82%; uma Antimatter Battery no lugar do Experimental Fusion Core leva a 92% com dano x3) e do melhor foguete de alvo único (um Lancet III ou um Rivet III com um Stiletto, 60%):

| Escudo | Absorção | Os escudos recebem, melhor laser (82%) | Os escudos recebem, melhor foguete de alvo único (60%) |
| :--- | ---: | ---: | ---: |
| Light Shield Core | 45% | 0% | 0% |
| Basic Shield Core | 50% | 0% | 0% |
| Heavy Shield Core | 55% | 0% | 0% |
| O melhor escudo de fábrica | 91% | 9% | 31% |
| Um escudo a 100% | 100% | 18% | 40% |
| Um escudo a 120% | 120% | 38% | 60% |

#### Chegar a 100% e passar dele {#reaching-and-passing-100-}

- **De fábrica**: no máximo 91% (acima).
- **Shield Absorbance Boost**: um bônus permanente da Loja de PR, comprado com pontos de reset, de **+0,1 ponto por nível, no máximo +10 pontos** (100 níveis, 25 PR cada). Ele soma pontos fixos à absorção da sua nave, igual em qualquer nave com escudo: 91% viram 91,4% com 4 níveis (100 PR), e os 45% de um Light Shield Core viram 46,2% com 12 níveis (300 PR). Uma nave sem escudo equipado continua em 0%. Os 100 níveis custam 2.500 PR, uma meta para vários resets: as fontes de pontos de reset (os marcos de abates, as missões e as cinco pesquisas Dormant Knowledge) pagam até 1.105 PR por reset e recomeçam a cada reset, a sua patente soma de 5 a 400 no reset, e 1.105 compram 44 níveis, +4,4 pontos. Veja [Temporada e pontos de reset](/wiki/03-Mechanics/Wipe-Timeline.md#cross-season-progression-permanent-buffs-).
- **Forja**: escudos e células de escudo podem sortear um bônus de **Absorção**, que multiplica o atributo: +5% em um escudo de 55% são +2,75 pontos. Um conjunto Ascendente do melhor tipo, totalmente forjado (núcleo e três células, todos os bônus sorteados no máximo, +15%), soma até 13,65 pontos, cerca de 11 em média (veja [A Forja](/wiki/06-Items/Forge.md)).
- **Absorber T**: este módulo da [Baía de módulos](/wiki/03-Mechanics/Module-Bay.md) multiplica a absorção dos escudos antes que os pontos fixos sejam somados: +5,6% em um escudo de 50% são +2,8 pontos. Várias cópias contam por inteiro até +20%, e no máximo por +30%. Ele não está nas contas de **Juntos**.
- **Field Theory**: a pesquisa de Piloto Field Theory I, II e III ([Pesquisa](/wiki/03-Mechanics/Research.md#pilot-technologies)) soma **+4, +7 e +10 pontos** à absorção de todas as suas naves, no total e não cada nível por cima do anterior, em troca de créditos, Thulium e Dark Matter. Como o bônus da Loja de PR, são pontos fixos em qualquer nave com escudo, e permanecem depois do reset.
- **Tecnologia de escudos**: a [perícia do piloto](/wiki/03-Mechanics/Pilot-Skills.md#the-stats) soma até **+5 pontos** no nível 100 à absorção que a sua nave tem de tudo o que está acima, sem limite para o total: uma nave com 119% chega a 124%, e uma nave sem escudo equipado continua em 0%. Ela não está nas contas de **Juntos**.
- **Juntos**: 91% de fábrica, +4,4 pontos de bônus (os 1.105 pontos de reset de um reset), até +13,65 pontos de bônus da Forja e +10 pontos do Field Theory III chegam a **119,05%** no máximo depois de um reset em uma nave simples, sem [design](/wiki/03-Mechanics/Ship-Designs.md) nem [formação](/wiki/03-Mechanics/Formations.md); com todos os 100 níveis do bônus (+10 pontos, 2.500 PR) seriam 124,65%. Um design com +10% de absorção de escudo (o Paragon BUCKY, o Wraith ATARAXIS) ou com +15% (o Ironclad DUMA) e a formação Rampart (+17%) multiplicam a absorção dos escudos antes que os pontos fixos do bônus e do Field Theory sejam somados; a mesma nave com o DUMA e a Rampart chega a **155,21%** depois de um reset (160,81% com todos os 100 níveis), e a 149,1% (154,7%) com um design de +10%. Cada um dos três passa de 100% sozinho: o bônus no limite e o Field Theory III dão 101%, um conjunto Ascendente com todos os sorteios no máximo, 104,65%; um conjunto Ascendente junto com o Field Theory III chega a 109 a 115%, e os níveis do bônus vêm por cima. Todos esses números contam apenas as fontes de pontos de reset, não os 5 a 400 pontos de reset que a sua patente paga no reset e que compram mais níveis do bônus.

### Bônus de escudo: capacidade, absorção, recarga {#shield-boosts-capacity-absorbance-recharge}

Todo bônus de escudo aumenta um dos três atributos e aparece na janela Boosters sob a sua própria categoria:

- **Capacidade** (pontos de escudo máximos): os boosters Shield Wall Booster I e II e o Shield Capacity Boost permanente.
- **Absorção** (a parte de um impacto que os seus escudos recebem): o Shield Absorbance Boost permanente (+0,1 ponto por nível, no máximo +10 pontos) e a perícia do piloto Tecnologia de escudos (até +5 pontos).
- **Recarga** (pontos de escudo restaurados por segundo): o Shield Regen Booster e a perícia do piloto Tecnologia de escudos (até +50% no nível 100).

Veja [Boosters](/wiki/06-Items/Boosters.md) para os números.

---

## Regeneração passiva do escudo {#shield-passive-regeneration}

Os escudos se regeneram passivamente com o tempo para manter você pronto para o combate.

- **Pulso de regeneração**: se os escudos estão abaixo da capacidade máxima, eles restauram pontos de escudo iguais à sua taxa de recarga por segundo.
- **Interrupção por combate (atraso de 15 s)**: a regeneração para quando você sofre dano e só volta depois de **15 segundos** sem receber dano. As formações de drones Adamant e Redoubt ([Formações de drones](/wiki/03-Mechanics/Formations.md)) são a exceção: devolvem escudo a cada segundo, inclusive em combate.
