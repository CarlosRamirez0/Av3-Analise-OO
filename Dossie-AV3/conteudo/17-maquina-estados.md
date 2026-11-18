# Máquina de estados — oferta de horário

> Ciclo de vida de uma oferta da lista de espera

## Estados

A oferta passa por CRIADA → ENVIADA → OFERTADA → ACEITA → CONVERTIDA. Do estado OFERTADA, a pessoa pode recusar, o prazo pode vencer ou a organização pode cancelar. ACEITA registra um token válido e o aceite explícito; ainda é necessário revalidar a vaga antes de criar o agendamento.

## Invariantes

Somente oferta não expirada com token válido e de uso único pode ser aceita. Só uma oferta aceita com vaga disponível converte. Na conversão, invalidar o token. Oferta expirada, recusada ou cancelada não cria reserva; confirmação concorrente perdedora recebe indisponibilidade.

## Justificativa

Separar a entrada de espera da oferta permite que cada oportunidade tenha horário, profissional, prazo, token e ciclo de vida próprios. UC-10, RF-012 e RN-005/RN-009.
