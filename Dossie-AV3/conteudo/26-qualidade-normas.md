# Plano de qualidade e aplicação das referências

> Critérios observáveis ligados aos modelos e documentos da PPI

## ISO/IEC 25010:2023 — qualidade do produto modelado

As características abaixo orientam requisitos, regras e decisões de modelagem. A evidência é verificável nos artefatos conceituais; não representa medição de um sistema implementado.

| Característica selecionada | Aplicação na PPI | Critério de avaliação | Artefatos/evidência |
| --- | --- | --- | --- |
| Adequação funcional | Cobrir painel administrativo, vínculo, ciclo de vida da agenda, histórico mínimo e lista de espera | Cada objetivo do escopo tem requisito, caso de uso e critério de aceite correspondente | 04-requisitos, 07-especificacoes-casos-uso, 19-maquina-estados, 25-matriz-rastreabilidade |
| Eficiência de desempenho | Identificar consultas que serão frequentes, sem prometer latência sem ambiente definido | Dicionário/mapeamento identifica FKs e índices candidatos para login, agenda por profissional/cliente, conflitos e ofertas ativas; limites numéricos ficam pendentes de carga acordada | 23-der-logico, 24-dicionario-mapeamento; decisão de índices físicos pendente |
| Compatibilidade | Isolar a integração de notificações por contrato | A agenda depende de interface de notificação; falha ou substituição do provedor não muda o estado persistido do agendamento | 20-diagrama-pacotes, 21-diagrama-componentes, 22-diagrama-implantacao, sequência 13/14 |
| Capacidade de interação | Tornar claros os resultados de autorização, conflito, recusa e expiração | Fluxos de sucesso e de recusa informam o resultado sem expor se uma conta existe, sem revelar token e sem oferecer confirmação ambígua | 06-historias-aceite, 12-sequencia-autenticacao, 13-sequencia-agendamento, 14-sequencia-lista-espera, 15-sequencia-cadastro-cliente |
| Confiabilidade | Proteger estados e reservas contra inconsistência e concorrência | Estados inválidos são recusados; confirmação da oferta revalida conflito; falha de notificação não desfaz reserva; conversão é atômica na implementação futura | 05-regras-negocio, 13-sequencia-agendamento, 14-sequencia-lista-espera, 19-maquina-estados |
| Segurança | Aplicar autenticação, autorização por tipo fixo de conta e contexto, minimização e auditoria | Cada operação crítica verifica regra de autorização; acesso profissional ao histórico exige vínculo ativo; senha e token são armazenados apenas como verificadores; registro de atendimento não contém narrativa clínica | 04-requisitos RNF-001/002/003, UC-11/12, 12-sequencia-autenticacao, 15-sequencia-cadastro-cliente, 16-sequencia-gerenciar-contas, 23-der-logico, 24-dicionario-mapeamento |
| Manutenibilidade | Organizar responsabilidades e propagar mudanças | Cada dependência arquitetural tem contrato/responsável e os itens significativos mantêm rastreabilidade entre requisito, caso, modelo e persistência | 20-diagrama-pacotes, 21-diagrama-componentes, 25-matriz-rastreabilidade |
| Flexibilidade | Permitir evolução sem subtipos artificiais nem dependência de provedor | Novas áreas de atuação são dados configuráveis; notificação é substituível por interface; lista de espera fica separada do agendamento até a conversão | 10-diagrama-classes, 20-diagrama-pacotes, 21-diagrama-componentes, RNF-007 |
| Segurança operacional | Reconhecer perigos de exposição e indisponibilidade nas decisões | O modelo registra negação, minimiza auditoria, restringe link à oferta, explicita riscos e não reivindica proteção comprovada sem teste/implantação | 05-regras-negocio, 14-sequencia-lista-espera, 19-maquina-estados, 29-dificuldade-e-decisoes |

## ISO/IEC 25019:2023 — qualidade em uso

Aplicar uma avaliação conceitual por cenários com participantes representativos (administrador, psicólogo e atendente), após validar o roteiro com o grupo. Para cada cenário, registrar: tarefa concluída ou bloqueada, passos/tempo observados, dúvidas ou erros e ocorrência de exposição indevida. Cenários mínimos: localizar agenda própria; negar acesso após encerramento do vínculo; registrar preferência; responder a uma oferta expirada; concluir cadastro administrativo sem inserir conteúdo clínico. A avaliação deve observar eficácia, eficiência, satisfação e mitigação de risco. Os artefatos atuais permitem preparar o roteiro, mas não contêm resultados de participantes nem comprovam qualidade em uso.

## ISO/IEC/IEEE 29148:2018 — requisitos

Aplicação: estruturar requisitos identificados, verificáveis e rastreáveis, com critérios de aceite e separação entre necessidades funcionais, qualidades e regras. Evidência: 04-requisitos (RF/RNF), 05-regras-negocio, 06-historias-aceite, 07-especificacoes-casos-uso e as ligações correspondentes em 25-matriz-rastreabilidade. Revisão: cada RF deve apontar caso e critério; cada RNF deve indicar cenário/evidência; pendências organizacionais devem permanecer identificadas como decisões a validar.

## ISO/IEC/IEEE 42010:2022 e UML 2

A organização por pontos de vista relaciona stakeholders, preocupações e representações: contexto cobre fronteira e integrações; casos de uso mostram objetivos e responsabilidades; classes/DER tratam domínio e persistência; sequências, atividade e estados cobrem comportamento; pacotes, componentes e implantação mostram estrutura e ambiente propostos. Evidências: 02-visao-escopo, 03-glossario-atores e diagramas 08 a 23, incluindo as sequências 12 a 16, cada qual com finalidade, leitura e rastreabilidade. UML 2, conforme ISO/IEC 19505-2:2012, fornece a notação para atores, casos, classes, objetos, interações, atividades, estados e arquitetura. Os desenhos são modelos conceituais da solução definida no README, não especificações de tecnologia implementada.

## ISO/IEC/IEEE 12207:2026 e família ISO/IEC 330xx

ISO/IEC/IEEE 12207:2026 organiza a discussão do ciclo de vida: concepção/modelagem nesta entrega; implementação e integração como trabalho futuro; operação, manutenção e retirada como preocupações que precisam de decisões posteriores. Evidência: 27-processo-ciclo-vida relaciona processo, objetivo, atividades, produto, evidência, situação e melhoria. A família ISO/IEC 330xx orienta a autoavaliação simplificada do processo: usar evidências reais do dossiê para indicar situação e oportunidade de melhoria, sem alegar avaliação formal ou certificação. A PPI permanece uma proposta de modelagem, sem código, banco implantado ou medição operacional.

## Referências históricas e limite de conformidade

ISO/IEC 9126-1:2001 é uma referência histórica retirada. A família SQuaRE foi estruturada para requisitos e avaliação de qualidade; a edição ISO/IEC 25010:2011 cancelou e substituiu a ISO/IEC 9126-1, e a edição 2023 fornece o modelo de qualidade do produto aplicado neste trabalho. ISO/IEC 15504 também é referência histórica retirada: a família ISO/IEC 330xx revisa, substitui e amplia partes dessa série para avaliação de processo. A equipe usa as normas atuais indicadas no enunciado e cita as anteriores apenas para explicar essa evolução. Fontes oficiais consultadas: ISO/IEC 25010:2023, https://www.iso.org/standard/78176.html; texto ISO/IEC 25010:2011 sobre a substituição da 9126-1, https://www.iso.org/obp/ui/?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A25010%3Aed-1%3Av1%3Aen; ISO/IEC 33001:2015, https://www.iso.org/standard/54175.html. A seleção acima aplica conceitos aos artefatos do trabalho acadêmico; não declara conformidade integral, certificação, segurança comprovada, desempenho medido nem avaliação de software implantado.
