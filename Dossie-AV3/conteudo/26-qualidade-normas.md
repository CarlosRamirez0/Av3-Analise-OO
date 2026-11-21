# Plano de qualidade e aplicação das referências

> Critérios observáveis ligados aos modelos e documentos da PPI

## ISO/IEC 25010:2023 — qualidade do produto modelado

As características abaixo orientam requisitos, regras e decisões de modelagem. A evidência é verificável nos artefatos conceituais; não representa medição de um sistema implementado.

| Característica selecionada | Aplicação na PPI | Critério de avaliação | Artefatos/evidência |
| --- | --- | --- | --- |
| Adequação funcional | Cobrir painel administrativo, vínculo, ciclo de vida da agenda, histórico mínimo e lista de espera | Cada objetivo do escopo tem requisito, caso de uso e critério de aceite correspondente | Requisitos: p. 19–21; casos de uso e especificações: p. 27–40; máquina de estados: p. 63–65; matriz: p. 93–99 |
| Eficiência de desempenho | Identificar consultas que serão frequentes, sem prometer latência sem ambiente definido | Dicionário/mapeamento identifica FKs e índices candidatos para login, agenda por profissional/cliente, conflitos e ofertas ativas; limites numéricos dependem de carga e ambiente definidos | DER: p. 74–81; dicionário e mapeamento: p. 82–88; índices físicos pertencem ao detalhamento técnico da implementação |
| Compatibilidade | Isolar a integração de notificações por contrato | A agenda depende de interface de notificação; falha ou substituição do provedor não muda o estado persistido do agendamento | Pacotes: p. 66–67; componentes: p. 68–69; implantação: p. 70–73; sequências de agendamento e lista de espera: p. 51–54 |
| Capacidade de interação | Tornar claros os resultados de autorização, conflito, recusa e expiração | Fluxos de sucesso e de recusa informam o resultado sem expor se uma conta existe, sem revelar token e sem oferecer confirmação ambígua | Histórias e critérios de aceite: p. 25–26; sequências de autenticação, agendamento, lista de espera e cadastro: p. 49–56 |
| Confiabilidade | Proteger estados e reservas contra inconsistência e concorrência | Estados inválidos são recusados; confirmação da oferta revalida conflito; falha de notificação não desfaz reserva; conversão é atômica na implementação futura | Regras de negócio: p. 22–24; sequências de agendamento e lista de espera: p. 51–54; máquina de estados: p. 63–65 |
| Segurança | Aplicar autenticação, autorização por tipo fixo de conta e contexto, minimização e auditoria | Cada operação crítica verifica regra de autorização; acesso profissional ao histórico exige vínculo ativo; senha e token são armazenados apenas como verificadores; registro de atendimento não contém narrativa clínica | Requisitos RNF-001/002/003: p. 19–21; UC-11/12: p. 33–40; sequências de autenticação, cadastro e gestão de contas: p. 49–50 e 56–59; DER: p. 74–81; dicionário: p. 82–88 |
| Manutenibilidade | Organizar responsabilidades e propagar mudanças | Cada dependência arquitetural tem contrato/responsável e os itens significativos mantêm rastreabilidade entre requisito, caso, modelo e persistência | Pacotes: p. 66–67; componentes: p. 68–69; matriz: p. 93–99 |
| Flexibilidade | Permitir evolução sem subtipos artificiais nem dependência de provedor | Novas áreas de atuação são dados configuráveis; notificação é substituível por interface; lista de espera fica separada do agendamento até a conversão | Classes: p. 41–46; pacotes: p. 66–67; componentes: p. 68–69; RNF-007: p. 19–21 |
| Segurança operacional | Reconhecer perigos de exposição e indisponibilidade nas decisões | O modelo registra negação, minimiza auditoria, restringe link à oferta, explicita riscos e não reivindica proteção comprovada sem teste/implantação | Regras de negócio: p. 22–24; sequência da lista de espera: p. 53–54; máquina de estados: p. 63–65; dificuldades, riscos e decisões: p. 106–108 |

## ISO/IEC 25019:2023 — qualidade em uso

Uma avaliação conceitual por cenários pode considerar participantes representativos (administrador, psicólogo e atendente). Os aspectos observáveis são conclusão ou bloqueio da tarefa, passos/tempo, dúvidas/erros e exposição indevida. Cenários: localizar a própria agenda; negar acesso após encerramento do vínculo; registrar preferência; responder a uma oferta expirada; concluir cadastro administrativo sem inserir conteúdo clínico. A avaliação considera eficácia, eficiência, satisfação e mitigação de risco. O dossiê define cenários, mas não contém resultados de participantes nem comprova qualidade em uso.

## ISO/IEC/IEEE 29148:2018 — requisitos

Aplicação: estruturar requisitos identificados, verificáveis e rastreáveis, com critérios de aceite e separação entre necessidades funcionais, qualidades e regras. Evidência: requisitos (RF/RNF), p. 19–21; regras de negócio, p. 22–24; histórias e critérios de aceite, p. 25–26; especificações dos casos de uso, p. 33–40; matriz de rastreabilidade, p. 93–99. A matriz relaciona RF a casos e critérios e RNF a cenários e evidências; decisões operacionais abertas aparecem como tais.

## ISO/IEC/IEEE 42010:2022 e UML 2

A organização por pontos de vista relaciona stakeholders, preocupações e representações: contexto cobre fronteira e integrações; casos de uso mostram objetivos e responsabilidades; classes/DER tratam domínio e persistência; sequências, atividade e estados cobrem comportamento; pacotes, componentes e implantação mostram estrutura e ambiente propostos. Evidências: visão e escopo, p. 9–11; glossário e atores, p. 16–18; diagrama de contexto, p. 12–13; casos de uso e especificações, p. 27–40; diagramas de classes a persistência, p. 41–88, incluindo sequências, atividade e estados, p. 49–65. Cada artefato tem finalidade, leitura e rastreabilidade. UML 2, conforme ISO/IEC 19505-2:2012, fornece a notação para atores, casos, classes, objetos, interações, atividades, estados e arquitetura. Os desenhos são modelos conceituais da solução definida no README, não especificações de tecnologia implementada.

## ISO/IEC/IEEE 12207:2026 e família ISO/IEC 330xx

ISO/IEC/IEEE 12207:2026 organiza a discussão do ciclo de vida: concepção/modelagem nesta entrega; implementação e integração como trabalho futuro; operação, manutenção e retirada como preocupações que precisam de decisões posteriores. Evidência: ciclo de vida do processo, p. 100–102, relaciona processo, objetivo, atividades, produto, evidência, situação e melhoria. A família ISO/IEC 330xx orienta a autoavaliação simplificada do processo, sem alegar avaliação formal ou certificação. A PPI permanece uma proposta de modelagem, sem código, banco implantado ou medição operacional.

## Referências históricas e limite de conformidade

ISO/IEC 9126-1:2001 é uma referência histórica retirada. A família SQuaRE foi estruturada para requisitos e avaliação de qualidade; a edição ISO/IEC 25010:2011 cancelou e substituiu a ISO/IEC 9126-1, e a edição 2023 fornece o modelo de qualidade do produto aplicado neste trabalho. ISO/IEC 15504 também é referência histórica retirada: a família ISO/IEC 330xx revisa, substitui e amplia partes dessa série para avaliação de processo. A equipe usa as normas atuais indicadas no enunciado e cita as anteriores apenas para explicar essa evolução. Fontes oficiais consultadas: ISO/IEC 25010:2023, https://www.iso.org/standard/78176.html; texto ISO/IEC 25010:2011 sobre a substituição da 9126-1, https://www.iso.org/obp/ui/?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A25010%3Aed-1%3Av1%3Aen; ISO/IEC 33001:2015, https://www.iso.org/standard/54175.html. A seleção acima aplica conceitos aos artefatos do trabalho acadêmico; não declara conformidade integral, certificação, segurança comprovada, desempenho medido nem avaliação de software implantado.
