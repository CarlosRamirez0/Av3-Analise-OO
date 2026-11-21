# Histórias de usuário e critérios de aceite

> Cenários verificáveis para validação conceitual

## Histórias

| ID | História | Aceite principal |
| --- | --- | --- |
| HU-01 | Como usuário, quero autenticar para acessar as funções previstas para meu cargo | Conta ativa acessa; bloqueada ou credencial inválida recebe recusa sem revelar qual segredo falhou |
| HU-02 | Como administrador, quero definir o tipo fixo de uma conta | Só administrador autorizado cria/edita tipo válido; operação é auditada |
| HU-03 | Como psicólogo, quero consultar clientes vinculados | Vínculo ativo permite consulta mínima; vínculo encerrado nega acesso novo |
| HU-04 | Como psicólogo, quero reservar horário sem conflito | Sistema recusa sobreposição do profissional ou cliente |
| HU-05 | Como psicólogo, quero registrar realização do encontro | Estado mínimo e horários salvos sem campo de narrativa clínica |
| HU-06 | Como atendente autorizado, quero registrar a preferência de horário informada pelo cliente | Vaga compatível cria oferta; o cliente com cargo CLIENTE pode aceitar/recusar aquela oferta pelo link restrito; nenhuma reserva ocorre antes do aceite explícito |
| HU-07 | Como administrador, quero consultar ações relevantes | Evento mostra ator, instante, ação, alvo e resultado, sem credencial |
| HU-08 | Como administrador, quero consultar o painel geral | Vejo totais de registros de agendamento com início marcado no período, atendimentos realizados ligados a eles e registros cancelados no período; somente totais agregados, sem identificação de clientes ou conteúdo clínico |
| HU-09 | Como ator autorizado, quero confirmar, cancelar ou remarcar agendamento | Estado elegível é validado; cancelamento/remarcação preserva o registro anterior e audita a ação |
| HU-10 | Como psicólogo vinculado ou administrador autorizado, quero consultar histórico mínimo | Psicólogo vê apenas clientes com vínculo ativo; administrador segue regra administrativa explícita; atendente não tem acesso |
| HU-11 | Como cliente, quero consultar meus agendamentos | Conta CLIENTE vê apenas reservas associadas ao próprio perfil; não altera dados nem acessa histórico de atendimento |

## Cenários de aceite

| Cenário | Dado | Quando | Então |
| --- | --- | --- | --- |
| Acesso permitido | conta ativa e regra de autorização satisfeita | usuário solicita operação | operação prossegue e decisão é registrada quando crítica |
| Acesso negado | vínculo encerrado | psicólogo consulta cliente | dados não são retornados; tentativa relevante é auditada |
| Conflito | intervalo já ocupado | novo agendamento é solicitado | reserva não é criada; conflito é explicado |
| Oferta aceita | vaga ofertada e ainda livre | cliente abre o link restrito e aceita | conflito é revalidado e então agendamento é criado; o token não abre a conta nem substitui a consulta autenticada aos próprios agendamentos |
| Corrida por vaga | duas confirmações concorrentes | ambas tentam confirmar | no máximo uma reserva persiste; outra recebe indisponibilidade |
| Cancelamento | agendamento elegível | ator autorizado cancela | estado e autoria são preservados, notificação é solicitada e o registro não é apagado |
| Remarcação | agendamento elegível e novo intervalo livre | ator autorizado remarca | antigo fica REMARCADO, novo registro referencia o anterior e conflitos são revalidados |
| Consulta de histórico | psicólogo com vínculo ativo | consulta registros do cliente | somente dados operacionais mínimos são retornados |
| Agenda do cliente | conta ativa com cargo CLIENTE | consulta a própria agenda | mostra somente agendamentos associados ao perfil da sessão, sem alteração ou acesso a atendimento |

## Rastreabilidade

HU-01 deriva de RF-001/RN-001; HU-02 de RF-002/003; HU-03 de RF-006/RN-002; HU-04 de RF-008/RN-004/010; HU-05 de RF-010/RN-007; HU-06 de RF-012/RN-005; HU-07 de RF-011/RNF-003; HU-08 de RF-013/RN-012; HU-09 de RF-008/RN-010; HU-10 de RF-014/RN-011; HU-11 de RF-015/RN-013. Nesta versão, a preferência da HU-06 é registrada por atendente autorizado; a conta do cliente é associada ao perfil CLIENTE, e o link de uso único só permite responder à oferta.
