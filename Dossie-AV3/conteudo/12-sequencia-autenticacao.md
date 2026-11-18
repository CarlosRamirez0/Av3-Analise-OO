# Sequência — autenticação

> Mensagens e alternativa de acesso negado

## Fluxo

Tela entrega credencial ao serviço de autenticação; o serviço consulta conta/verificador, avalia estado e registra tentativa. Credencial inválida e conta bloqueada recebem resposta externa genérica para reduzir enumeração.

## Segurança

O verificador de senha nunca retorna à tela. Sessão só é emitida para conta ativa. Eventos de auditoria não contêm senha nem token.

## Rastreabilidade

UC-01, RF-001, RN-001 e RN-003; classes Usuario, Autenticacao e RegistroAuditoria.
