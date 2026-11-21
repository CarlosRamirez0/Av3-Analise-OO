# Stakeholders e atores

> Interesses, responsabilidades e limites de acesso

## Stakeholders

Stakeholders são pessoas, grupos ou organizações afetados pela PPI ou que influenciam suas decisões. Nem todo stakeholder usa diretamente o sistema; os atores externos que interagem com ele estão descritos na seção de atores.

## Stakeholders centrais

| Stakeholder | Interesses e preocupações | Expectativas em relação à PPI | Participação e decisões a validar |
| --- | --- | --- | --- |
| Organização mantenedora | Reduzir a fragmentação de cadastros e agenda; conhecer responsabilidades; manter continuidade operacional. | Processos administrativos e profissionais coerentes, dados organizados, histórico preservado e indicadores administrativos úteis. | Patrocina prioridades, define processos e confirma regras operacionais, periodicidade dos relatórios, prazos e políticas de agenda. |
| Gestão da organização | Acompanhar operação, capacidade e uso dos serviços sem exposição desnecessária de dados sensíveis. | Painel apresenta totais agregados de agendamentos no período selecionado, atendimentos realizados e agendamentos cancelados; consulta administrativa é controlada e auditável. | Confirma finalidade e público do painel e os limites de consulta administrativa. |
| Psicólogos | Manter perfil e disponibilidade; organizar agenda; acompanhar clientes vinculados e o resultado mínimo dos atendimentos. | Agenda consistente, prevenção de conflitos, acesso conforme vínculo ativo e preservação de histórico sem prontuário na PPI. | Validam fluxos de disponibilidade, confirmação, cancelamento, remarcação, vínculo e registro operacional mínimo. |
| Equipe de atendimento | Executar tarefas de cadastro e apoio à agenda com responsabilidades claras. | Fluxos administrativos objetivos e autorização compatível com as tarefas atribuídas. | Organização define quais operações o atendente pode executar; valida cadastro, apoio à agenda e registro de preferências da lista de espera. |
| Clientes/pacientes | Consultar a própria agenda, preservar privacidade e responder a uma oferta de horário quando aplicável. | Conta e perfil próprios; visualização apenas dos próprios agendamentos; oferta clara, pontual e com link de uso único. | Validam compreensão das informações de agenda e da oferta. A proposta não inclui contato nem troca de mensagens com o psicólogo. |

## Stakeholders de governança e apoio

| Stakeholder | Interesses e preocupações | Expectativas em relação à PPI | Participação e decisões a validar |
| --- | --- | --- | --- |
| Administração de contas e auditoria | Controlar contas, cargos e cadastros; investigar operações administrativas autorizadas. | Ações autenticadas, cargo fixo, registro de autoria e consulta de auditoria limitada ao escopo permitido. | Validam ciclo de vida da conta, atribuição de cargo, bloqueio, acesso à auditoria e tratamento da última conta administradora. |
| Responsável institucional por privacidade e proteção de dados (a designar) | Evitar acesso excessivo, exposição de dados pessoais e retenção desnecessária. | Minimização, negação por padrão, trilha de auditoria sem credenciais ou narrativa clínica e regras claras de finalidade. | Papel e responsável precisam ser confirmados pela organização; revisar campos, finalidades, retenção e acessos antes da implementação. |
| Equipe futura de desenvolvimento e manutenção | Receber uma especificação consistente que permita construir, operar e evoluir o sistema. | Requisitos rastreáveis, regras sem contradição, estados definidos, interfaces externas delimitadas e parâmetros pendentes identificados. | Usa o dossiê como referência; detalha arquitetura e segurança na implementação e retorna dúvidas sobre decisões ainda pendentes. |
| Provedor do serviço de notificação | Entregar avisos operacionais solicitados pela PPI. | Integração com dados mínimos e contrato técnico claro, sem assumir decisões de agenda ou acesso a dados além da entrega. | Organização seleciona e configura o provedor. Disponibilidade, conteúdo, canal e política de retentativa devem ser definidos na etapa técnica. |

## Prioridades e dependências

As necessidades de privacidade e autorização condicionam todos os fluxos que tratam contas, vínculos, agenda e histórico. A consistência da agenda é prioridade compartilhada pela organização, psicólogos, atendimento e clientes. O painel administrativo está limitado a totais agregados de agenda e atendimentos, sem identificação de clientes ou conteúdo clínico. A lista de espera depende de preferências registradas, disponibilidade compatível, prazo da oferta e confirmação humana. O papel institucional responsável por privacidade, as permissões do atendente e as políticas de agenda permanecem pontos de validação, não decisões presumidas neste modelo.

## Atores

| Ator | Objetivos e responsabilidades na PPI | Acesso e limites |
| --- | --- | --- |
| Administrador | Gerenciar contas e cargos, profissionais, clientes e auditoria; consultar painel geral; consultar histórico somente quando a regra administrativa fixa e a finalidade permitirem. | Ações conforme cargo e contexto; não vê senha em texto puro nem conteúdo clínico. Consulta de histórico não é acesso irrestrito. |
| Psicólogo | Manter o próprio perfil e disponibilidade; atuar sobre agendamentos; consultar clientes e histórico mínimo quando houver vínculo ativo; registrar resultado mínimo do atendimento. | Acesso profissional restrito à própria agenda e aos clientes com vínculo ativo. |
| Atendente | Realizar cadastro administrativo e operações de agenda ou lista de espera expressamente autorizadas pela organização. | Sem acesso ao registro ou histórico de atendimento. As operações autorizadas precisam ser confirmadas pela organização. |
| Cliente/paciente | Consultar os próprios agendamentos; aceitar ou recusar uma oferta pontual da lista de espera pelo link. | Conta autenticada limitada aos próprios agendamentos. O link permite somente responder à oferta indicada; não abre perfil, agenda geral ou histórico. |
| Serviço externo de notificação | Entregar avisos operacionais solicitados pela PPI. | Integração externa; não autentica usuários, não decide transições nem altera estado de agenda. |

## Síntese dos limites de acesso

Stakeholder e ator não são sinônimos: a organização, gestão e equipe futura influenciam ou são afetadas pela solução, mas não necessariamente operam a PPI. Administrador, psicólogo, atendente e cliente interagem com a plataforma por funções distintas; cada conta possui exatamente um cargo. O cliente consulta somente os próprios agendamentos e responde a uma oferta pelo link restrito. O serviço externo transmite avisos, sem decidir transições ou alterar reservas. A consulta profissional ao histórico exige vínculo ativo; a consulta administrativa depende de regra fixa e finalidade explicitamente definidas.
