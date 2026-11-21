# Revisão de conformidade com AV3-AOO.pdf

**Atualização:** 21/11/2026  
**Escopo:** conteúdo editável, PDFs individuais, dossiê compilado, fontes de diagramas e entregáveis listados no enunciado. Esta revisão distingue documentação que pode ser finalizada no repositório de evidências que somente a equipe pode confirmar.

## Resultado atual

Os principais artefatos de modelagem estão presentes e descrevem a PPI de forma coerente. A autoavaliação está no dossiê e o relatório de participação foi incluído como anexo do PDF compilado, mas ainda contém campos a preencher. O material não comprova a realização do processo pela equipe nem a gravação do pitch. A solução continua sendo uma modelagem, sem implementação, medição de software ou avaliação com participantes.

## Itens conferidos e estado

| Critério | Estado atual | Observação |
|---|---|---|
| Capa, resumo, identificação, contexto, escopo e premissas | Atende com decisões pendentes | Integrantes e dados acadêmicos estão identificados. Parâmetros de operação ainda precisam de validação da equipe/organização. |
| Atores, glossário, requisitos, regras, histórias e casos de uso | Atende com validação pendente | RF-001 a RF-015 e UC-01 a UC-13 têm rastreabilidade; algumas decisões de negócio seguem abertas. |
| Diagramas estruturais e comportamentais | Atende com revisões conceituais indicadas | Fontes editáveis estão no repositório. O diagrama de comunicação foi reorganizado para leitura em retrato; atividades identificam raias, decisões e paralelismo. |
| Diagrama de classes | Atende com escopo conceitual explícito | Visibilidades, tipos de operações e multiplicidades aparecem; perfis sem comportamento próprio, objeto de referência e registro imutável são justificados. Não há herança artificial; composição entrada–oferta está indicada. |
| Máquina de estados | Atende após explicitar transições | `ENVIADA` representa solicitação na fila de saída; `OFERTADA`, despacho aceito e janela de resposta iniciada. Eventos, condições, recusas, expiração e consumo do token são descritos. |
| Persistência, DER e dicionário | Atende como modelo relacional proposto | PK/FK, nulabilidade, N:M, histórico e mapeamento estão documentados. O dicionário classifica origem e sensibilidade operacional dos campos; políticas de retenção e contato continuam sujeitas à validação. |
| Princípios de orientação a objetos e SOLID | Atende como justificativa de modelagem | Princípios são ligados a classes, relações, pacotes e contratos, com limites de polimorfismo e implementação futura declarados. |
| Qualidade e normas | Atende parcialmente, sem medição de software | Há nove características da ISO/IEC 25010:2023 e avaliação conceitual conforme ISO/IEC 25019:2023. A evolução histórica 9126-1/SQuaRE e 15504/330xx está explicada; metas de desempenho/uso dependem de validação e contexto. |
| Matriz de rastreabilidade | Atende no nível de cenário conceitual | RF e RNF apontam para roteiros TCF/TCQ identificados; são cenários propostos para revisão, não testes executados. |
| Conclusão, limitações e referências | Atende | Conclusão e referências estão incorporadas ao PDF compilado. |
| Relatório de participação | Parcialmente preenchido | O relatório registra os três integrantes, a participação conjunta em leitura/revisão/avaliação das tabelas e diagramas e as responsabilidades informadas. Ainda cabe à equipe conferir datas e evidências específicas; o arquivo do vídeo-pitch precisa ser anexado ao pacote final. |
| Autoavaliação do processo | Pendente da equipe | Planejamento, configuração, validação e melhoria ainda têm estados a preencher/comprovar com evidências, responsáveis e datas reais. |
| Vídeo-pitch | Pendente da equipe | Não há arquivo de vídeo no repositório. A equipe precisa gravar com pelo menos dois alunos, substituir os placeholders e alinhar a fala à versão final. |
| Validação das premissas operacionais | Pendente da equipe/organização | Fuso, duração/tolerância, cancelamento, retenção, canal/prazo da oferta e metas quantitativas de qualidade não foram fornecidos pela situação-problema. O painel foi especificado com totais agregados de agenda e atendimentos. |

## Correções documentais aplicadas nesta revisão

- Atualizada a matriz com um cenário conceitual identificado por requisito funcional e não funcional.
- Completados tipos de parâmetros/retornos nas operações representadas no diagrama de classes.
- Explicitadas origem e sensibilidade operacional dos dados no dicionário, sem apresentar a classificação como enquadramento jurídico.
- Explicada a evolução da ISO/IEC 9126-1 para SQuaRE/ISO/IEC 25010 e da ISO/IEC 15504 para partes da família ISO/IEC 330xx.
- Alinhadas a conclusão e a fala do pitch ao modelo de conta de cliente já existente.
- Incluído o relatório de participação como anexo do dossiê compilado, com funções e atuações informadas pela equipe; o vídeo-pitch permanece por anexar.
- Atualizado o ciclo da oferta para distinguir fila de envio de despacho aceito, com eventos e condições explícitos.

## Verificações finais

Antes da entrega, regenerar os PDFs a partir das fontes canônicas e conferir a versão final compilada. A avaliação de processo, a contribuição individual, a validação das premissas e a participação no vídeo não podem ser inferidas dos artefatos; devem ser registradas pela equipe. Não há implementação nem dados reais de pacientes.
