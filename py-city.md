*PROJETO DE ESTUDO*

# Cidade em Equilíbrio

**Simulador gamificado de planejamento urbano**

Especificação de produto, regras de simulação, arquitetura, modelo de dados e roteiro de implementação

> **PROPOSTA CENTRAL O jogador parte de uma cidade-base, altera poucas decisões estratégicas e executa uma simulação de vários anos. O sistema calcula efeitos encadeados sobre orçamento, mobilidade, habitação, saúde, educação, meio ambiente e satisfação popular.**

*Versão 1.0 \| 15 de junho de 2026*

---

## 1. Resumo executivo

Cidade em Equilíbrio é um simulador de planejamento urbano no qual o usuário assume o papel de gestor municipal. Em vez de controlar cada cidadão ou prédio, ele toma um conjunto pequeno de decisões de alto impacto: define orçamento, aprova projetos, altera políticas e escolhe prioridades. O motor da aplicação projeta as consequências dessas escolhas ao longo do tempo.

O valor didático está na diferença entre uma interface simples e um domínio interno complexo. Uma execução combina dezenas de tabelas, regras encadeadas, transações, consultas agregadas, histórico imutável, tratamento de falhas e logs.

> **ESCOPO RECOMENDADO Começar com uma cidade pequena, cinco áreas de política pública e uma projeção de dez anos. Novos módulos entram somente depois que o ciclo completo de criar, editar, executar e comparar cenários estiver funcionando.**

## 2. Objetivos de aprendizagem

- Consolidar fundamentos de Python: tipos, coleções, funções, classes, módulos, iteradores e tipagem.
- Aplicar conceitos avançados: arquitetura em camadas, padrões de projeto, concorrência e tarefas assíncronas.
- Modelar um banco PostgreSQL relacional com relacionamentos 1:1, 1:N e N:N.
- Praticar SQLAlchemy 2, consultas complexas, transações, bloqueios, índices e migrações com Alembic.
- Construir uma API FastAPI pequena, consistente e bem documentada.
- Implementar exceções de domínio, recuperação de falhas e respostas HTTP padronizadas.
- Criar logs estruturados e rastrear uma simulação do início ao fim.
- Desenvolver testes unitários, de integração e de regras do motor de simulação.
## 3. Experiência do jogador

### 3.1 Ciclo principal

1. Selecionar uma cidade-base com população, orçamento, infraestrutura e problemas conhecidos.
1. Criar um cenário sem alterar os dados originais.
1. Distribuir orçamento e modificar políticas ou projetos.
1. Validar se o cenário é executável.
1. Executar a projeção por um período definido.
1. Receber o resultado, eventos, indicadores, nota e diagnóstico.
1. Comparar o cenário com a base ou com execuções anteriores.
### 3.2 Decisões disponíveis

| Área | Exemplos de decisões |
| --- | --- |
| Orçamento | Aumentar investimento em saúde, educação, transporte, habitação ou saneamento. |
| Tributação | Alterar impostos, incentivos e subsídios com impacto na receita e popularidade. |
| Infraestrutura | Construir escola, hospital, corredor de ônibus, parque, moradia ou estação de tratamento. |
| Políticas | Criar tarifa social, zoneamento, restrição de veículos, bolsa estudantil ou coleta seletiva. |
| Financiamento | Usar caixa, emitir dívida ou buscar parceria para executar projetos. |

### 3.3 Feedback gamificado

- Nota geral de 0 a 100, acompanhada de classificação narrativa.
- Painel por área: economia, mobilidade, saúde, educação, habitação, ambiente e confiança pública.
- Eventos positivos e negativos explicando relações de causa e efeito.
- Conquistas, como Cidade Verde, Mobilidade Eficiente ou Orçamento Responsável.
- Crises, como colapso hospitalar, congestionamento severo, déficit estrutural ou êxodo populacional.
- Comparação com a cidade-base e com o melhor cenário do próprio jogador.
## 4. Conceito de simulação

### 4.1 Escala temporal

Cada execução avança em ciclos anuais. Em cada ano, o motor lê o estado atual, aplica políticas e projetos, calcula capacidade dos serviços, resolve eventos, atualiza indicadores e persiste um retrato completo do período.

| Etapa | Responsabilidade |
| --- | --- |
| 1. Preparação | Congelar a versão do cenário e carregar os dados-base. |
| 2. Economia | Calcular receitas, despesas, dívida, emprego e atividade econômica. |
| 3. Demografia | Projetar nascimentos, mortes, migração e distribuição territorial. |
| 4. Serviços | Comparar demanda e capacidade de saúde, educação, saneamento e segurança. |
| 5. Mobilidade | Calcular viagens, capacidade, congestionamento e acesso. |
| 6. Ambiente | Atualizar emissões, resíduos, áreas verdes e riscos ambientais. |
| 7. Eventos | Avaliar condições e sortear eventos elegíveis com semente reproduzível. |
| 8. Avaliação | Gerar indicadores, pontuação, alertas e estado do próximo ciclo. |

### 4.2 Princípio das consequências encadeadas

Nenhuma decisão deve alterar apenas um indicador. Construir um corredor de ônibus, por exemplo, aumenta a capacidade de transporte e custa dinheiro; no médio prazo pode reduzir congestionamento, emissões e tempo de deslocamento, elevar acesso ao emprego e aumentar a atratividade dos bairros atendidos.

> **REGRA DE DESIGN Toda ação relevante deve possuir um custo imediato, um benefício esperado, efeitos colaterais e pelo menos uma condição que limite seu resultado.**

### 4.3 Fórmulas iniciais

As fórmulas devem ser simples no MVP, configuráveis e explicáveis ao jogador.

| Indicador | Fórmula simplificada |
| --- | --- |
| Cobertura de serviço | min(100, capacidade disponível / demanda × 100) |
| Pressão orçamentária | (despesa recorrente + serviço da dívida) / receita recorrente |
| Congestionamento | viagens motorizadas / capacidade efetiva da rede viária |
| Satisfação | média ponderada dos serviços - impostos - crises + confiança |
| Atratividade do bairro | empregos + serviços + mobilidade + ambiente - custo da moradia |
| Nota geral | indicadores ponderados - penalidades críticas + bônus de resiliência |

### 4.4 Estados finais

| Faixa | Resultado | Interpretação |
| --- | --- | --- |
| 85-100 | Cidade de referência | Crescimento equilibrado e serviços sustentáveis. |
| 70-84 | Planejamento sólido | Bom resultado, com problemas administráveis. |
| 50-69 | Equilíbrio frágil | A cidade funciona, mas acumula riscos importantes. |
| 30-49 | Crise urbana | Serviços falham e a confiança pública cai. |
| 0-29 | Colapso administrativo | Déficit, crises e perda severa de qualidade de vida. |

## 5. Áreas e regras do jogo

### Economia e orçamento

- Receitas por impostos, transferências e atividade econômica.
- Despesas de operação, manutenção, folha e projetos.
- Dívida, juros, limite de endividamento e risco fiscal.
- Empregos, empresas, renda média e desigualdade.
### População e habitação

- População por bairro, idade e faixa de renda.
- Migração influenciada por emprego, moradia e qualidade dos serviços.
- Oferta habitacional, ocupação irregular e custo médio da moradia.
- Densidade e regras de zoneamento.
### Mobilidade

- Demanda de viagens entre bairros e principais destinos.
- Capacidade de vias, ônibus e outros modos.
- Tempo médio de deslocamento, acesso a empregos e emissões.
- Manutenção e expansão da rede.
### Saúde e educação

- Demanda por faixa etária e território.
- Capacidade física, profissionais, qualidade e distância de acesso.
- Filas, evasão escolar e sobrecarga.
- Efeitos acumulados na produtividade e satisfação.
### Ambiente e saneamento

- Água, esgoto, resíduos, drenagem, poluição e áreas verdes.
- Riscos de enchente, seca e ondas de calor.
- Capacidade dos sistemas e custo de manutenção.
- Impacto sobre saúde, atratividade e resiliência.
## 6. Eventos e regras críticas

Eventos tornam cada execução narrativa, mas não devem ser totalmente aleatórios. Cada evento possui condições de elegibilidade, probabilidade, intensidade, duração e efeitos. Uma semente armazenada permite repetir exatamente a mesma execução.

| Evento | Condição provável | Efeitos possíveis |
| --- | --- | --- |
| Enchente | Drenagem baixa, impermeabilização alta e período chuvoso. | Danos, gasto emergencial, desabrigados e queda de mobilidade. |
| Surto de doença | Saneamento e cobertura de saúde insuficientes. | Aumento de demanda hospitalar, mortes e perda econômica. |
| Boom econômico | Infraestrutura, qualificação e confiança elevadas. | Empregos, receita e migração aumentam; moradia fica mais cara. |
| Protestos | Satisfação baixa, impostos altos ou desigualdade crescente. | Queda de confiança, atraso em projetos e pressão política. |
| Crise fiscal | Dívida e despesas recorrentes acima dos limites. | Juros maiores, cortes obrigatórios e projetos suspensos. |
| Reconhecimento ambiental | Emissões baixas, saneamento e áreas verdes elevados. | Bônus de reputação, turismo e confiança. |

## 7. Modelo de dados

O banco deve separar catálogo, estado da cidade, cenário, execução e resultado. Os dados-base permanecem imutáveis; cada versão do cenário registra decisões e sobrescritas. A execução gera seus próprios retratos anuais.

### 7.1 Grupos de tabelas

| Domínio | Tabelas principais |
| --- | --- |
| Acesso | users, roles, user_roles |
| Catálogo geográfico | cities, districts, zones, land_use_types |
| Demografia | population_groups, district_populations, migration_profiles |
| Economia | economic_sectors, businesses, employment_records, tax_types, city_revenues |
| Orçamento | budget_categories, city_budgets, budget_allocations, debts |
| Infraestrutura | infrastructure_types, infrastructure_assets, maintenance_records |
| Mobilidade | transport_modes, road_segments, transit_lines, transit_stops, travel_demands |
| Serviços | service_types, facilities, facility_capacities, service_demands |
| Habitação | housing_types, housing_stocks, housing_projects |
| Ambiente | environmental_indicators, sanitation_systems, risk_areas |
| Simulação | simulation_templates, scenarios, scenario_versions, decisions, projects, policies |
| Execução | simulation_runs, run_steps, run_events, yearly_snapshots |
| Resultados | indicator_definitions, indicator_results, scores, achievements, diagnostics |
| Operação | audit_logs, application_logs, outbox_events |

### 7.2 Relacionamentos centrais

- Uma cidade possui muitos bairros; um bairro pertence a uma cidade.
- Um bairro possui populações, estoques habitacionais, equipamentos, infraestrutura e indicadores.
- Um modelo de simulação referencia uma cidade-base e uma versão do conjunto de regras.
- Um cenário possui várias versões; somente versões congeladas podem ser executadas.
- Uma versão possui muitas decisões, políticas e projetos.
- Uma execução pertence a uma única versão e produz vários ciclos anuais.
- Cada ciclo produz resultados por indicador e pode produzir eventos.
- Uma conquista pode ser obtida por várias execuções e uma execução pode obter várias conquistas.
### 7.3 Entidades mais importantes

| Entidade | Campos essenciais | Observação |
| --- | --- | --- |
| scenario_versions | id, scenario_id, number, status, rule_set_version, created_at | Imutável depois de publicada. |
| decisions | id, version_id, decision_type, target_type, target_id, value | Representa apenas alterações do jogador. |
| simulation_runs | id, version_id, status, seed, years, started_at, finished_at | Controla a execução e seus estados. |
| yearly_snapshots | id, run_id, year_index, population, cash, debt, satisfaction | Resumo consistente de cada ciclo. |
| indicator_results | run_id, year_index, district_id, indicator_id, value | Permite análise global e territorial. |
| run_events | id, run_id, year_index, event_type_id, severity, payload | Payload JSONB apenas para detalhes variáveis. |
| audit_logs | id, user_id, action, entity_type, entity_id, before, after | Histórico administrativo e de alterações. |

### 7.4 Uso de JSONB

JSONB deve complementar, não substituir, o modelo relacional. É adequado para metadados de eventos, parâmetros raros de regras e diagnóstico detalhado. Campos usados em filtros, relacionamentos ou agregações frequentes devem permanecer em colunas tipadas.

## 8. Consultas complexas para estudo

- Comparar a evolução anual de todos os indicadores entre duas execuções.
- Encontrar bairros onde população cresceu, mas a capacidade de serviços caiu.
- Calcular o custo acumulado de um projeto, incluindo manutenção e financiamento.
- Identificar quais decisões tiveram correlação com a maior variação de satisfação.
- Listar os três gargalos mais graves de cada ano usando funções de janela.
- Calcular percentis de tempo de deslocamento por faixa de renda.
- Detectar cidades com dívida sustentável no curto prazo, mas déficit estrutural no longo prazo.
- Produzir ranking ponderado de cenários com desempate por resiliência fiscal.
- Gerar série histórica por bairro usando CTE recursiva ou funções de janela.
- Encontrar eventos cuja combinação levou a uma crise, usando agregações e filtros temporais.
## 9. Arquitetura da aplicação

A arquitetura sugerida separa entrada HTTP, regras de negócio, persistência e motor de cálculo. FastAPI não deve conter regras urbanas diretamente nas rotas.

| Camada | Responsabilidade |
| --- | --- |
| API | Rotas, autenticação, validação de entrada e tradução de erros. |
| Aplicação | Casos de uso: criar cenário, publicar versão, executar e comparar. |
| Domínio | Entidades, políticas, fórmulas, invariantes e exceções de negócio. |
| Simulação | Orquestração anual, calculadores por área e resolução de eventos. |
| Persistência | Modelos SQLAlchemy, repositórios, transações e consultas. |
| Infraestrutura | Configuração, logs, métricas, tarefas e integração com PostgreSQL. |

Estrutura de pastas sugerida:

- app/api/ - rotas, dependências e handlers HTTP
- app/application/ - casos de uso e DTOs
- app/domain/ - entidades, regras, exceções e interfaces
- app/simulation/ - motor, etapas, calculadores e eventos
- app/infrastructure/database/ - SQLAlchemy, sessões e repositórios
- app/infrastructure/logging/ - configuração e contexto dos logs
- app/models/ e app/schemas/ - modelos persistentes e contratos Pydantic
- alembic/ - migrações
- tests/unit/ e tests/integration/ - testes
## 10. API proposta

| Método e rota | Objetivo |
| --- | --- |
| GET /templates | Listar cidades-base disponíveis. |
| GET /templates/{id} | Exibir situação inicial, problemas e regras. |
| POST /scenarios | Criar cenário a partir de um modelo. |
| POST /scenarios/{id}/versions | Criar uma nova versão editável. |
| PUT /versions/{id}/decisions | Substituir o conjunto de decisões. |
| POST /versions/{id}/validate | Validar orçamento, dependências e limites. |
| POST /versions/{id}/publish | Congelar a versão para execução. |
| POST /versions/{id}/runs | Iniciar uma simulação. |
| GET /runs/{id} | Consultar estado e progresso. |
| GET /runs/{id}/results | Obter indicadores, eventos e diagnóstico. |
| GET /runs/compare?left=&right= | Comparar duas execuções. |

## 11. Execução e consistência

### 11.1 Estados da execução

Fluxo: pending → validating → running → completed. Falhas levam a failed; cancelamentos autorizados levam a cancelled. Transições inválidas devem gerar exceções de domínio.

### 11.2 Estratégia inicial

- No primeiro MVP, executar de forma síncrona para facilitar depuração.
- Persistir progresso e resultados por ciclo dentro de transações curtas.
- Usar bloqueio otimista para impedir duas execuções da mesma versão quando não permitido.
- Posteriormente mover o processamento para worker, mantendo o mesmo caso de uso.
- Registrar uma chave de idempotência para evitar execuções duplicadas.
- Salvar seed, versão das regras e parâmetros para permitir reprodução.
## 12. Tratamento de erros

| Categoria | Exemplos | Resposta |
| --- | --- | --- |
| Validação | Orçamento negativo, anos fora do limite. | 422 com campos inválidos. |
| Domínio | Versão não publicada, projeto incompatível. | 409 com código estável. |
| Não encontrado | Cenário ou execução inexistente. | 404. |
| Concorrência | Versão alterada por outro processo. | 409 e orientação para recarregar. |
| Infraestrutura | Banco indisponível ou timeout. | 503 sem expor detalhes internos. |
| Falha do motor | Regra inconsistente ou cálculo impossível. | Execução failed e diagnóstico interno. |

Exceções de domínio sugeridas:

- ScenarioNotFoundError
- ScenarioVersionImmutableError
- InvalidBudgetAllocationError
- ProjectDependencyError
- SimulationAlreadyRunningError
- InvalidRunTransitionError
- RuleCalculationError
## 13. Logs, auditoria e observabilidade

Os logs devem ser estruturados em JSON e possuir contexto suficiente para reconstruir a execução sem registrar segredos ou dados pessoais desnecessários.

| Campo | Uso |
| --- | --- |
| request_id | Relacionar todas as mensagens de uma requisição. |
| user_id | Identificar o autor da ação quando autenticado. |
| scenario_id/version_id | Rastrear a origem dos dados. |
| run_id | Relacionar todo o processamento da simulação. |
| step/year | Localizar a etapa e o ciclo que falharam. |
| duration_ms | Medir desempenho da API e dos calculadores. |
| error_code | Agrupar falhas conhecidas sem depender da mensagem. |

Auditoria é diferente de log técnico: decisões publicadas, mudanças de estado, cancelamentos e alterações administrativas devem ser gravados em audit_logs de forma consultável.

## 14. Estratégia de testes

| Tipo | Cobertura |
| --- | --- |
| Unitário | Fórmulas, regras, transições de estado e eventos isolados. |
| Propriedade | Invariantes: população não negativa, nota entre 0 e 100, soma orçamentária válida. |
| Integração | Repositórios, transações, constraints e consultas PostgreSQL. |
| API | Contratos, autenticação, códigos HTTP e handlers de exceção. |
| Reprodutibilidade | Mesma seed e mesmos dados produzem o mesmo resultado. |
| Cenário dourado | Pequena cidade com resultados conhecidos para detectar regressões. |
| Desempenho | Tempo e memória para múltiplos bairros e anos. |

## 15. Docker e ambiente local

- Container da API FastAPI.
- Container PostgreSQL com volume persistente e healthcheck.
- Container opcional para worker quando a execução se tornar assíncrona.
- Arquivo .env.example sem credenciais reais.
- Migrações Alembic executadas explicitamente, sem criação automática de tabelas em produção.
- Dados iniciais carregados por comando idempotente de seed.
> **POSTGRESQL O projeto é relacional. Recursos como JSONB, índices GIN e materialized views podem ser explorados, mas o núcleo deve usar tabelas normalizadas, constraints, foreign keys e transações.**

## 16. Roteiro de implementação

| Fase | Entrega | Aprendizado principal |
| --- | --- | --- |
| 1 | Projeto, Docker, PostgreSQL, FastAPI e healthcheck. | Ambiente e configuração. |
| 2 | Usuários, modelos-base, bairros e dados iniciais. | SQLAlchemy e migrations. |
| 3 | Cenários, versões e decisões. | Relacionamentos e transações. |
| 4 | Motor com orçamento, população e serviços. | Domínio e testes unitários. |
| 5 | Indicadores, nota e diagnóstico. | Consultas e agregações. |
| 6 | Mobilidade, ambiente e eventos. | Regras encadeadas e reprodução. |
| 7 | Comparação de execuções e ranking. | CTEs, janelas e desempenho. |
| 8 | Logs, auditoria e erros completos. | Observabilidade e resiliência. |
| 9 | Worker assíncrono opcional. | Concorrência e idempotência. |

## 17. Escopo do MVP

O MVP deve conter:

- Uma cidade-base com 5 bairros.
- Projeção de 10 anos.
- Cinco áreas: orçamento, população, habitação, saúde/educação e mobilidade.
- Dez decisões configuráveis.
- Cinco tipos de projeto.
- Oito indicadores e uma nota geral.
- Cinco eventos condicionais.
- Criação, publicação, execução e comparação de cenários.
- Testes das regras principais e logs estruturados.
Ficam fora do MVP:

- Mapa interativo detalhado.
- Simulação individual de cidadãos.
- Multiplayer, ranking público e economia em tempo real.
- Inteligência artificial para tomar decisões.
- Modelos científicos de tráfego ou epidemiologia.
## 18. Critérios de sucesso

- Uma execução completa pode ser reproduzida com os mesmos dados e seed.
- O usuário entende por que recebeu determinada nota.
- Nenhuma versão publicada pode ser alterada.
- Falhas não deixam resultados parciais marcados como concluídos.
- Consultas de comparação não dependem de processamento manual fora do banco.
- Logs permitem localizar rapidamente uma falha por run_id.
- O MVP possui cobertura automatizada das regras críticas.
## 19. Riscos técnicos e decisões

| Risco | Resposta proposta |
| --- | --- |
| Regras complexas demais no início | Manter fórmulas simples, documentadas e versionadas. |
| Resultados difíceis de explicar | Persistir contribuições e penalidades de cada indicador. |
| Banco excessivamente genérico | Usar tabelas tipadas para o núcleo e JSONB apenas nas bordas. |
| Execuções longas | Medir por etapa; otimizar antes de introduzir processamento distribuído. |
| Aleatoriedade impede testes | Sempre armazenar seed e permitir eventos determinísticos. |
| Muitos CRUDs sem valor | Expor apenas operações ligadas ao ciclo do cenário. |

## 20. Próxima definição recomendada

Antes de começar o código, deve ser criada a especificação da primeira cidade-base. Ela precisa definir os cinco bairros, população, orçamento, infraestrutura, problemas iniciais, dez decisões e resultados esperados. Esse pequeno conjunto funcionará como cenário dourado dos testes e impedirá que o modelo cresça sem uma experiência jogável.

> **PRIMEIRO MARCO JOGÁVEL Criar um cenário, mover 10% do orçamento de uma área para outra, executar dez anos e receber uma nota acompanhada de três explicações objetivas.**
