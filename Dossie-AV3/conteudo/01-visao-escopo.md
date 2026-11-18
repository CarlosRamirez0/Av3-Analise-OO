# Visão, contexto e escopo

> Plataforma Psicologia Integrada (PPI)

## Contexto da organização e situação-problema

A organização reúne psicólogos clínicos, organizacionais, escolares, hospitalares, sociais, jurídicos, esportivos e de outras áreas. No cenário descrito pela AV3, cadastros, permissões, atendimentos, agenda e documentos estão distribuídos em planilhas e ferramentas sem integração. Também não existe uma visão clara de quem pode acessar cada informação nem de como as entidades do domínio se relacionam. Antes de contratar a construção do sistema, a organização precisa de um projeto de modelagem que explique o comportamento esperado e sirva de referência para uma futura equipe de desenvolvimento.

## Contexto da aplicação proposta

A PPI é proposta como uma plataforma de apoio administrativo e operacional para essa organização. Ela reúne a administração de contas, perfis profissionais e permissões; o cadastro administrativo de clientes e seus vínculos com psicólogos; a disponibilidade e os agendamentos; e o registro mínimo do resultado do atendimento. O administrador mantém acessos e cadastros; o psicólogo atua sobre seu perfil, sua agenda e clientes com vínculo ativo. Nesta proposta, o atendente é um papel opcional e limitado a tarefas administrativas. O cliente não tem conta nesta versão: quando recebe uma oferta de horário, pode responder por um link restrito àquela oferta. Um serviço externo envia notificações, sem decidir nem alterar o estado do agendamento.

O modelo não inclui prontuário, diagnóstico, notas de sessão, documentos clínicos, calendário externo nem software executável. A lista de espera é uma proposta adicional: quando surge uma vaga compatível, ela pode gerar uma oferta individual que exige confirmação humana e nova verificação da disponibilidade.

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

Dentro: identidade e acesso; administração; perfil e áreas; cliente administrativo; vínculo; disponibilidade; agendamento; resultado mínimo de atendimento; auditoria; lista de espera com confirmação humana. Fora: prontuário, diagnóstico, teleatendimento, cobrança, portal do cliente, sincronização externa de calendário e software executável.

## Premissas e restrições

Cliente não possui conta nesta versão. Atendente é papel de acesso limitado. Psicólogo é perfil ligado a usuário. Serviço externo apenas envia notificações. Demonstrações usam dados fictícios. Estas decisões são propostas para fechar lacunas do enunciado e devem ser validadas pelo grupo.

## Stakeholders e preocupações

| Stakeholder | Preocupação | Resposta do modelo |
| --- | --- | --- |
| Organização | Cadastros e permissões dispersos | Módulos e papéis definidos |
| Psicólogo | Agenda e clientes vinculados | Vínculo ativo e agenda própria |
| Cliente/paciente | Privacidade e organização | Dados minimizados; sem conta na versão |
| Administrador | Gestão e rastreabilidade | Permissões e auditoria |
| Equipe futura | Especificação implementável | IDs, estados e mapeamento coerentes |
