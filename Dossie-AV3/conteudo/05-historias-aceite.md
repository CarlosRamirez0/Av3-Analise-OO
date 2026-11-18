# Histórias de usuário e critérios de aceite

> Cenários verificáveis para validação conceitual

## Histórias

| ID | História | Aceite principal |
| --- | --- | --- |
| HU-01 | Como usuário, quero autenticar para acessar funções do meu papel | Conta ativa acessa; bloqueada ou credencial inválida recebe recusa sem revelar qual segredo falhou |
| HU-02 | Como administrador, quero atribuir papel para delegar tarefas | Só administrador autorizado altera papéis; operação é auditada |
| HU-03 | Como psicólogo, quero consultar clientes vinculados | Vínculo ativo permite consulta mínima; vínculo encerrado nega acesso novo |
| HU-04 | Como psicólogo, quero reservar horário sem conflito | Sistema recusa sobreposição do profissional ou cliente |
| HU-05 | Como psicólogo, quero registrar realização do encontro | Estado mínimo e horários salvos sem campo de narrativa clínica |
| HU-06 | Como cliente cadastrado, quero demonstrar preferência por vaga | Vaga compatível cria oferta; nenhuma reserva até confirmação explícita |
| HU-07 | Como administrador, quero consultar ações relevantes | Evento mostra ator, instante, ação, alvo e resultado, sem credencial |

## Cenários de aceite

| Cenário | Dado | Quando | Então |
| --- | --- | --- | --- |
| Acesso permitido | conta ativa e permissão presente | usuário solicita operação | operação prossegue e decisão é registrada quando crítica |
| Acesso negado | vínculo encerrado | psicólogo consulta cliente | dados não são retornados; tentativa relevante é auditada |
| Conflito | intervalo já ocupado | novo agendamento é solicitado | reserva não é criada; conflito é explicado |
| Oferta aceita | vaga ofertada e ainda livre | candidato confirma | conflito é revalidado e então agendamento é criado |
| Corrida por vaga | duas confirmações concorrentes | ambas tentam confirmar | no máximo uma reserva persiste; outra recebe indisponibilidade |

## Rastreabilidade

HU-01 deriva de RF-001/RN-001; HU-02 de RF-002/003; HU-03 de RF-006/RN-002; HU-04 de RF-008/RN-004; HU-05 de RF-010/RN-007; HU-06 de RF-012/RN-005; HU-07 de RF-011/RNF-003. Nesta versão, a preferência da HU-06 é registrada por atendente autorizado; o cliente responde à oferta em link de uso único, sem conta.
