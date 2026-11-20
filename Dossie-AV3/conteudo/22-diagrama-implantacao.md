# Diagrama de implantação

> Nós e comunicação proposta

## Leitura

As caixas maiores delimitam nós/ambientes; os elementos internos representam artefatos ou ambientes de execução propostos. Siga as conexões: navegador de administrador, psicólogo ou atendente autenticado usa HTTPS/TLS até a interface interna; a interface chama serviços no ambiente da aplicação; serviços acessam o banco por canal privado e o gateway por HTTPS autenticado; banco produz cópia de backup protegida. O cliente não usa esse portal nem conversa com o psicólogo por ele; o fluxo externo serve somente à notificação operacional da oferta, enquanto decisão e estado da reserva permanecem na PPI. Trata-se de topologia conceitual, sem fornecedor, região ou tecnologia comprometidos.

## Limitações

Topologia conceitual: disponibilidade, redundância, região, RPO/RTO e dimensionamento não foram fornecidos. Definir com stakeholders na futura arquitetura; não alegar certificação ou nível de segurança apenas pelo desenho.
