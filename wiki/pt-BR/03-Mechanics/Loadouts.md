<!-- wiki-i18n source: 845b8be3ae0b697e -->
<!-- wiki-i18n title: Equipamentos -->
# Equipamentos {#loadouts}

Um **equipamento** é uma nave e **tudo o que está instalado nela**, salvo por item: lasers, escudos, motores e Núcleos Adaptativos com seus amplificadores, células e propulsores, extras, vagas de habilidade, placas de casco, drones com a sua formação, a barra de atalhos e o nível de forja e os encantamentos de cada peça. A munição e os foguetes que você carrega são guardados por nome e quantidade. Aplique-o e a nave fica com o mesmo equipamento e os mesmos atributos. Você pode guardar **30 equipamentos**, cada um com um nome de até 40 caracteres.

**Em um minuto**

- Na página **Hangar**, a barra **Equipamentos** sob o quadro de naves salva a nave que você está vendo e aplica um já salvo.
- Um item em um equipamento fica **bloqueado**: não pode ser vendido, anunciado no Leilão, entregue como doador de uma fusão da Forja nem excluído. A única coisa que ainda pode gastá-lo é uma **melhoria de equipamento na Montagem**: ela pergunta antes e depois os equipamentos recebem a peça melhorada. Qualquer item avulso também pode receber um **cadeado**, que recusa isso também.
- **Aplicar** mostra primeiro o que mudaria. Só há um equipamento por vez em uma nave.
- Em uma partida da [Arena](/wiki/03-Mechanics/Arena.md), sua configuração é **copiada** quando a partida abre, então nada dela pode ser perdido.

## Salvar e aplicar {#saving-and-applying}

- **Salvar** guarda a nave como ela está, com um nome que você digita. A **tecla C** guarda as suas duas configurações: por padrão **Ambas** são salvas, ou só a **Config. 1** ou a **Config. 2**. Os itens continuam seus.
- **Aplicar** abre uma folha com o que **vai para a nave**, o que **sai dela**, o que **fica no equipamento**, o que **sai de outra nave sua** e o que **sumiu**, e só o botão **Aplicar** dela muda a nave. Na própria nave do equipamento, cada item volta ao seu lugar. Em **outro casco**, os itens mais fortes que couberem ocupam as vagas e o resto fica no equipamento: cinco lasers em uma Protos com duas vagas de laser montam os dois melhores, em uma nave maior os cinco. Os atributos então diferem dos da nave original.
- **Um item fica em uma nave por vez.** Aplicar tira itens da nave em que estavam, e a folha avisa.
- Aplicar segue as regras próprias do Hangar: uma **zona segura** e alguns segundos fora de combate ([O Hangar em voo](/wiki/03-Mechanics/Hangar.md#when-it-is-open)). A troca da tecla C entre as duas configurações não é alterada pelos equipamentos.
- O **visual** que você salvou volta a ser aplicado onde é seu e serve na nave.
- **Renomear**, **Sobrescrever** (o equipamento passa a ter o que a nave tem agora) e **Excluir** perguntam antes. Excluir um equipamento não vende nem perde nada: os itens dele são desbloqueados, a menos que outro equipamento ou um cadeado os segure.

## Itens bloqueados {#locked-items}

Um item fica **bloqueado** enquanto está em **qualquer** equipamento ou sob um **cadeado**. O mesmo item pode estar em vários equipamentos e continua bloqueado até sair de todos. Uma marquinha no bloco dele diz por quê: **Com cadeado**, **Em um equipamento** ou os dois. O botão do cadeado aparece ao passar o mouse: colocar ou tirar. Munição, foguetes e recursos vêm em pilhas e não podem ter cadeado.

A recusa é a mesma em todo lugar: *Esse item está bloqueado em um equipamento ou com um cadeado. Desbloqueie-o primeiro.* Ela vale para o Leilão, o doador de uma fusão da Forja, a exclusão do Hangar e todo uso de uma peça com **cadeado** (inclusive a melhoria de um drone). Subir de grau, ajustar, reorganizar e reparar na Forja mudam uma peça sem gastá-la, então nunca precisaram do desbloqueio.

O inventário tem **chips** para filtrar por isso: **Todos**, **Bloqueados**, **Em um equipamento**, **Cadeado** e **Livres**. Também tem um menu de **raridade**, um menu de **nível de forja**, **Comparar** (escolha dois itens para vê-los lado a lado) e **Filtros**, combinações salvas desses ([Inventário e equipamento](/wiki/03-Mechanics/Inventory.md)).

### Melhorar uma peça que está em um equipamento {#upgrading-a-piece-in-a-loadout}

Uma melhoria de equipamento na Montagem ([Melhorias de módulos](/wiki/06-Items/Forge.md#module-upgrades-in-the-assembly): um Damage Amp III em um Damage Amp IV, um Starfire-III em um Helios Beam) gasta uma peça e cria uma nova. Quando a peça escolhida está em equipamentos, a Montagem **pergunta antes** e os nomeia (os cinco primeiros, depois “e mais N”). Se você disser que sim, o trabalho começa como sempre, com o mesmo preço e o mesmo tempo.

- **Quando você coletar,** todo equipamento que tinha a peça antiga passa a ter a nova, no **mesmo espaço** da mesma configuração, com os **mesmos módulos** (um laser mantém os amplificadores salvos com ele). A peça nova fica bloqueada neles desde o instante em que existe.
- **Enquanto o trabalho roda,** esses equipamentos não têm peça nesse espaço: ao aplicar um, a peça aparece como sumida. Eles guardam o lugar da peça nova e nada é marcado como perdido.
- **Se você cancelar o trabalho,** a peça antiga volta e os equipamentos a acompanham. Um trabalho que ainda está na fila quando o reset chega é cancelado por ele do mesmo jeito.
- **Continua recusado:** uma peça com **cadeado**, uma peça **usada em uma nave** (tire-a antes: a peça melhorada volta solta e o equipamento a coloca de novo quando você o aplica) e um laser, escudo, motor ou núcleo com módulos **realmente encaixados**. Um laser cujos amplificadores só estão salvos em um equipamento pode ser melhorado.

## Poder {#power}

Cada equipamento mostra o seu **Poder**: o quão forte é a configuração em uma luta, calculado pelo servidor a partir do dano, escudo, casco e velocidade reais com os níveis de forja e encantamentos. **A sua progressão também conta:** as perícias do piloto, a classe, o copiloto, as bifurcações e os módulos instalados na grade do tipo de nave mudam esses números, então os mesmos itens podem cair em uma faixa mais alta para um piloto que progrediu. O kit de nave, o Flux e as habilidades não contam no Poder. A **faixa** (**Inicial**, **Intermediário** ou **Avançado**) é o intervalo em que ele cai. Os torneios podem limitar a faixa de Poder ([Torneios](/wiki/03-Mechanics/Tournaments.md#gear-rules)); o Competitivo não tem limite de equipamento.

## Depois de um reset {#after-a-wipe}

O equipamento, seu nome, nave, disposição das vagas, habilidades, drones, formação e barra de atalhos **sobrevive ao reset**; seus **itens seguem as regras próprias do reset** ([O reset e suas naves](/wiki/03-Mechanics/Hangar.md#the-wipe-and-your-ships)). O que sumiu aparece como **“n itens sumiram”**, e o cartão **Para repor o que sumiu** dá o preço da reposição em créditos, Thulium e materiais com o seu desconto da Loja (os níveis de forja não estão incluídos; se a nave também sumiu, o preço dela é somado).

## Builds

Um **build** é a forma compartilhável de uma configuração (nomes de itens); um equipamento é a forma que você possui (item por item). **Salvar como equipamento** na página de Builds guarda o que você possui de um build, **Equipar** o coloca na sua nave, e **Exportar como build** na barra de equipamentos escreve um equipamento em **Meus builds** ([Builds](/wiki/01-General/Recipe-Book.md)).
