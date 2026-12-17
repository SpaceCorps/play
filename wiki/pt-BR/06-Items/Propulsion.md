<!-- wiki-i18n source: 9ead3d31bf4cc109 -->
<!-- wiki-i18n title: Propulsão -->
# Propulsão e velocidade {#propulsion-speed}

Os sistemas de propulsão determinam a velocidade de movimento e a manobrabilidade da sua nave.

## Em um minuto {#in-one-minute}

- **Os motores geram velocidade, os propulsores ficam dentro deles e a aumentam.** Um motor comporta de um a três propulsores (um Engine I um, um Engine II dois, um Engine III e um Engine IV três), e um núcleo adaptativo também (o nível dele diz quantos).
- **Duas famílias de cinco níveis cada uma.** Os Impulse Thrusters dão mais velocidade fixa. Os Momentum Thrusters dão menos velocidade fixa e multiplicam mais a velocidade. Nas duas famílias, cada nível é melhor que o de baixo, nos dois valores.
- **Qual vai onde.** Como regra, ponha o Momentum num Engine III ou IV cheio (três propulsores) e o Impulse num núcleo adaptativo; nos motores menores os dois ficam próximos nos níveis I e II, e a partir do nível III o Impulse sai na frente. [A tabela abaixo](#which-thruster-where) tem os números. O motor mais rápido, um Engine IV com três Momentum Thruster V, dá 63,3.
- **Como conseguir.** O nível I de cada família custa 20.000 créditos. Os níveis II a V são feitos na Montagem, cada um a partir do nível de baixo, e um propulsor nunca troca de família.

<!-- item-tree:begin -->
<!-- Generated from server/Data/Seeds/{items,recipes}.json and Resources/Rockets.json by scripts/trees-wiki.sh: don't edit by hand. -->

## Árvore de itens {#item-tree}

O que a Montagem faz exige antes a sua tecnologia; passe o mouse sobre um item para ver quanto tempo leva para pesquisá-la. A árvore de tecnologias, o combustível e o boost: [Pesquisa](/wiki/03-Mechanics/Research.md).

```tree
Engine I | engine, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#engines
Engine II | engine, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Engine I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#engines
Engine III | engine, rare | craft 4000 Thulium, 90 s | research 10800 s, 10800 science | 1 Engine II, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#engines
Engine IV | engine, eternal | craft 18000000 Credits, 180000 Thulium, 7200 s | research 172800 s, 172800 science, 10 Dark Matter | 1 Engine III, 300 Ship Fragment, 56 Reinforced Hull Plate, 30 Power Core, 30 Dark Matter, 3 Lurker Fang, 6 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#engines
Impulse Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster I | thruster, shoddy | buy 20000 Credits | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Impulse Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster II | thruster, common | craft 2000 Thulium, 60 s | research 1800 s, 1800 science | 1 Momentum Thruster I, 60 Ship Fragment, 1 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Impulse Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster III | thruster, rare | craft 3000 Thulium, 60 s | research 10800 s, 10800 science | 1 Momentum Thruster II, 80 Ship Fragment, 4 Power Core, 4 Velkonite Reinforced Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Impulse Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster IV | thruster, epic | craft 4000 Thulium, 90 s | research 36000 s, 36000 science, 10 Dark Matter | 1 Momentum Thruster III, 110 Ship Fragment, 5 Power Core, 1 Ancient Control Unit, 4 Dark Matter Plate | /wiki/06-Items/Propulsion.md#thrusters
Impulse Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Impulse Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters
Momentum Thruster V | thruster, eternal | craft 9000000 Credits, 90000 Thulium, 3600 s | research 86400 s, 86400 science, 10 Dark Matter | 1 Momentum Thruster IV, 200 Ship Fragment, 28 Reinforced Hull Plate, 16 Power Core, 15 Dark Matter, 2 Shade Mask, 3 Void Plate, 1 Abyssal Core | /wiki/06-Items/Propulsion.md#thrusters

Engine I => Engine II => Engine III => Engine IV
Impulse Thruster I => Impulse Thruster II => Impulse Thruster III => Impulse Thruster IV => Impulse Thruster V
Momentum Thruster I => Momentum Thruster II => Momentum Thruster III => Momentum Thruster IV => Momentum Thruster V
```
<!-- item-tree:end -->

## Motores {#engines}

Os motores são a principal fonte de empuxo da sua nave. Um motor em um **slot de habilidade** dá a você, em vez disso, o **Afterburner** da coluna Efeito especial, um surto de velocidade por quinze segundos (mais tempo com mais motores), e não acrescenta empuxo próprio (veja [Habilidades](/wiki/03-Mechanics/Abilities.md)).

| Nome | Raridade | Velocidade base | Bônus de velocidade % | Bônus de escudo % | Slots | Efeito especial | Custo |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Engine I** | Inferior | +3,75 | +1,6% | -2% | 1 | Afterburner I | 20.000 créditos |
| **Engine II** | Comum | +7,5 | +2,4% | -8% | 2 | Afterburner II | Só por criação |
| **Engine III** | Raro | +11,25 | +3,2% | -15% | 3 | Afterburner III | Só por criação |
| **Engine IV** | Eterno | +15 | +4% | -15% | 3 | Afterburner IV | Só por criação |

O **Engine II** é feito na [Montagem](/wiki/06-Items/Overview.md#upgrading-modules) a partir de um Engine I, com 2.000 Thulium, 60 Ship Fragments, 1 Power Core e 4 Velkonite Reinforced Plates. O **Engine III** é feito lá a partir de um Engine II, com 4.000 Thulium, 110 Ship Fragments, 5 Power Cores, 1 Ancient Control Unit e 4 Dark Matter Plates ([Dark Matter e Dark Matter Plates](/wiki/03-Mechanics/Dark-Matter.md)). Cada um mantém o grau de encantamento e os bônus do motor que consome ([Melhorias de módulos](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Retire primeiro da sua nave o motor que será consumido (e os propulsores de dentro dele): um motor que está encaixado ou que guarda propulsores não é consumido. O **Engine IV** é um item Void-Forged: a Montagem o faz a partir de um Engine III, com Void Plates, um Abyssal Core, Dark Matter, 180.000 de Thulium e 18.000.000 de créditos ([a receita](/wiki/06-Items/Overview.md#upgrading-modules)).

O bônus de escudo dos motores consta nos dados do item, mas o jogo nunca o aplicou: os motores não enfraquecem seus escudos, e os cartões dos itens o omitem.

---

## Propulsores {#thrusters}

Os propulsores se encaixam dentro de motores ou de núcleos adaptativos para aumentar a velocidade que eles geram. Há duas famílias de cinco níveis cada uma: os **Impulse Thrusters** dão mais velocidade fixa e multiplicam um pouco a velocidade do motor em que estão encaixados, os **Momentum Thrusters** menos velocidade fixa, mas multiplicam mais. Nas duas famílias, cada nível é melhor que o de baixo, tanto na velocidade fixa quanto no multiplicador. Um motor (ou núcleo adaptativo) com propulsores gera **a própria velocidade base mais os aumentos fixos de velocidade dos propulsores, tudo isso vezes os multiplicadores de velocidade dos propulsores multiplicados entre si** ([como a velocidade é calculada](/wiki/03-Mechanics/Speed.md)): um Engine IV com três Momentum Thruster V gera (15 + 3 x 11,135) x 1,0935 x 1,0935 x 1,0935 = 63,3, com três Impulse Thruster V (15 + 3 x 14,025) x 1,02975 x 1,02975 x 1,02975 = 62,3, e um Adaptive Core II com dois Impulse Thruster IV gera (0 + 2 x 12,856) x 1,02603 x 1,02603 = 27,1 (24,8 com dois Momentum Thruster IV).

| Nome | Raridade | Velocidade extra fixa | Multiplicador de velocidade | Custo |
| :--- | :--- | :---: | :---: | :--- |
| **Impulse Thruster I** | Inferior | +3,896 | 1,01488x | 20.000 créditos |
| **Impulse Thruster II** | Comum | +7,792 | 1,01859x | Só por criação |
| **Impulse Thruster III** | Raro | +11,688 | 1,02231x | Só por criação |
| **Impulse Thruster IV** | Épico | +12,856 | 1,02603x | Só por criação |
| **Impulse Thruster V** | Eterno | +14,025 | 1,02975x | Só por criação |
| **Momentum Thruster I** | Inferior | +3,657 | 1,04315x | 20.000 créditos |
| **Momentum Thruster II** | Comum | +7,315 | 1,05035x | Só por criação |
| **Momentum Thruster III** | Raro | +10,16 | 1,06473x | Só por criação |
| **Momentum Thruster IV** | Épico | +10,647 | 1,07912x | Só por criação |
| **Momentum Thruster V** | Eterno | +11,135 | 1,0935x | Só por criação |

### Qual propulsor vai onde {#which-thruster-where}

O Impulse dá mais velocidade fixa e o Momentum multiplica mais, então qual é mais rápido depende do que o motor já gera. A velocidade fixa conta mais onde há pouca velocidade para multiplicar: num núcleo adaptativo (ele não tem velocidade própria) e num motor com um ou dois propulsores. O multiplicador conta mais num Engine III ou IV cheio, onde há muita velocidade para multiplicar, e ali o Momentum vence em todos os níveis. A velocidade que cada um gera com propulsores de nível IV em todos os slots:

| Onde ficam os propulsores | Com Impulse Thruster IV | Com Momentum Thruster IV | Mais rápido |
| :--- | :---: | :---: | :--- |
| Engine I, 1 propulsor | 17,0 | 15,5 | Impulse |
| Engine II, 2 propulsores | 35,0 | 33,5 | Impulse |
| Engine III, 1 propulsor | 24,7 | 23,6 | Impulse |
| Engine III, 2 propulsores | 38,9 | 37,9 | Impulse |
| Engine III, 3 propulsores | 53,8 | 54,3 | Momentum |
| Adaptive Core II, 2 propulsores | 27,1 | 24,8 | Impulse |

- **Níveis mais baixos.** A partir do nível III o Impulse lidera em tudo, exceto num Engine III ou IV cheio, por 0,1 a 3,1. Nos níveis I e II as duas famílias ficam a no máximo um ponto uma da outra fora de um Engine III ou IV cheio: o Impulse fica à frente ou empatado num Engine I e num Adaptive Core I ou II; o Momentum fica à frente ou empatado num Engine III ou IV com um ou dois propulsores, num Engine II com dois e num Adaptive Core III. A exceção é um Engine III ou IV cheio: ali o Momentum lidera em todos os níveis, por 0,2 a 2,2.
- **O motor mais rápido.** Um Engine IV com três Momentum Thruster V: 63,3, um pouco acima de um Impulse e dois Momentum Thruster V (63,2) ou de três Impulse (62,3).

O bônus de multiplicador de velocidade de um propulsor, vindo da [Forja](/wiki/06-Items/Forge.md), faz crescer a parte acima de 1 (um bônus de +15% sobre 1,0935x dá 1,1075x), e a Forja não sorteia bônus para um multiplicador de 1,04x ou menos: no 1,01488x a 1,02975x de um Impulse Thruster, ele acrescentaria menos de 0,005 (+15% sobre 1,02975x dá 1,034x). Um Impulse Thruster comporta um bônus (a velocidade fixa), um Momentum Thruster dois.

O nível I de cada família é vendido por 20.000 créditos. Os níveis II a V são feitos na [Montagem](/wiki/06-Items/Overview.md#upgrading-modules), cada um a partir do propulsor da mesma família um nível abaixo (um Impulse Thruster II a partir de um Impulse Thruster I, um III a partir de um II, um IV a partir de um III), com Thulium, drops e placas: 4 Velkonite Reinforced Plates do seu Skylab para o nível II ou III, e 4 Dark Matter Plates e uma Ancient Control Unit para o nível IV. Um propulsor nunca muda de família: você escolhe Impulse ou Momentum ao comprar o nível I. Cada um mantém o grau de encantamento e os bônus do propulsor que consome ([Melhorias de módulos](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly)). Os propulsores não cabem em um [slot de habilidade](/wiki/03-Mechanics/Abilities.md); o lugar deles é dentro de motores e de núcleos adaptativos. O nível V é Void-Forged: a Montagem o faz a partir do propulsor de nível IV da mesma família, com Void Plates, um Abyssal Core, Dark Matter, 90.000 de Thulium e 9.000.000 de créditos.

### Deixando os alienígenas para trás {#outrunning-aliens}

Os alienígenas voam a 120 (Seeker), 160 (Phantasm), 175 (Bulwark), 180 (Goombah) e 230 (Crystalys). Uma Ostirion (velocidade base 260) com um Engine II e dois propulsores voa a 282,4 com Impulse Thruster I, 290,8 com II, 299,3 com III, 302,0 com IV e 304,8 com V: todos os níveis deixam o Crystalys para trás, até o Impulse Thruster I que se pode comprar. Os Momentum Thrusters voam a menos de três pontos disso nessa nave (282,7 com um Momentum Thruster I; depois 291,2, 298,5, 300,6 e 302,7 com II a V): todos os níveis das duas famílias ficam acima de um Crystalys, por pelo menos 52,4.
