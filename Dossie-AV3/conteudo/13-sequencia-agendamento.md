# Sequência — agendamento

> Criar, confirmar, cancelar ou remarcar com autorização

## Fluxo

Leia de cima para baixo no tempo. O ator autorizado solicita uma ação; a aplicação valida tipo da conta e vínculo; o repositório carrega estado e intervalo atuais; o serviço valida transição e conflitos, grava a mudança e solicita auditoria/notificação. Na criação, o estado inicial é AGENDADO; confirmação leva a CONFIRMADO; cancelamento leva a CANCELADO; remarcação mantém o cliente e psicólogo, encerra o registro anterior como REMARCADO e cria um novo registro ligado a ele. A alternativa destacada representa tipo/contexto sem autorização, estado incompatível ou conflito: recusar sem alteração. Falha de notificação não reverte estado persistido.

## Concorrência

Revalidar e gravar precisam ser uma operação consistente na implementação futura. Duas reservas simultâneas não podem ultrapassar RN-004; remarcação preserva o antigo e cria o novo de modo atômico. A transação/restrição técnica será definida no projeto de implementação.

## Rastreabilidade

UC-07, RF-008/009, RN-002/004/010 e RNF-001/005/006.
