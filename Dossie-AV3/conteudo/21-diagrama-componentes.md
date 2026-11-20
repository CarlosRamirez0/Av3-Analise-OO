# Diagrama de componentes

> Interfaces e partes substituíveis

## Leitura

Cada componente é uma parte substituível da solução; elipses nomeiam contratos. Setas “requer” mostram o consumidor da interface e “oferece/implementa” apontam para o componente que atende o contrato: a interface web dos perfis autenticados usa API; API usa identidade, agenda e consultas administrativas; domínio de agenda e consultas dependem do repositório; serviço de autorização aplica regras fixas por cargo e contexto; auditoria registra operações e consultas sensíveis. A consulta administrativa reúne painel e histórico, mas aplica regras próprias de acesso para cada caso. As interfaces isolam detalhes de armazenamento e do serviço externo. Falha no adaptador de notificação não altera estado confirmado; nenhum componente fornece prontuário, chat ou canal de contato com psicólogo. A conta do cliente não implica um portal com funções além das especificadas; o link de oferta é restrito à confirmação operacional.

## Fronteira

O desenho é lógico e não fixa linguagem, framework, provedor ou topologia comercial. Interfaces precisam ser nomeadas nas especificações arquiteturais finais.
