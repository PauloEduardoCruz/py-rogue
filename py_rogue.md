# Planejamento - Py Rogue

## 1. Ideia central

Um jogo roguelite de dados feito para estudar Python. O jogador começa uma run escolhendo uma classe e um elemento. Durante a partida, enfrenta combates baseados em rolagem de dados, recebe bônus temporários, toma decisões de caminho e tenta chegar ao fim da run.

O foco inicial é criar um sistema jogável por código, API ou testes automatizados, com regras claras e fáceis de expandir.

A parte visual pode vir depois. No início, o jogo deve funcionar como um motor de regras em Python.

## 2. Objetivo do projeto

Criar um jogo de estudo em Python com boa modelagem de domínio, regras de combate, aleatoriedade controlada, progressão entre runs e estrutura preparada para crescer.

O projeto deve ajudar a praticar:

- Python orientado a objetos
- Separação de responsabilidades
- Organização em módulos
- Tratamento de erros
- Logs
- FastAPI
- Persistência de dados no futuro
- PostgreSQL e SQLAlchemy em uma etapa posterior

## 3. Conceito atual

O jogo não usa mais armas como escolha principal. A escolha principal da run passa a ser:

```text
Classe + Elemento
```

Exemplos:

```text
Guerreiro de Fogo
Guerreiro de Terra
Mago de Água
Mago de Ar
```

A classe define a base do personagem.

O elemento define o estilo da run, bônus elementais.

## 4. Loop principal do jogo

1. O jogador escolhe uma classe.
2. O jogador escolhe um elemento.
3. Uma nova run é criada.
4. O jogador entra em uma sequência de salas.
5. Cada sala pode conter combate, evento, loja, descanso ou recompensa.
6. Em combates, ações são resolvidas por rolagem de dados.
7. Ao vencer, o jogador escolhe um bônus.
8. A run termina por vitória, derrota ou abandono.
9. Parte do progresso pode ser salva para próximas runs.

## 5. Classes iniciais

### Guerreiro

Perfil físico e resistente.

- Vida maior
- Bom dano físico
- Armadura maior
- Resistência mágica menor
- Simples para aprender o sistema base

### Mago

Perfil mágico e mais frágil.

- Vida menor
- Bom dano mágico
- Armadura menor
- Resistência mágica maior
- Mais interessante quando os efeitos elementais crescerem

### Classes futuras

### Ladino

Perfil rápido e arriscado.

- Vida baixa
- Alta chance crítica
- Boa sinergia com Ar
- Depende mais de sorte e bônus

### Guardião

Perfil defensivo.

- Vida média
- Defesa alta
- Boa sinergia com Terra
- Bom para builds de sobrevivência

## 6. Elementos

Cada elemento define bônus e dados usados no combate. O elemento substitui a ideia antiga de arma inicial.

### Fogo

Estilo ofensivo.

- Mais dano direto
- Maior pressão no combate
- Boa escolha para runs agressivas
- Futuramente pode aplicar queimadura

### Água

Estilo equilibrado e sustentável.

- Bônus de vida
- Bônus defensivo
- Dano moderado
- Futuramente pode curar ou reduzir dano recebido

### Terra

Estilo defensivo.

- Mais vida
- Mais defesa
- Menos dano direto
- Futuramente pode gerar escudo ou reduzir dano físico

### Ar

Estilo crítico e rápido.

- Maior chance crítica
- Dano base menor
- Boa escolha para builds de sorte e crítico
- Futuramente pode permitir ataques extras ou esquiva

## 7. Modelagem de domínio

O projeto separa o que é definição do jogo e o que é estado vivo da run.

### Element

Representa um elemento do jogo.

Exemplos:

- Fogo
- Água
- Terra
- Ar

Campos atuais:

- `name`
- `life_bonus`
- `defense_bonus`
- `damage_bonus`
- `critical_chance_bonus`
- `dice_sides`

### CharacterClass

Representa o molde de uma classe de personagem.

Exemplos:

- Guerreiro
- Mago
- Ladino
- Guardião

Campos atuais:

- `name`
- `base_life`
- `base_physical_damage`
- `base_magic_damage`
- `base_armor`
- `base_magic_resistance`
- `base_critical_chance`
- `base_dice_sides`

### Character

Representa o personagem vivo dentro da run.

Ele combina:

- Nome do jogador
- Classe
- Elemento
- Vida atual

Exemplo:

```text
Paulo, Guerreiro de Fogo, 5/5 de vida
```

### EnemyClass

Representa o molde de um tipo de inimigo.

Exemplos:

- Goblin
- Esqueleto
- Lobo
- Cultista

### Enemy

Representa um inimigo vivo dentro de um combate.

Ele combina:

- Tipo de inimigo
- Elemento
- Vida atual

Exemplo:

```text
Goblin de Terra, 6/6 de vida
```

## 8. Por que separar Class de instância

`CharacterClass` e `EnemyClass` são definições fixas do catálogo do jogo.

`Character` e `Enemy` são objetos vivos, criados para uma run ou combate específico.

Isso evita problemas como alterar a vida base de todos os Goblins quando, na verdade, apenas um Goblin específico tomou dano.

Exemplo conceitual:

```text
EnemyClass = Goblin base
Enemy = este Goblin específico do combate atual
```

## 9. Catálogo do jogo

O catálogo guarda o conteúdo fixo do jogo.

Estrutura atual:

```text
app/domain/catalog/
  __init__.py
  characters.py
  constants.py
  elements.py
  enemys.py
```

Responsabilidades:

- `elements.py`: define Fogo, Água, Terra e Ar.
- `characters.py`: define classes jogáveis.
- `enemys.py`: define tipos de inimigos.
- `constants.py`: reúne dicionários de acesso como `ELEMENTS`, `CHARACTER_CLASSES` e `ENEMY_CLASSES`.

Observação: em inglês, o plural mais comum seria `enemies.py`. A renomeação pode ser feita depois, quando o projeto estiver mais estável.

## 10. Factories

As factories criam instâncias vivas a partir do catálogo.

Estrutura atual:

```text
app/domain/factories/
  __init__.py
  create_character.py
  create_enemy.py
```

Responsabilidades:

- `create_character.py`: cria um `Character` com classe, elemento e vida inicial.
- `create_enemy.py`: cria um `Enemy` com tipo, elemento e vida inicial.

As factories são importantes porque centralizam regras de criação.

Exemplo:

```text
vida inicial = vida base da classe + bônus de vida do elemento
```

## 11. Combate por dados

O combate pode ser baseado em turnos. Em cada turno, jogador e inimigo realizam ações.

### Fórmula inicial de ataque

```text
rolagem_de_acerto = d20 + bônus

se rolagem_de_acerto >= defesa_do_alvo:
    ataque acerta
senão:
    ataque erra
```

Como o modelo atual ainda não possui `defense` direto na classe, a primeira versão pode usar:

```text
defesa_do_alvo = armadura + bônus_defensivo_do_elemento
```

Depois, se fizer sentido, um campo `defense` pode ser adicionado separadamente de `armor`.

### Fórmula inicial de dano

```text
dano_base = rolagem_do_dado_elemental
dano_total = dano_base + dano_da_classe + bônus_de_dano_do_elemento
dano_final = max(1, dano_total - proteção_do_alvo)
```

Para ataque físico:

```text
dano_da_classe = base_physical_damage
proteção_do_alvo = base_armor
```

Para ataque mágico:

```text
dano_da_classe = base_magic_damage
proteção_do_alvo = base_magic_resistance
```

### Crítico

```text
chance_crítica = base_critical_chance + critical_chance_bonus_do_elemento

se d20 atingir a chance crítica:
    dano_final recebe bônus crítico
```

O cálculo exato do crítico pode ser simples no começo e crescer depois.

## 12. Atributos principais

| Atributo | Uso |
|---|---|
| `base_life` | Vida base de uma classe ou inimigo |
| `current_hp` | Vida atual durante uma run ou combate |
| `base_physical_damage` | Dano físico base |
| `base_magic_damage` | Dano mágico base |
| `base_armor` | Reduz dano físico |
| `base_magic_resistance` | Reduz dano mágico |
| `base_critical_chance` | Chance crítica base |
| `base_dice_sides` | Quantidade de lados do dado base |
| `life_bonus` | Vida extra fornecida pelo elemento |
| `defense_bonus` | Defesa extra fornecida pelo elemento |
| `damage_bonus` | Dano extra fornecido pelo elemento |
| `critical_chance_bonus` | Chance crítica extra fornecida pelo elemento |
| `dice_sides_bonus` | Quantidade de lados do dado elemental |

## 13. Bônus durante a run

Ao vencer uma sala, o jogador escolhe entre 2 ou 3 bônus. Esses bônus duram apenas durante a run.

Exemplos:

- +2 de dano físico
- +2 de dano mágico
- +5 de vida máxima
- +1 de armadura
- +1 de resistência mágica
- +2 de chance crítica
- Fogo causa dano adicional
- Água recupera vida ao vencer combate
- Terra reduz o primeiro dano recebido
- Ar aumenta a chance crítica após um erro

## 14. Tipos de bônus

### Bônus simples

Alteram números diretamente.

Exemplos:

- Mais vida
- Mais dano
- Mais armadura
- Mais resistência mágica
- Mais chance crítica

### Bônus condicionais

Funcionam apenas em certas situações.

Exemplos:

- Se estiver com menos de 30% de vida, ganha dano extra.
- Se derrotar um inimigo com crítico, recupera vida.
- Se errar um ataque, o próximo ataque ganha bônus.

### Bônus de alteração de regra

Mudam a forma como o jogo funciona.

Exemplos:

- Rolar dois dados e escolher o maior.
- Transformar dano excedente em escudo.
- Ataques de Fogo aplicam queimadura.
- Ataques de Água curam parte do dano causado.
- Ataques de Terra ignoram parte da armadura inimiga.
- Ataques de Ar podem atacar novamente em caso de crítico.

## 15. Inimigos

Os inimigos devem ser simples no começo, mas com comportamentos diferentes.

| Inimigo | Característica |
|---|---|
| Goblin | Fraco, agressivo e simples |
| Esqueleto | Pouca vida, mas mais resistente |
| Lobo | Ataque rápido e crítico alto |
| Cultista | Dano mágico e maldições |
| Ogro | Muita vida e dano físico alto |
| Mímico | Parece recompensa, mas vira combate |

Cada inimigo também pode receber um elemento, como:

```text
Goblin de Fogo
Esqueleto de Terra
Cultista de Água
Lobo de Ar
```

## 16. Chefes

Cada chefe deve testar um aspecto diferente do sistema.

### Chefe 1: O Campeão Quebrado

- Dano físico alto
- Testa armadura e vida
- Poucos efeitos especiais

### Chefe 2: A Bruxa dos Dados

- Altera rolagens
- Aplica maldições
- Testa controle de status

### Chefe 3: O Rei Sepultado

- Invoca inimigos
- Possui armadura alta
- Testa estratégia prolongada

## 17. Salas da run

Tipos iniciais:

- Combate comum
- Combate elite
- Chefe
- Recompensa
- Evento aleatório
- Descanso
- Loja

Exemplo de caminho:

```text
Sala 1: combate
Sala 2: recompensa
Sala 3: combate
Sala 4: evento
Sala 5: elite
Sala 6: descanso
Sala 7: chefe
```

## 18. Progressão entre runs

Mesmo perdendo, o jogador pode ganhar algum recurso permanente.

Exemplos:

- Experiência de classe
- Moedas permanentes
- Desbloqueio de novos elementos
- Desbloqueio de novas classes
- Pequenos upgrades passivos
- Novos bônus disponíveis nas próximas runs

Importante: a progressão permanente deve ajudar, mas não eliminar o desafio.

## 19. Dados que podem ser salvos

Para banco de dados, o projeto pode salvar:

- Jogadores
- Classes desbloqueadas
- Elementos desbloqueados
- Runs
- Escolhas feitas durante a run
- Inimigos enfrentados
- Bônus escolhidos
- Resultado final
- Dano causado e recebido
- Chefes derrotados

## 20. Modelo inicial de tabelas

| Tabela | Responsabilidade |
|---|---|
| `players` | Dados do jogador |
| `character_classes` | Classes disponíveis |
| `elements` | Elementos disponíveis |
| `enemy_classes` | Catálogo de tipos de inimigos |
| `runs` | Cada tentativa de jogo |
| `run_rooms` | Salas geradas em uma run |
| `run_encounters` | Combates da run |
| `bonuses` | Catálogo de bônus |
| `run_bonuses` | Bônus escolhidos na run |
| `combat_logs` | Registro das ações e rolagens |
| `player_unlocks` | Desbloqueios permanentes |
| `class_progression` | Experiência e upgrades por classe |

## 21. API possível com FastAPI

Mesmo sem visual, o jogo pode funcionar por API.

| Rota | Objetivo |
|---|---|
| `GET /catalog/classes` | Listar classes disponíveis |
| `GET /catalog/elements` | Listar elementos disponíveis |
| `GET /catalog/enemies` | Listar inimigos disponíveis |
| `POST /runs` | Criar nova run |
| `GET /runs/{id}` | Consultar estado atual |
| `POST /runs/{id}/choose-room` | Escolher próxima sala |
| `POST /runs/{id}/combat/action` | Executar ação de combate |
| `POST /runs/{id}/choose-bonus` | Escolher bônus após vitória |
| `POST /runs/{id}/abandon` | Abandonar run |
| `GET /players/{id}/history` | Ver histórico de runs |

## 22. Primeira versão jogável

O MVP deve ser pequeno.

### Conteúdo do MVP

- 2 classes
- 4 elementos
- 2 inimigos comuns
- 1 chefe
- 6 a 10 bônus
- 3 salas fixas no começo
- Combate por turnos
- Rolagem de acerto com d20
- Rolagem de dano pelo elemento
- Histórico simples da run

### Classes do MVP

- Guerreiro
- Mago

### Elementos do MVP

- Fogo
- Água
- Terra
- Ar

### Inimigos do MVP

- Goblin
- Esqueleto

## 23. Organização sugerida do código

Estrutura atual e recomendada para a fase inicial:

```text
app/
  __init__.py
  main.py
  domain/
    __init__.py
    entities.py
    dice.py
    combat.py
    catalog/
      __init__.py
      characters.py
      constants.py
      elements.py
      enemys.py
    factories/
      __init__.py
      create_character.py
      create_enemy.py
```

Estrutura futura quando a aplicação crescer:

```text
app/
  domain/
    entities.py
    dice.py
    combat.py
    bonuses.py
    errors.py
    catalog/
      characters.py
      elements.py
      enemies.py
      constants.py
    factories/
      create_character.py
      create_enemy.py
  application/
    start_run.py
    resolve_combat_action.py
    choose_bonus.py
  infrastructure/
    database.py
    models.py
    repositories.py
  api/
    routes.py
    schemas.py
  main.py
```

## 24. Regras importantes para o código

- Separar regra de jogo da API.
- Não colocar cálculo de combate direto nas rotas.
- Separar catálogo de instâncias vivas.
- Usar factories para criar `Character` e `Enemy`.
- Fazer o gerador de números aleatórios receber uma seed no futuro.
- Registrar cada rolagem importante.
- Criar testes para dados, combate, bônus e fim de run.
- Usar exceções específicas para ações inválidas.

## 25. Exceções de domínio

Exemplos:

- `RunNotFoundError`
- `RunAlreadyFinishedError`
- `InvalidCombatActionError`
- `NotPlayerTurnError`
- `BonusNotAvailableError`
- `InvalidElementError`
- `InvalidCharacterClassError`
- `InvalidEnemyClassError`
- `DeadCharacterCannotActError`

## 26. Logs úteis

Registrar:

- Início da run
- Classe e elemento escolhidos
- Sala gerada
- Início e fim de combate
- Rolagens de dados
- Dano causado
- Bônus escolhido
- Morte do jogador
- Vitória contra chefe
- Erros de regra

## 27. Próximo passo recomendado

Começar pelo motor do jogo sem banco e sem interface visual.

Primeira meta:

1. Finalizar catálogo de classes, elementos e inimigos.
2. Finalizar factories de personagem e inimigo.
3. Implementar rolagem de dados em `dice.py`.
4. Implementar um combate simples em `combat.py`.
5. Criar uma run fixa com 3 salas.
6. Só depois expor o fluxo básico com FastAPI.

Meta prática:

```text
Criar um Guerreiro de Fogo,
criar um Goblin de Terra,
executar um ataque,
registrar rolagem, acerto, dano e vida restante.
```

Depois disso, adicionar FastAPI, histórico em memória, banco de dados e progressão permanente.
