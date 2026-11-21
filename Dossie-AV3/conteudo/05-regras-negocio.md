# Regras de negócio e invariantes

> Políticas que governam o comportamento

## Regras

| ID | Regra | Onde aparece |
| --- | --- | --- |
| RN-001 | Somente usuário ativo com credencial válida inicia sessão | UC-01, Usuario, sequência de login |
| RN-002 | Operação é autorizada pela lógica conforme cargo e contexto; dado profissional de cliente exige vínculo ativo, salvo regra administrativa explícita | UC-05/08, autorização, vínculo |
| RN-003 | Senha em texto puro nunca é persistida, exibida ou auditada | Usuario, RF-001, RNF-002 |
| RN-004 | Agendamentos ativos não se sobrepõem para mesmo psicólogo nem cliente | UC-07, estado, classe Agendamento, restrição |
| RN-005 | Oferta da lista de espera revalida vaga e conflitos ao aceitar | UC-10, sequência e estados |
| RN-006 | Bloqueio, cancelamento e encerramento preservam histórico e autoria | Auditoria e persistência |
| RN-007 | Atendente não consulta registro de atendimento | Matriz de autorização |
| RN-008 | Dados demonstrativos são fictícios | Todos os exemplos e pitch |
| RN-010 | Agendamento só transita entre estados permitidos; cancelados/remarcados permanecem no histórico; remarcação preserva cliente e psicólogo e cria novo registro ligado ao anterior como REMARCADO | UC-07, classe, sequência, estados e DER |
| RN-011 | Histórico de atendimento só é consultado por psicólogo com vínculo ativo; administrador pode consultar segundo regra administrativa explícita; atendente não acessa | UC-12, autorização e auditoria |
| RN-012 | Painel geral é acessível ao administrador autorizado e mostra, em totais agregados, registros de agendamento com início marcado no período selecionado (independentemente do estado), atendimentos realizados ligados a esses registros e registros em estado CANCELADO no período; não identifica clientes nem exibe conteúdo clínico | UC-11, RF-013 |
| RN-013 | Cliente autenticado consulta somente agendamentos associados ao próprio perfil; não consulta histórico mínimo de atendimento nem dados de outro cliente | UC-13, autorização por titularidade |

## Invariantes

- início < fim em disponibilidade, agendamento e oferta de horário.
- vínculo encerrado tem data final; vínculo ativo não tem data final.
- somente agendamento elegível pode ser confirmado ou convertido.
- remarcação encerra o agendamento anterior como REMARCADO e cria um novo registro ligado ao anterior, para o mesmo cliente e psicólogo; não sobrescreve o histórico.
- cancelamento preserva estado, autoria, instante e motivo administrativo mínimo.
- registros de atendimento permanecem históricos; consulta exige vínculo ativo para psicólogo ou atende à regra administrativa fixa para administrador, conforme RN-011; atendente não acessa.
- uma oferta expirada/cancelada não pode originar agendamento.
- atendimento liga-se a no máximo um agendamento; não existe atendimento independente nesta versão.

## Parâmetros operacionais não definidos

O enunciado não estabelece duração padrão, tolerância entre sessões, antecedência, política de cancelamento, fuso organizacional, múltiplos vínculos simultâneos ou prazo da oferta. O modelo trata esses parâmetros como configuráveis e não presume valores.

## RN-009 — Token de confirmação

O link contém token imprevisível, armazenado apenas como hash, limitado a uma oferta, expirável e de uso único. Após confirmação válida é invalidado. Token inválido, expirado ou reutilizado não retorna informação de cadastro, agenda ou histórico; registrar apenas o resultado da tentativa, nunca o token.
