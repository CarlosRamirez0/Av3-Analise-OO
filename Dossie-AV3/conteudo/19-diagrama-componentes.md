# Diagrama de componentes

> Interfaces e partes substituíveis

## Leitura

Portal chama API; identidade/autorização controla as operações; domínio de agenda coordena regras; persistência, auditoria e notificação são dependências mediadas por interfaces. Falha de adaptador externo não altera estado de domínio.

## Fronteira

O desenho é lógico e não fixa linguagem, framework, provedor ou topologia comercial. Interfaces precisam ser nomeadas nas especificações arquiteturais finais.
