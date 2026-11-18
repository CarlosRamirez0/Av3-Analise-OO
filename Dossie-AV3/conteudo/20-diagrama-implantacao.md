# Diagrama de implantação

> Nós e comunicação proposta

## Leitura

Navegador comunica-se via HTTPS/TLS com ambiente da aplicação; aplicação acessa banco em canal privado e serviço de notificação por HTTPS autenticado. Backups e segredos ficam protegidos no ambiente operacional.

## Limitações

Topologia conceitual: disponibilidade, redundância, região, RPO/RTO e dimensionamento não foram fornecidos. Definir com stakeholders na futura arquitetura; não alegar certificação ou nível de segurança apenas pelo desenho.
