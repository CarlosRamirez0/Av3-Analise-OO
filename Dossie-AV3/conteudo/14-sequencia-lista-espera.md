# Sequência — lista de espera

> Oferta de vaga e confirmação humana

## Fluxo

Leia de cima para baixo no tempo e siga as mensagens entre as linhas de vida. O atendente autenticado registra a preferência; o serviço persiste a entrada, localiza compatibilidade e cria uma OfertaHorario com profissional, intervalo, prazo e hash do token. O adaptador envia o link; o cliente, que possui conta na plataforma, pode aceitar/recusar somente aquela oferta pelo token de uso único. O serviço valida hash, escopo, uso e prazo, revalida disponibilidade e conflitos e somente então cria o agendamento e invalida o token. Essa resposta operacional não permite iniciar contato nem enviar mensagens ao psicólogo. O link também não substitui a autenticação para as demais funções da conta.

## Alternativas

Oferta expirada, vaga concorrida, recusa, token inválido/reutilizado ou falha de notificação não criam reserva. Após conversão, o token é invalidado. Uma repetição não cria agendamento duplicado.

## Rastreabilidade

UC-10, RF-012, RN-005/RN-009 e classes EntradaListaEspera/OfertaHorario.
