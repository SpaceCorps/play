<!-- wiki-i18n source: c2190dd82c13f841 -->
<!-- wiki-i18n title: Inventário -->
# Inventário e equipamento {#inventory-equipment}

O hangar permite que você gerencie suas naves e seu equipamento. Equipar bem os itens é a chave para sobreviver e dominar. Você pode fazer isso na estação e, em voo, de dentro de uma zona segura: veja [O hangar em voo](/wiki/03-Mechanics/Hangar.md).

![The Hangar's inventory: the category chips are one glyph each (the name is the tooltip) with the count of what you hold](../../img/wiki-img/shots/inventory-chips.jpg)
![Dragging a rectangle over the empty space of the inventory: every tile it touches is selected and the title row counts them](../../img/wiki-img/shots/inventory-marquee.jpg)

## Slots de equipamento e eficiência dos atributos {#equipment-slots-stat-efficiencies}

Ao contrário dos jogos espaciais tradicionais, o SpaceCorps tem slots de equipamento em faixas dinâmicas, que ajustam a eficácia dos módulos encaixados.

- **Slots de laser**: para armas ofensivas (lasers). Eles sempre operam com **100% do dano e do alcance**.
- **Slots de gerador**: slots compartilhados para escudos, motores e núcleos adaptativos. Eles se dividem em três faixas de eficiência, e a faixa decide quanto dos atributos básicos de um item conta. No hangar, cada faixa tem um (i) ao lado do nome que a explica:
  - **Slots de núcleo**: os itens colocados aqui recebem **100%** dos atributos básicos. Toda nave os tem: coloque aqui os seus melhores escudos e motores.
  - **Slots de suporte**: os itens colocados aqui recebem **75%** dos atributos básicos (por exemplo, 75% da velocidade ou da capacidade do escudo). Toda nave os tem.
  - **Slots auxiliares**: os itens colocados aqui recebem **50%** dos atributos básicos. Toda nave tem pelo menos um (a Protos, a Kitefin, a Ostirion e a Nomad têm 1, a Paragon e a Storm 2, a Ironclad 3 e a Wraith 4). Eles servem melhor para escudos e motores extras, mais fracos, enquanto os seus mais fortes vão nos slots de núcleo.
  - **Slots de drone**: um escudo em um dos seus drones conta como um em um slot de núcleo, **100%** dos atributos dele (veja [Mecânica dos drones](/wiki/03-Mechanics/Drones.md)).
  - **Slots não atribuídos/legados**: os itens colocados aqui não contribuem para os atributos.
  - **O empilhamento também perde força**: escudos e motores são ordenados do mais forte ao mais fraco (pelo que cada um conta depois da parcela do seu slot), e a parcela da faixa é então multiplicada pela da posição deles: do 1º ao 4º contam por inteiro, o 5º, o 6º e o 7º contam 85%, 70% e 55%, e do 8º em diante contam 50% nos escudos e 25% nos motores. Veja [Escudos](/wiki/03-Mechanics/Shields.md) e [Velocidade](/wiki/03-Mechanics/Speed.md).
- **Slots extras**: para itens utilitários especializados, como os drones de reparo. A Protos, a Kitefin, a Ostirion e a Nomad têm dois; a Paragon, a Ironclad, a Wraith e a Storm, que você fabrica, têm três. As Extra Slots CPUs ([Extras](/wiki/06-Items/Extras.md#extra-slots-cpus)) dão 3, 5 ou 7 a mais.
- **Slots de blindagem**: para a [blindagem de casco](/wiki/06-Items/Hull-Plating.md#hull-plate-slots), que soma casco. A Protos, a Kitefin, a Ostirion e a Nomad têm 3, abertos desde o início. As naves que você fabrica têm mais (a Paragon 5, a Storm 8, a Ironclad 15, a Wraith 10 e a Miyuki de 5 a 9), cada um bloqueado até você pesquisá-lo no Skylab, e são iguais nas duas configurações.

## Ordem do inventário {#inventory-order}

O inventário lista seus itens na mesma ordem da Loja, seja qual for a ordem em que você os comprou, criou ou encontrou. As categorias que combinam ficam juntas: lasers, amplificadores de laser e munição de laser; escudos e células de escudo; motores e propulsores; núcleos adaptativos; extras (drones de reparo); consumíveis, com os seus [itens especiais](/wiki/06-Items/Special-Items.md) no fim, um bloco para cada tipo que você tem; drones e formações de drones; e, por fim, recursos. Dentro de uma categoria vem primeiro o mais barato (créditos antes de Thulium) e depois o que não tem preço: o equipamento “só por criação” e os itens de saque, da raridade mais fraca para a mais forte (lasers de uma mesma raridade, do dano mais fraco para o mais forte). A munição de laser vai da mais fraca à mais forte (de x1 a x4, com a munição Antimatter e Dark Matter entre elas) e, depois, vêm as Siphon Battery. Os foguetes seguem o tipo (alvo único antes de explosão em área, guiado antes de reto) e depois o grau, então o foguete Épico, que custa Thulium, vem por último no seu tipo. As cópias de um mesmo item seguem o grau de encantamento. Acima da grade, um botão por categoria usa a mesma ordem, cada um com o número de itens que a busca encontra nela. Cada botão liga ou desliga sozinho, então você pode ocultar a munição e os drones de reparo enquanto trabalha com lasers, escudos e motores: clique em um botão para mostrar ou ocultar a categoria dele, use Shift+clique (ou clique duplo) para deixar ligada só essa categoria e clique nele de novo para trazer o resto de volta. **Todas** mostra todas as categorias e **Nenhuma** oculta todas, para você ligar só as que quiser. Um botão riscado está desligado; um botão com uma marca de seleção está ligado. A busca funciona nas categorias que estão ligadas, e a sua escolha fica guardada junto com o seu piloto. Se tudo estiver oculto, a grade avisa e oferece **Mostrar todas as categorias**.

## Itens vendáveis {#marketable-items}

Os itens que você ganhou (drops, recompensas de missões e o que a Montagem e a Forja fazem) levam uma pequena etiqueta **Vendável** no bloco, e o cartão do item diz “Vendável” ou, numa pilha da qual só parte pode ser vendida, “Vendável (3 de 5)”. O chip **Somente vendável**, ao lado dos chips de categoria, mostra só esses itens. Um **martelo** ao lado da lixeira de um item com etiqueta abre a folha de venda do [Leilão](/wiki/03-Mechanics/Auction.md) (ele não aparece em voo: vender é uma página da estação). O que você comprou, ganhou em lote ou recebeu de presente não tem etiqueta e não pode ser vendido de novo, e o mesmo vale para tudo o que um [contêiner](/wiki/06-Items/Containers.md) dá.

## Selecionar vários itens {#select-several-items}

Pressione uma parte vazia do inventário (a margem ao lado dos blocos, o espaço entre dois blocos ou o espaço sob a última fileira) e arraste: um retângulo translúcido acompanha o ponteiro, e cada bloco que ele toca fica selecionado enquanto você arrasta. Ao soltar, a seleção permanece; a linha do título a conta (“3 selecionados”). Segure **Shift**, **Ctrl** ou **Cmd** enquanto arrasta para acrescentar à seleção: os blocos que já estavam selecionados e que o retângulo toca são soltos. Um arrasto simples começa uma seleção nova. **Esc**, um clique em um espaço vazio ou o botão ao lado da lixeira na linha do título a limpa; **Esc** no meio de um arrasto cancela o arrasto. Na borda de cima ou de baixo de um inventário longo, a lista rola sozinha. Pressionar um bloco continua sendo coisa do bloco: clique para equipar, arraste para um slot. A lixeira da linha do título exclui os itens selecionados depois de uma pergunta que os lista (uma pilha de Extras idênticos vai inteira); ela não é oferecida enquanto o Hangar em voo está bloqueado. Um item instalado no Skylab não pode ser selecionado, e só pode ser o que a busca e os chips de categoria deixam na grade. Um tique suave toca quando o retângulo pega mais um bloco (ele segue a opção “Sons dos botões” das configurações).

**Equipar toda a seleção.** Arraste um dos blocos selecionados e a seleção inteira vai junto, como uma pilha de blocos com um número na frente do ponteiro (um bloco que não está selecionado é arrastado sozinho, e um clique em um bloco selecionado continua equipando só aquele item). Se você soltar sobre um slot ou um cartão, o item sob o ponteiro vai para lá se couber, e cada um dos outros itens para o seu melhor slot; se soltar sobre as partes vazias da nave, cada item vai para o seu melhor slot; em qualquer outro lugar nada acontece, e **Esc** solta o arrasto. O botão de seta ao lado da lixeira na linha do título (a dica dele diz que equipa os itens selecionados nos melhores slots) faz o mesmo sem arrastar; ele não é oferecido na visão de P.E.T. nem enquanto o Hangar em voo está bloqueado. O melhor slot é aquele em que um clique poria o item, calculado um item depois do outro: primeiro os lasers, os mais fortes antes, depois escudos, motores e núcleos adaptativos, os extras, os drones de reparo (em um slot de habilidade livre quando os extras estão cheios), as blindagens de casco e, por último, os amplificadores, células e propulsores, que precisam que seus lasers, escudos e motores já estejam instalados. O que não coube continua selecionado, e uma mensagem diz quantos entraram (“7 de 9 equipados.”) e por que os outros não. Um único som suave toca para todo o arrasto.

## Equipar item em item (subslots) {#item-to-item-equipping-sub-sockets-}

Alguns itens principais podem “equipar” itens de apoio secundários (o chamado subslot) para ampliar seus parâmetros. Para usar um subslot, arraste o item de apoio diretamente sobre o item principal no inventário do seu hangar.

### Tabela de compatibilidade {#compatibility-table}

| Item principal | Itens aceitos no subslot | Efeito resultante |
| :--- | :--- | :--- |
| **Laser** | Amplificador de laser (amp.) | Aumenta o dano base e os atributos de acerto crítico, ou tira pontos da absorção do alvo (Penetration Amp) |
| **Escudo** | Célula de escudo | Aumenta a capacidade do escudo e a taxa de recarga |
| **Motor** | Propulsor | Aumenta a velocidade do motor e os multiplicadores |
| **Gerador híbrido** | Célula de escudo OU propulsor | Aumenta a capacidade do escudo, a taxa de recarga ou a velocidade |
| **Drone** | Laser ou escudo, em cada um dos seus slots (um Master Drone tem dois; um Abyssal Drone tem um terceiro, só para uma blindagem) | Um laser soma o dano dele à sua rajada; um escudo conta como um em um slot de núcleo (100% dos atributos dele); uma blindagem soma o casco dela à sua nave |

---

## Gerenciamento de munição {#ammo-management}

A munição de laser é um recurso consumível.
- A munição se acumula em pilhas no seu inventário.
- Você pode trocar a munição de laser ativa pela barra de atalhos do HUD.
- Munição de melhor qualidade dá multiplicadores de dano (por exemplo, Standard Battery x1, Advanced Plasma x2, Ultra Core x3, Experimental Fusion Core x4; as munições Antimatter, Dark Matter e Siphon Battery II da 0.5.0 só podem ser criadas e aparecem na lista com o resto da munição). A Siphon Battery causa dano x1 apenas aos escudos e o entrega ao seu.

## Cadeados e filtros {#padlocks-and-filters}

Passe o mouse sobre um item avulso e aperte o botão do **cadeado** para bloqueá-lo: ele então não pode ser vendido, anunciado no Leilão nem gasto até você tirar o cadeado. Os itens de um [equipamento](/wiki/03-Mechanics/Loadouts.md) também ficam bloqueados, e uma marca no bloco diz por quê. Uma melhoria de equipamento na Montagem ainda pode gastar uma peça que está só em equipamentos: ela pergunta antes e depois atualiza os equipamentos ([como](/wiki/03-Mechanics/Loadouts.md#upgrading-a-piece-in-a-loadout)). Munição, foguetes e recursos vêm em pilhas e não podem ter cadeado. Os chips **Todos**, **Bloqueados**, **Em um equipamento**, **Cadeado** e **Livres**, os menus de raridade e de nível de forja, **Comparar** e os **Filtros** salvos restringem a lista.
