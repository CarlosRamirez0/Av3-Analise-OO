# Visão, contexto e escopo

> Plataforma Psicologia Integrada (PPI)

## Contexto da organização e situação-problema

A organização reúne psicólogos clínicos, organizacionais, escolares, hospitalares, sociais, jurídicos, esportivos e de outras áreas. No cenário descrito pela AV3, cadastros, permissões, atendimentos, agenda e documentos estão distribuídos em planilhas e ferramentas sem integração. Também não existe uma visão clara de quem pode acessar cada informação nem de como as entidades do domínio se relacionam. Antes de contratar a construção do sistema, a organização precisa de um projeto de modelagem que explique o comportamento esperado e sirva de referência para uma futura equipe de desenvolvimento.

## Contexto da aplicação proposta

A PPI é proposta como uma plataforma de apoio administrativo e operacional para essa organização. Ela reúne administração de contas e cargos, painel geral, perfis profissionais, cadastro de clientes e vínculos com psicólogos; disponibilidade e ciclo de vida dos agendamentos; registro mínimo e consulta autorizada do histórico de atendimento. O administrador mantém acessos e cadastros e consulta um painel com a quantidade de agendamentos no período selecionado, atendimentos realizados e agendamentos cancelados, sempre em totais agregados e sem identificação de clientes ou conteúdo clínico. O psicólogo atua sobre o próprio perfil, agenda e histórico de clientes com vínculo ativo. O atendente é limitado a tarefas administrativas e não consulta atendimentos. Administrador ou atendente autorizado cria a conta CLIENTE e o perfil; não há autocadastro. O cliente só pode entrar quando a conta existir e estiver ativa; a política segura de entrega/ativação da credencial inicial permanece pendente de validação. O link da lista de espera continua restrito à oferta e não permite iniciar contato ou trocar mensagens com o psicólogo. Um serviço externo envia notificações sem decidir nem alterar o estado do agendamento.

O modelo não inclui prontuário, diagnóstico, notas de sessão, documentos clínicos, canal de contato cliente-psicólogo, chat/mensageria, calendário externo nem software executável. A lista de espera é uma proposta adicional: quando surge uma vaga compatível, ela pode gerar uma oferta individual que exige confirmação humana e nova verificação da disponibilidade; essa resposta não constitui conversa.

## Papel do diagrama de contexto

O diagrama de contexto complementa esta explicação: resume visualmente a fronteira da PPI, os atores e a integração externa de notificação. Ele não substitui a descrição da situação-problema, das responsabilidades ou dos limites da solução, nem detalha fluxos e regras internas; esses aspectos são explicados neste tópico e nos demais modelos do dossiê.

## Resumo

A PPI integra administração de acesso, perfis profissionais, cadastros administrativos, vínculos, agenda e registro mínimo de atendimento. A modelagem responde à fragmentação descrita no enunciado e oferece uma referência única para uma equipe futura.

## Objetivos

- Unificar os fluxos administrativos e profissionais descritos no escopo mínimo da AV3.
- Tornar explícitos papéis, permissões, vínculo e auditoria.
- Manter agendamento consistente e evitar conflitos de horário.
- Demonstrar um modelo extensível sem registrar conteúdo clínico desnecessário.

## Fronteira

Dentro: identidade e acesso; painel e administração; perfil e áreas; conta e perfil do cliente; consulta do cliente aos próprios agendamentos; vínculo; disponibilidade; criação, confirmação, cancelamento e remarcação de agendamento; registro e consulta autorizada do histórico mínimo de atendimento; auditoria; lista de espera com confirmação humana. Fora: prontuário, diagnóstico, conteúdo de sessão, teleatendimento, cobrança, canal de contato cliente-psicólogo, chat/mensageria, funções de cliente além das especificadas, sincronização externa de calendário e software executável.

## Premissas e restrições

Cada usuario possui exatamente um Cargo, mantido em entidade de referência com os valores fixos ADMINISTRADOR, PSICOLOGO, ATENDENTE e CLIENTE. Cliente e Psicólogo têm perfis vinculados às respectivas contas. A autorização é definida na lógica da aplicação, segundo cargo e contexto; não existe catálogo de permissões por usuário/cargo. O cliente consulta somente os próprios agendamentos e responde a ofertas pelo link restrito; não tem outras funções autenticadas nesta proposta. O enunciado não define canal de contato com o psicólogo. Serviço externo apenas envia notificações operacionais. Demonstrações usam dados fictícios.

## Stakeholders e preocupações

| Stakeholder | Preocupação | Resposta do modelo |
| --- | --- | --- |
| Organização | Cadastros e permissões dispersos | Módulos e papéis definidos |
| Psicólogo | Agenda e clientes vinculados | Vínculo ativo e agenda própria |
| Cliente/paciente | Privacidade e organização | Conta com cargo CLIENTE e perfil próprio; acesso limitado |
| Administrador | Gestão e rastreabilidade | Permissões e auditoria |
| Equipe futura | Especificação implementável | IDs, estados e mapeamento coerentes |
