# Revisão de conformidade com AV3-AOO.pdf

**Referência:** enunciado original em `../AV3-AOO.pdf`  
**Escopo da revisão:** inventário e conteúdo extraível dos PDFs, fontes DOT e desenhos definidos no gerador, estrutura de pastas e alinhamento com critérios explícitos do enunciado. Esta revisão não substitui validação pelo grupo/docente nem comprova execução do processo ou gravação do vídeo.

## Resultado resumido

O dossiê cobre a maioria dos tópicos exigidos e mantém uma solução única (PPI) entre requisitos, casos de uso, diagramas, persistência e qualidade. A revisão encontrou **itens a corrigir antes da entrega** para atender integralmente aos critérios: fidelidade entre fontes editáveis e diagramas exportados; completude notacional do diagrama de classes; explicitação de partições/responsabilidades no diagrama de atividades; e entregáveis que dependem de dados e trabalho real da equipe (relatório final e vídeo).

## Conferência por critério

| Critério do enunciado | Situação | Evidência / lacuna |
|---|---|---|
| Visão, contexto, problema, objetivos, fronteiras e premissas | Atende parcialmente | `02-visao-escopo.pdf` contém visão, fronteira, premissas e stakeholders; reforçar os objetivos explícitos e restrições do projeto numa seção claramente identificada. |
| Glossário, stakeholders e atores | Atende | `03-glossario-atores.pdf` define os quatro cargos, os limites de acesso e o cliente como conta autenticada associada a perfil próprio. |
| RF, RNF, RN, histórias/especificações e critérios verificáveis | Atende parcialmente | PDFs `03` a `06` existem, têm IDs e critérios. Revisar cobertura de cada RF/RNF/RN contra os casos e garantir que cada aceite gere um teste conceitual identificável na matriz. |
| Casos de uso e especificações completas | Atende parcialmente | `09` e `06` cobrem casos; verificar objetivamente pré/pós-condições, exceções e rastreabilidade de todos UC-01…UC-10. Há agrupamentos/resumos, não uma tabela de conferência por caso. |
| Contexto, casos de uso, objetos, comunicação, pacotes, componentes, implantação e DER | Atende parcialmente | Os PDFs individuais existem. Conferir relações UML e cardinalidades visualmente e harmonizar as fontes editáveis com as figuras finais. |
| Classes com atributos, operações, visibilidade, tipos, associações e multiplicidades | **Não atende integralmente** | `10-diagrama-classes.pdf` não apresenta visibilidade e tipos completos para todos atributos/operações e associações; faltam indicações consistentes de composição/agregação/generalização, exigidas quando aplicáveis. Revisar multiplicidades e rótulos sobrepostos. |
| Pelo menos três sequências de casos críticos | Atende | Existem sequências de autenticação, agendamento, lista de espera, cadastro de cliente e gerenciamento administrativo de contas. Conferir que cada mensagem tenha operação/responsabilidade correspondente no modelo de classes. |
| Atividades com decisões, paralelismo e responsabilidades | **Atende parcialmente** | `18-diagrama-atividades.pdf` mostra decisões e recusas, mas não explicita partições/swimlanes nem paralelismo; acrescentar responsabilidades dos atores/serviços e paralelismo apenas se existir no processo modelado. |
| Estados com eventos/condições/ações coerentes | Atende parcialmente | `19-maquina-estados.pdf` descreve ciclo da oferta e exceções. Revisar que cada transição nomeie evento e, quando necessário, condição/ação; estados `ENVIADA` e `OFERTADA` precisam ter distinção operacional inequívoca. |
| Persistência, PK/FK/UNIQUE/NOT NULL, dicionário, ORM, herança, N:M, integridade e normalização | Atende parcialmente | `23` e `24` cobrem DER e mapeamento. Completar origem/sensibilidade de cada campo e tornar obrigatoriedade condicional do token coerente entre RN-009, DER e dicionário. Conferir FK/cardinalidades e colunas de auditoria. |
| OO: abstração, encapsulamento, coesão, acoplamento, herança, polimorfismo, composição e SOLID | **Lacuna** | O dossiê discute coesão/acoplamento e justifica não usar herança, mas não demonstra sistematicamente encapsulamento, composição, polimorfismo e SOLID com exemplos do próprio modelo. Adicionar uma seção explícita com decisões justificadas, inclusive quando um princípio não se aplica. |
| Normas aplicadas, qualidade ISO 25010 com pelo menos cinco características e ISO 25019 | Atende parcialmente | `26` cobre nove características e qualidade em uso e lista aplicações das referências. Definir critérios mensuráveis/observáveis por característica; acrescentar bibliografia/referências completas e explicar a evolução ISO 9126-1 → SQuaRE e ISO 15504 → 330xx, sem apresentar normas retiradas como atuais. |
| Processo/autoavaliação com quadro solicitado e evidências | Atende parcialmente | `27` contém quadro com processo, objetivo, atividades, produto/evidência, situação e melhoria. Situações ainda são iniciais/pendentes; a equipe deve substituir por evidência real, controle de versão, gestão de mudanças, validação e lições aprendidas. |
| Matriz requisito–caso–classe–interação–persistência–qualidade–teste conceitual | Atende parcialmente | `25` relaciona RF/RNF, casos, classes/interação, persistência e aceite; a coluna não identifica casos de teste conceitual como IDs/procedimentos. Incluir teste/cenário explícito e conferir todos os elementos órfãos. |
| Conclusão, limitações, referências e anexos | **Lacuna** | Não há artefato claramente identificado como conclusão geral do dossiê nem lista bibliográfica completa. `29` registra decisões e limitações; adicionar conclusão e referências no pacote final. |
| Editáveis, repositório, relatório individual e pitch | **Pendente da equipe** | Fontes DOT alimentam os diagramas renderizados pelo Graphviz; outros desenhos são definidos no gerador ReportLab. O relatório `28` contém placeholders. Não foi fornecido vídeo nem evidência de participação de dois alunos. |
| Capa, resumo e identificação dos integrantes | Pendente | PDFs independentes foram solicitados para os tópicos; para entrega, consolidar índice/capa e identificação da equipe, sem deixar placeholders. |

## Problemas de consistência a tratar primeiro

1. **Fontes editáveis têm mecanismos distintos.** Diagramas Graphviz devem ser atualizados nos DOT ativos; desenhos ReportLab devem ser atualizados na função `diagram()` do gerador. Conferir a exportação final depois de cada mudança.
2. **Modelo de classes insuficientemente especificado.** Completar visibilidade (`+`, `-`, `#` quando aplicável), tipos, operações e multiplicidades; incluir somente relações de composição, agregação ou generalização justificadas pelo domínio.
3. **Atividades e rastreabilidade.** Acrescentar responsabilidades/partições ao fluxo e um identificador de teste conceitual para cada requisito/critério de aceite na matriz.
4. **Princípios OO.** Relacionar cada princípio pedido a evidência nomeada (classe, relação, contrato ou operação) e explicar escolhas de não aplicação.
5. **Pacote final.** Completar conclusão, referências, integrantes, relatório de atuação real e vídeo-pitch com participação mínima de duas pessoas.

## O que foi verificado nesta revisão

- O enunciado `AV3-AOO.pdf` foi lido nas 13 páginas e usado como checklist.
- Foram inventariados os PDFs, as fontes DOT ativas, o README, o gerador e a organização de pastas. Fontes duplicadas ou não usadas foram removidas posteriormente.
- Os PDFs cobrem requisitos e regras, casos de uso, diagramas, persistência, rastreabilidade, qualidade, processo, relatório/pitch e dificuldade/decisões.
- A presença de um arquivo não foi considerada prova automática de que seu conteúdo atende integralmente ao critério.
