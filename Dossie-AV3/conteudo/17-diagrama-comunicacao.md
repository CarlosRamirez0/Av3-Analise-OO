# Diagrama de comunicação

> Colaboração na reserva de horário

## Leitura

Cada caixa identifica um participante de software no cenário UML e cada ligação rotulada representa troca de mensagens entre esses objetos; não é um canal de conversa com o cliente. Os números definem a ordem: (1) psicólogo solicita reserva à interface; (2) interface pede validação ao serviço; (3) serviço consulta conflito e persiste por repositório; (4) registra evento de auditoria; (5) publica aviso pelo adaptador. O serviço mantém as regras, o repositório persiste dados e o adaptador não decide reserva. Uma falha de aviso não desfaz a reserva. Este diagrama enfatiza colaboração e numeração; retornos e alternativas temporais estão na sequência 13.

## Rastreabilidade

Mesmo cenário de UC-07; nomes dos participantes correspondem a responsabilidades das classes e componentes.
