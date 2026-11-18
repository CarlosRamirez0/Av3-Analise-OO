# Sequência — agendamento

> Autorização, conflito e persistência

## Fluxo

A interface solicita reserva; serviço confere identidade, papel e vínculo; consulta disponibilidade e conflitos; persiste estado; registra auditoria e publica aviso. A figura apresenta a sequência feliz e a alternativa resumida.

## Concorrência

A verificação e gravação precisam ser protegidas como operação consistente na implementação futura. Duas reservas simultâneas não podem ultrapassar RN-004; a transação/restrição técnica será definida no projeto de implementação.

## Rastreabilidade

UC-07, RF-006/008, RN-002/004 e RNF-001/006.
