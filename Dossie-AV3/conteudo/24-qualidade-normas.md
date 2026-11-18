# Plano de qualidade e aplicação das referências

> Critérios observáveis, não lista decorativa

## ISO/IEC 25010:2023 — produto

| Característica selecionada | Critério/evidência no modelo |
| --- | --- |
| Adequação funcional | Todos os objetivos do escopo têm caso e critério de aceite rastreável |
| Eficiência de desempenho | Acesso por FK/índices e consultas de agenda são identificados; limiar depende de carga acordada |
| Compatibilidade | Interface de notificação isolada por contrato; falha externa não altera reserva |
| Capacidade de interação | Conflito, recusa e confirmação aparecem nos fluxos com mensagens claras |
| Confiabilidade | Estados inválidos recusados; oferta e agenda revalidam concorrência |
| Segurança | Autenticação, autorização por papel/vínculo, negação padrão e auditoria modeladas |
| Manutenibilidade | Responsabilidades coesas; dependências e matriz rastreáveis |
| Flexibilidade | Áreas configuráveis; adaptador externo substituível; inovação isolada |
| Proteção operacional | Riscos de vazamento, acesso indevido e falha de notificação reconhecidos |

## Qualidade em uso — ISO/IEC 25019:2023

Avaliar eficácia (tarefas concluídas sem violar acesso), eficiência (esforço para agendar/administrar), satisfação (clareza de fluxos) e mitigação de risco em cenários representativos. A equipe deve definir participantes e método; não afirmar resultados sem avaliação realizada.

## Requisitos e arquitetura

ISO/IEC/IEEE 29148:2018 orienta identificação, qualidade e rastreabilidade de requisitos. ISO/IEC/IEEE 42010:2022 orienta stakeholders, preocupações e views de arquitetura; este dossiê relaciona atores, segurança, integração e implantação. UML 2 conforme ISO/IEC 19505-2:2012 orienta notação dos diagramas.

## Ciclo de vida e processo

ISO/IEC/IEEE 12207:2026 organiza a discussão de concepção, desenvolvimento futuro, operação, manutenção e retirada. Família ISO/IEC 330xx orienta autoavaliação simplificada baseada em evidências, sem alegar certificação. ISO/IEC 9126-1:2001 e ISO/IEC 15504 são citadas apenas como referências históricas retiradas, conforme o enunciado.

## Limite da avaliação

O grupo avalia a qualidade do modelo e do próprio processo de modelagem, não um software implantado. Definir métricas numéricas de desempenho e resultados de uso somente após especificar ambiente e executar avaliação.
