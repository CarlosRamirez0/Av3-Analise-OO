# Plano de qualidade e aplicação das referências

> Critérios observáveis ligados aos modelos e documentos da PPI

As indicações abaixo apontam para as páginas do **Dossiê AV3 completo** (numeração contínua impressa no próprio PDF), em lugar dos nomes dos arquivos temáticos.

## ISO/IEC 25010:2023 — qualidade do produto modelado

As características abaixo orientam requisitos, regras e decisões de modelagem. A evidência é verificável nos artefatos conceituais; não representa medição de um sistema implementado.

| Característica selecionada | Aplicação na PPI | Critério de avaliação | Artefatos/evidência |
| --- | --- | --- | --- |
| Adequação funcional | Cobrir painel administrativo, vínculo, ciclo de vida da agenda, histórico mínimo e lista de espera | Cada objetivo do escopo tem requisito, caso de uso e critério de aceite correspondente | Requisitos: p. 19–21; casos de uso: p. 33–39; máquina de estados: p. 62–64; matriz: p. 92–97 |
| Eficiência de desempenho | Identificar consultas que serão frequentes, sem prometer latência sem ambiente definido | Dicionário/mapeamento identifica FKs e índices candidatos para login, agenda por profissional/cliente, conflitos e ofertas ativas; limites numéricos ficam pendentes de carga acordada | DER: p. 73–80; dicionário e mapeamento: p. 81–87; decisão de índices físicos pendente |
| Compatibilidade | Isolar a integração de notificações por contrato | A agenda depende de interface de notificação; falha ou substituição do provedor não muda o estado persistido do agendamento | Pacotes: p. 65–66; componentes: p. 67–68; implantação: p. 69–72; sequências de agendamento e lista de espera: p. 50–53 |
| Capacidade de interação | Tornar claros os resultados de autorização, conflito, recusa e expiração | Fluxos de sucesso e de recusa informam o resultado sem expor se uma conta existe, sem revelar token e sem oferecer confirmação ambígua | Histórias e critérios de aceite: p. 25–26; sequências de autenticação, agendamento, lista de espera e cadastro: p. 48–55 |
| Confiabilidade | Proteger estados e reservas contra inconsistência e concorrência | Estados inválidos são recusados; confirmação da oferta revalida conflito; falha de notificação não desfaz reserva; conversão é atômica na implementação futura | Regras de negócio: p. 22–24; sequências de agendamento e lista de espera: p. 50–53; máquina de estados: p. 62–64 |
| Segurança | Aplicar autenticação, autorização por tipo fixo de conta e contexto, minimização e auditoria | Cada operação crítica verifica regra de autorização; acesso profissional ao histórico exige vínculo ativo; senha e token são armazenados apenas como verificadores; registro de atendimento não contém narrativa clínica | Requisitos RNF-001/002/003: p. 19–21; UC-11/12: p. 33–39; sequências de autenticação, cadastro e gestão de contas: p. 48–49 e 54–57; DER: p. 73–80; dicionário: p. 81–87 |
| Manutenibilidade | Organizar responsabilidades e propagar mudanças | Cada dependência arquitetural tem contrato/responsável e os itens significativos mantêm rastreabilidade entre requisito, caso, modelo e persistência | Pacotes: p. 65–66; componentes: p. 67–68; matriz: p. 92–97 |
| Flexibilidade | Permitir evolução sem subtipos artificiais nem dependência de provedor | Novas áreas de atuação são dados configuráveis; notificação é substituível por interface; lista de espera fica separada do agendamento até a conversão | Classes: p. 40–45; pacotes: p. 65–66; componentes: p. 67–68; RNF-007: p. 19–21 |
| Segurança operacional | Reconhecer perigos de exposição e indisponibilidade nas decisões | O modelo registra negação, minimiza auditoria, restringe link à oferta, explicita riscos e não reivindica proteção comprovada sem teste/implantação | Regras de negócio: p. 22–24; sequência da lista de espera: p. 52–53; máquina de estados: p. 62–64; dificuldades, riscos e decisões: p. 104–106 |

## ISO/IEC 25019:2023 — qualidade em uso

Aplicar uma avaliação conceitual por cenários com participantes representativos (administrador, psicólogo e atendente), após validar o roteiro com o grupo. Para cada cenário, registrar: tarefa concluída ou bloqueada, passos/tempo observados, dúvidas ou erros e ocorrência de exposição indevida. Cenários mínimos: localizar agenda própria; negar acesso após encerramento do vínculo; registrar preferência; responder a uma oferta expirada; concluir cadastro administrativo sem inserir conteúdo clínico. A avaliação deve observar eficácia, eficiência, satisfação e mitigação de risco. Os artefatos atuais permitem preparar o roteiro, mas não contêm resultados de participantes nem comprovam qualidade em uso.

## ISO/IEC/IEEE 29148:2018 — requisitos

Aplicação: estruturar requisitos identificados, verificáveis e rastreáveis, com critérios de aceite e separação entre necessidades funcionais, qualidades e regras. Evidência: requisitos (RF/RNF), p. 19–21; regras de negócio, p. 22–24; histórias e critérios de aceite, p. 25–26; especificações dos casos de uso, p. 33–39; matriz de rastreabilidade, p. 92–97. Revisão: cada RF deve apontar caso e critério; cada RNF deve indicar cenário/evidência; pendências organizacionais devem permanecer identificadas como decisões a validar.

## ISO/IEC/IEEE 42010:2022 e UML 2

A organização por pontos de vista relaciona stakeholders, preocupações e representações: contexto cobre fronteira e integrações; casos de uso mostram objetivos e responsabilidades; classes/DER tratam domínio e persistência; sequências, atividade e estados cobrem comportamento; pacotes, componentes e implantação mostram estrutura e ambiente propostos. Evidências: visão e escopo, p. 9–11; glossário e atores, p. 16–18; diagrama de contexto, p. 12–13; casos de uso e especificações, p. 27–39; diagramas de classes a implantação e persistência, p. 40–80, incluindo sequências, atividade e estados, p. 48–64. Cada artefato tem finalidade, leitura e rastreabilidade. UML 2, conforme ISO/IEC 19505-2:2012, fornece a notação para atores, casos, classes, objetos, interações, atividades, estados e arquitetura. Os desenhos são modelos conceituais da solução definida no README, não especificações de tecnologia implementada.

## ISO/IEC/IEEE 12207:2026 e família ISO/IEC 330xx

ISO/IEC/IEEE 12207:2026 organiza a discussão do ciclo de vida: concepção/modelagem nesta entrega; implementação e integração como trabalho futuro; operação, manutenção e retirada como preocupações que precisam de decisões posteriores. Evidência: ciclo de vida do processo, p. 98–99, relaciona processo, objetivo, atividades, produto, evidência, situação e melhoria. A família ISO/IEC 330xx orienta a autoavaliação simplificada do processo: usar evidências reais do dossiê para indicar situação e oportunidade de melhoria, sem alegar avaliação formal ou certificação. A PPI permanece uma proposta de modelagem, sem código, banco implantado ou medição operacional.

## Referências históricas e limite de conformidade

ISO/IEC 9126-1:2001 é uma referência histórica retirada. A família SQuaRE foi estruturada para requisitos e avaliação de qualidade; a edição ISO/IEC 25010:2011 cancelou e substituiu a ISO/IEC 9126-1, e a edição 2023 fornece o modelo de qualidade do produto aplicado neste trabalho. ISO/IEC 15504 também é referência histórica retirada: a família ISO/IEC 330xx revisa, substitui e amplia partes dessa série para avaliação de processo. A equipe usa as normas atuais indicadas no enunciado e cita as anteriores apenas para explicar essa evolução. Fontes oficiais consultadas: ISO/IEC 25010:2023, https://www.iso.org/standard/78176.html; texto ISO/IEC 25010:2011 sobre a substituição da 9126-1, https://www.iso.org/obp/ui/?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A25010%3Aed-1%3Av1%3Aen; ISO/IEC 33001:2015, https://www.iso.org/standard/54175.html. A seleção acima aplica conceitos aos artefatos do trabalho acadêmico; não declara conformidade integral, certificação, segurança comprovada, desempenho medido nem avaliação de software implantado.
