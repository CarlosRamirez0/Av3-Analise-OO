# Regras de negócio e invariantes

> Políticas que governam o comportamento

## Regras

| ID | Regra | Onde aparece |
| --- | --- | --- |
| RN-001 | Somente usuário ativo com credencial válida inicia sessão | UC-01, Usuario, sequência de login |
| RN-002 | Operação exige permissão; dado de cliente exige vínculo ativo, exceto autorização administrativa definida | UC-05/08, autorização, vínculo |
| RN-003 | Senha em texto puro nunca é persistida, exibida ou auditada | Usuario, RF-001, RNF-002 |
| RN-004 | Agendamentos ativos não se sobrepõem para mesmo psicólogo nem cliente | UC-07, estado, classe Agendamento, restrição |
| RN-005 | Oferta da lista de espera revalida vaga e conflitos ao aceitar | UC-10, sequência e estados |
| RN-006 | Bloqueio, cancelamento e encerramento preservam histórico e autoria | Auditoria e persistência |
| RN-007 | Atendente não consulta registro de atendimento | Matriz de autorização |
| RN-008 | Dados demonstrativos são fictícios | Todos os exemplos e pitch |

## Invariantes

- início < fim em disponibilidade, agendamento e oferta de horário.
- vínculo encerrado tem data final; vínculo ativo não tem data final.
- somente agendamento elegível pode ser confirmado ou convertido.
- uma oferta expirada/cancelada não pode originar agendamento.
- atendimento liga-se a no máximo um agendamento; não existe atendimento independente nesta versão.

## Pontos para validação

Definir duração padrão, tolerância entre sessões, antecedência, política de cancelamento, fuso organizacional, múltiplos vínculos simultâneos e prazo da oferta. São parâmetros de negócio pendentes; os diagramas os tratam como configuráveis, não como valores assumidos.

## RN-009 — Token de confirmação

O link contém token imprevisível, armazenado apenas como hash, limitado a uma oferta, expirável e de uso único. Após confirmação válida é invalidado. Token inválido, expirado ou reutilizado não retorna informação de cadastro, agenda ou histórico; registrar apenas o resultado da tentativa, nunca o token.
