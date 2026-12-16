# Py Rogue - Norte do Jogo

## Ideia
Py Rogue sera um roguelite de combate por turnos feito em Python.

No inicio da run, o jogo sorteia 3 personagens e o jogador escolhe 1. Cada personagem combina `Classe + Elemento`, por exemplo: Guerreiro de Fogo, Mago de Gelo ou Ladino de Ar.

O jogo mistura dados, duas acoes por turno, habilidades sorteadas, melhorias temporarias de run e inimigos com intencoes visiveis. A ideia nao e criar um jogo de cartas tradicional: as "cartas" sao habilidades, como ataques, defesas, magias, tecnicas e melhorias.

## Objetivo do projeto
Criar um jogo pequeno, jogavel e expansivel para estudar:

- modelagem de dominio;
- orientacao a objetos;
- combate por regras;
- aleatoriedade controlada;
- testes automatizados;
- API e banco de dados em etapas futuras.
- PostgreSQL e SQLAlchemy em uma etapa posterior

O primeiro foco deve ser o motor do jogo, sem interface visual.

## Run
Fluxo inicial:

```text
1. Sortear 3 personagens.
2. Jogador escolhe 1.
3. Entrar na primeira area.
4. Vencer 3 combates comuns.
5. Enfrentar o boss da area.
```

Recompensas podem aparecer depois de combates ou areas: cura, melhoria de run, nova habilidade ou outro bonus temporario.

## Personagens
Classes iniciais:

| Classe | Estilo |
|---|---|
| Guerreiro | Vida, dano fisico e defesa |
| Mago | Dano magico e efeitos elementais |
| Ladino | Critico, velocidade e risco |
| Guardiao | Escudo, defesa e sobrevivencia |

Elementos iniciais:

| Elemento | Estilo |
|---|---|
| Fogo | Dano direto, queimadura e pressao ofensiva |
| Gelo/Agua | Defesa, controle, cura ou reducao de dano |
| Terra | Escudo, mitigacao e contra-ataque |
| Ar | Critico, acoes extras, esquiva e repeticao |

## Combate
Cada rodada segue este fluxo:

```text
1. Inimigos revelam intencoes.
2. Jogador recebe 2 acoes.
3. Jogo oferece 3 habilidades aleatorias.
4. Jogador gasta suas acoes.
5. Inimigos executam suas acoes.
6. Efeitos de fim de rodada sao resolvidos.
```

O jogador sempre tem:

- Ataque Basico;
- Escudo.

Cada habilidade custa 1 acao. Como o jogador tem apenas 2 acoes, a decisao deve ser importante: atacar, defender, usar uma habilidade forte ou investir em uma melhoria para a run.

## Dados
Os dados continuam sendo centrais.

```text
Acao escolhida define o efeito.
Dado define a forca do efeito.
Build modifica a rolagem ou o resultado.
```

Exemplos:

```text
Ataque Basico: 1d6 + dano do personagem
Escudo: 1d8 + defesa do personagem
Meteoro Azul: 2d6 + dano magico
Golpe Pesado: 1d12 + dano fisico
```

Uma acao nao deve simplesmente falhar e ser perdida. Rolagem baixa gera efeito fraco, rolagem alta gera efeito forte, e critico gera efeito extra.

## Habilidades
Habilidades aparecem como opcoes durante o combate.

Tipos principais:

- Uso unico: habilidade forte que desaparece depois de usada.
- Melhoria de run: custa uma acao, mas dura ate o fim da run.

Exemplos de uso unico:

- Meteoro Azul: causa 2d6 de dano magico.
- Golpe Pesado: causa 1d12 de dano fisico.
- Barreira de Terra: ganha 2d4 de escudo.
- Rajada de Ar: dano baixo, mas pode devolver 1 acao em critico.

Exemplos de melhoria:

- Chamas Crescentes: ataques de Fogo ganham +1 dano.
- Postura Defensiva: Escudo ganha +1d4 adicional.
- Mente Agil: primeiro critico de cada combate devolve 1 acao.
- Pele de Pedra: reduz todo dano recebido em 1.

A decisao principal deve ser:

```text
Uso dano agora para sobreviver
ou gasto uma acao ficando mais forte para o resto da run?
```

## Inimigos
Inimigos devem mostrar intencoes antes do jogador agir.

Exemplo:

```text
Goblin vai atacar: 1d6 + 2
Esqueleto vai ganhar escudo: 1d8 + 1
Cultista vai aplicar maldicao: proxima rolagem do jogador recebe -2
```

Perfis iniciais:

| Inimigo | Comportamento |
|---|---|
| Goblin | Agressivo e simples |
| Esqueleto | Defensivo, usa escudo |
| Lobo | Rapido, varios ataques fracos e critico |
| Cultista | Magia, maldicoes e controle |

Bosses devem ter padroes previsiveis e perigosos:

```text
Turno 1: ataque pesado
Turno 2: ganha escudo ou invoca ajuda
Turno 3: ataque em area
Turno 4: fica vulneravel ou prepara golpe forte
```

## Estado do jogo
Definicoes fixas:

- `CharacterClass`
- `Element`
- `EnemyClass`
- `Skill`

Estado vivo:

- `Character`
- `Enemy`
- `Combat`
- `Run`
- `ActiveModifier`

Estrutura sugerida:

```text
app/
  domain/
    entities/
      character.py
      enemy.py
      element.py
      skill.py
      run.py
      combat.py
    catalog/
      characters.py
      elements.py
      enemies.py
      skills.py
    factories/
      create_character.py
      create_enemy.py
    dice.py
    combat_engine.py
```

## MVP
Primeira versao jogavel:

- 3 personagens sorteados no inicio;
- 2 classes;
- 4 elementos;
- 4 inimigos comuns;
- 1 boss;
- ataque basico;
- escudo basico;
- 10 habilidades;
- 1 area com 3 combates comuns e 1 boss;
- log de rolagens, dano, escudo e vida.

Meta pratica:

```text
Sortear 3 personagens.
Escolher 1.
Entrar em combate contra um Goblin.
Revelar a intencao do Goblin.
Oferecer 3 habilidades.
Executar 2 acoes do jogador.
Resolver acao do inimigo.
Registrar o resultado.
```

## Regras importantes
- Dado deve influenciar ataque, defesa, cura e efeitos importantes.
- Inimigos devem ter intencoes visiveis.
- Escudo acumula durante o combate, mas zera ao fim dele.
- Habilidades oferecidas no turno somem se nao forem usadas.
- Melhorias de run permanecem ate o fim da run.
- Regra de jogo deve ficar separada de API, banco e interface.
- Toda rolagem importante deve ser registrada.

## Proximo passo
Implementar o combate minimo:

1. Adicionar escudo e acoes ao personagem.
2. Criar modelo de habilidade.
3. Criar ataque basico e escudo basico.
4. Criar intencao dos inimigos.
5. Criar um `Combat` que resolva turnos.
6. Criar uma run fixa com 1 area.
