# Máquinas de estados — agendamento e oferta de horário

> Ciclos de vida da agenda e da oferta de espera

## Agendamento — estados e transições

O ciclo começa em AGENDADO. Um ator autorizado pode confirmar, cancelar ou remarcar quando o estado permite. CONFIRMADO pode permanecer ativo, ser cancelado ou ser remarcado. CANCELADO e REMARCADO são terminais para aquele registro; uma remarcação cria outro Agendamento ligado ao anterior, para o mesmo cliente e psicólogo. Atendimento realizado/não realizado é um registro separado e não substitui o estado do agendamento. A confirmação exige revalidação de autorização e conflito. O motivo de cancelamento é administrativo e mínimo.

## Oferta de horário — estados e transições

Cada caixa é um estado de uma única OfertaHorario; setas indicam transições acionadas por evento/condição. A leitura principal é CRIADA → ENVIADA → OFERTADA → ACEITA → CONVERTIDA. A pessoa só pode aceitar a oferta ainda válida; “aceita” registra intenção e não reserva o horário por si só. A transição para CONVERTIDA exige nova validação de disponibilidade e conflitos e criação do agendamento. Do estado OFERTADA, recusa, prazo vencido ou cancelamento administrativo encerram a oportunidade sem reserva. Estados terminais não voltam ao fluxo ativo.

## Invariantes

Agendamento cancelado/remarcado não volta a estado ativo; o novo registro de remarcação tem seu próprio ciclo e preserva cliente e psicólogo do anterior. Somente oferta não expirada com token válido, restrito e ainda não usado pode ser aceita. Somente oferta aceita com vaga disponível converte; na conversão, invalidar o token. Oferta expirada, recusada ou cancelada não cria reserva. Se duas confirmações concorrerem, apenas uma pode converter; a outra recebe indisponibilidade sem duplicar agendamento.

## Justificativa

Separar agendamento de atendimento mantém o estado da agenda distinto do resultado operacional. Separar entrada de espera e oferta permite que cada oportunidade tenha horário, profissional, prazo, token e ciclo de vida próprios. UC-07/08/10/12, RF-008/010/012/014 e RN-004/005/010/011.
