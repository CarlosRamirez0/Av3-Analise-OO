# Sequência — autenticação

> Mensagens e alternativa de acesso negado

## Fluxo

Leia de cima para baixo no eixo do tempo. Cabeçalhos identificam os participantes; linhas verticais tracejadas são suas linhas de vida; setas horizontais numeradas representam chamadas e respostas. A tela encaminha a credencial ao serviço, que busca conta/verificador, avalia estado e registra tentativa. Só após validação de credencial e estado ATIVO é emitida sessão. Credencial inválida e conta bloqueada recebem resposta externa genérica para reduzir enumeração.

## Segurança

O verificador de senha nunca retorna à tela. Sessão só é emitida para conta ativa. Eventos de auditoria não contêm senha nem token.

## Rastreabilidade

UC-01, RF-001, RN-001 e RN-003; classes Usuario, Autenticacao e RegistroAuditoria.
