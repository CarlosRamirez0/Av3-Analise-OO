# Máquinas de estados — agendamento e oferta de horário

> Ciclos de vida da agenda e da oferta de espera

## Agendamento — estados e transições

O ciclo começa em AGENDADO. Um ator autorizado pode confirmar, cancelar ou remarcar quando o estado permite. CONFIRMADO pode permanecer ativo, ser cancelado ou ser remarcado. CANCELADO e REMARCADO são terminais para aquele registro; uma remarcação cria outro Agendamento ligado ao anterior, para o mesmo cliente e psicólogo. Atendimento realizado/não realizado é um registro separado e não substitui o estado do agendamento. A confirmação exige revalidação de autorização e conflito. O motivo de cancelamento é administrativo e mínimo.

## Oferta de horário — estados e transições

Cada caixa é um estado de uma única OfertaHorario; setas indicam evento, condição ou resultado. CRIADA significa que a oferta e o hash foram persistidos, sem solicitação de envio. ENVIADA significa que a solicitação de notificação foi colocada na fila do adaptador; falha de envio mantém a oferta nesse estado para nova tentativa. OFERTADA significa que o adaptador aceitou o despacho e começa a janela de resposta. Assim, ENVIADA descreve o processamento de saída pendente e OFERTADA uma oportunidade já disponibilizada. Aceitar exige token válido e prazo vigente; ACEITA registra intenção e ainda não reserva o horário. CONVERTIDA exige revalidar disponibilidade/conflitos e criar o agendamento. De OFERTADA, prazo vencido, recusa ou cancelamento autorizado encerram a oferta sem reserva. Estados terminais não retornam ao fluxo ativo.

## Invariantes

Agendamento cancelado/remarcado não volta a estado ativo; o novo registro de remarcação tem seu próprio ciclo e preserva cliente e psicólogo do anterior. Somente oferta OFERTADA, não expirada e com token válido pode ser aceita. A conversão muda o estado da oferta e consome o token no mesmo fluxo atômico futuro; o hash pode permanecer para auditoria, mas não autoriza repetição em estado terminal. Oferta em ENVIADA não aceita resposta. Oferta expirada, recusada ou cancelada não cria reserva. Se duas confirmações concorrerem, apenas uma pode converter; a outra recebe indisponibilidade sem duplicar agendamento.

## Justificativa

Separar agendamento de atendimento mantém o estado da agenda distinto do resultado operacional. Separar entrada de espera e oferta permite que cada oportunidade tenha horário, profissional, prazo, token e ciclo de vida próprios. UC-07/08/10/12, RF-008/010/012/014 e RN-004/005/010/011.
