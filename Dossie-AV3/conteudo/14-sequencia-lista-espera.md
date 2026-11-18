# Sequência — lista de espera

> Oferta de vaga e confirmação humana

## Fluxo

Atendente registra a preferência. Uma vaga compatível cria uma OfertaHorario com profissional, intervalo, validade e hash do token. O cliente recebe um link que só abre aquela oferta, sem sessão ou acesso ao cadastro. O serviço valida token, estado e prazo; revalida conflitos e grava a conversão atomicamente.

## Alternativas

Oferta expirada, vaga concorrida, recusa, token inválido/reutilizado ou falha de notificação não criam reserva. Após conversão, o token é invalidado. Uma repetição não cria agendamento duplicado.

## Rastreabilidade

UC-10, RF-012, RN-005/RN-009 e classes EntradaListaEspera/OfertaHorario.
