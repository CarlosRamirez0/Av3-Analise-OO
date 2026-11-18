# Guia de trabalho — AV3 de Modelagem Orientada a Objetos

## Solução definida para o dossiê

A solução de referência passa a ser a **Plataforma Psicologia Integrada (PPI)**. Antes de elaborar ou alterar qualquer artefato, leia o enunciado original [AV3-AOO.pdf](AV3-AOO.pdf) e [Dossie-AV3/README.md](Dossie-AV3/README.md). O PDF define os critérios de avaliação e os entregáveis obrigatórios; o README fixa a solução, atores, inovação (lista de espera com confirmação humana), limites de privacidade, premissas e regras centrais. Os PDFs devem refletir ambos. Mudanças posteriores precisam atualizar o README, este guia, a matriz e todos os documentos dependentes. A proposta continua sendo modelagem, sem implementação.

## Padrão gráfico obrigatório dos PDFs

Usar o padrão acadêmico do PDF de referência fornecido: papel A4; margens superior/esquerda de 3 cm e inferior/direita de 2 cm; Times New Roman 12 pt no corpo; entrelinha 1,5; parágrafos justificados com recuo de primeira linha; títulos em preto, negrito e caixa alta; tabelas e diagramas monocromáticos em preto/cinza. Capa com instituição, curso, autores, título, natureza do trabalho, cidade e ano centralizados; não imprimir número na capa. Páginas internas com numeração no alto à direita, sem faixa colorida, tarja ou rodapé decorativo. Manter o mesmo padrão em todos os PDFs. Não reduzir fonte para acomodar conteúdo; quebrar em páginas ou reorganizar o diagrama.

## Finalidade e limite

Este arquivo orienta o trabalho a partir do enunciado `AV3-AOO.pdf`. A AV3 pede um **dossiê completo e rastreável de modelagem** para uma plataforma de apoio a psicólogos de diversas áreas. O produto é uma especificação capaz de orientar uma implementação futura por outra equipe.

**Escopo desta etapa:** modelar o domínio e discutir decisões, riscos e dificuldade. Não programar o sistema, não criar banco executável nem inventar dados reais de pacientes. O PDF permite DDL MySQL apenas como bônus técnico; não é necessário para a modelagem.

## Problema e objetivo

Informações de usuários, permissões, profissionais, clientes/pacientes, agenda, atendimentos e documentos estão dispersas. A organização precisa compreender quem pode realizar cada operação e acessar cada dado, com segurança, auditoria e proteção de credenciais. A plataforma deve unificar esses processos sem presumir que todos os psicólogos trabalham da mesma forma.

O dossiê deve manter um único produto coerente através de requisitos, casos de uso, classes, interações, estados, arquitetura e persistência. Toda decisão relevante deve ser rastreável e justificada.

## Escopo funcional inicial

- Identidade e acesso: autenticação, usuários, perfis, permissões, ativação e bloqueio.
- Administração: gestão de usuários, profissionais, clientes/pacientes e consulta de auditoria.
- Psicólogos: perfil profissional, áreas de atuação e vínculos com clientes/pacientes.
- Clientes/pacientes: cadastro administrativo, situação e vínculo com psicólogo.
- Agenda: disponibilidade, agendamento, confirmação, cancelamento e situação.
- Atendimento: registro conceitual e histórico; usar somente exemplos fictícios.
- Inovação: definir uma função adicional de baixo risco e modelá-la integralmente. Sugestão inicial: lista de espera para horários liberados, sem automatizar decisões clínicas.

Atendente e cliente/paciente como usuários do sistema são opcionais no enunciado. Serviço externo de notificação também é opcional. Marcar claramente qualquer opção adotada.

## Atores

| Ator | Limite de responsabilidade |
|---|---|
| Administrador | Gerencia usuários, perfis, permissões, profissionais e clientes; consulta auditoria; só executa ações autorizadas. Nunca lê senha em texto puro. |
| Psicólogo | Mantém o perfil e acessa apenas clientes vinculados e funções profissionais autorizadas. |
| Atendente (opcional) | Apoia cadastros e consultas administrativas sem acesso a informação restrita. |
| Cliente/paciente (opcional) | Acessa somente conteúdo explicitamente disponibilizado a si próprio. |
| Serviço externo (opcional) | Envia notificações ou integra agenda, por interface definida. |

Não confundir ator com papel de autorização: uma pessoa pode ter uma conta e um ou mais papéis, conforme regra a definir. O Administrador ter poderes operacionais não elimina autorização, auditoria ou minimização de acesso.

## Modelo conceitual inicial

Este é um ponto de partida, a confirmar e detalhar nos artefatos. Evitar generalização de classes sem relação “é um” clara.

```plantuml
@startuml
hide circle
skinparam classAttributeIconSize 0

class Usuario {
  -id: UUID
  -nome: String
  -email: String
  -hashSenha: String
  -status: StatusUsuario
  +autenticar(credencial)
  +ativar()
  +bloquear(motivo)
}
class Papel { -id: UUID; -nome: String }
class Permissao { -id: UUID; -codigo: String; -descricao: String }
class Psicologo {
  -registroProfissional: String
  +atualizarPerfil()
  +vincularCliente(cliente)
}
class AreaAtuacao { -id: UUID; -nome: String }
class Cliente { -id: UUID; -nome: String; -status: StatusCliente }
class VinculoProfissional {
  -id: UUID
  -inicio: Date
  -fim: Date [0..1]
  -status: StatusVinculo
}
class Disponibilidade { -id: UUID; -inicio: DateTime; -fim: DateTime }
class Agendamento {
  -id: UUID
  -inicio: DateTime
  -fim: DateTime
  -status: StatusAgendamento
  +confirmar()
  +cancelar(motivo)
  +concluir()
}
class Atendimento {
  -id: UUID
  -inicioReal: DateTime [0..1]
  -fimReal: DateTime [0..1]
  -status: StatusAtendimento
  +registrarConclusao()
}
class EntradaListaEspera {
  -id: UUID
  -preferencia: Intervalo
  -status: StatusListaEspera
}
class OfertaHorario {
  -id: UUID
  -inicioOferta: DateTime
  -fimOferta: DateTime
  -status: StatusOferta
  -hashToken: String
  -expiraEm: DateTime
  +aceitar(token)
  +recusar()
  +expirar()
}
class RegistroAuditoria {
  -id: UUID
  -instante: DateTime
  -acao: String
  -resultado: String
  -referenciaAlvo: String
}

Usuario "1" -- "0..*" Papel : recebe
Papel "*" -- "*" Permissao : concede
Usuario <|-- Psicologo
Psicologo "*" -- "*" AreaAtuacao
Psicologo "1" -- "0..*" VinculoProfissional
Cliente "1" -- "0..*" VinculoProfissional
Psicologo "1" -- "0..*" Disponibilidade
Psicologo "1" -- "0..*" Agendamento
Cliente "1" -- "0..*" Agendamento
Agendamento "1" -- "0..1" Atendimento : origina
Cliente "1" -- "0..*" EntradaListaEspera
EntradaListaEspera "1" -- "0..*" OfertaHorario
OfertaHorario "0..1" -- "0..1" Agendamento : converte em
Usuario "1" -- "0..*" RegistroAuditoria : executa
@enduml
```

### Decisões e questões a resolver antes de fechar os diagramas

1. **Conta e perfis de domínio:** o esboço usa `Psicologo` como especialização de `Usuario`. Confirmar se clientes terão conta; se não, `Cliente` não deve herdar de `Usuario`. Definir se atendente e administrador são papéis, subtipos ou ambos. Preferir composição de papéis quando uma conta puder acumular funções.
2. **Relacionamento profissional-cliente:** usar entidade associativa `VinculoProfissional`, não uma FK direta, para representar início/fim, situação e histórico. Definir se vários profissionais podem acompanhar a mesma pessoa e as regras de acesso quando o vínculo termina.
3. **Agendamento e atendimento:** manter conceitos distintos. Definir transições, conflitos de horário, fuso, duração, remarcação e se atendimento pode existir sem agendamento.
4. **Dados clínicos e documentos:** o enunciado exige registro conceitual, não prontuário detalhado. Não modelar notas clínicas, diagnósticos ou documentos sensíveis sem necessidade explícita e regra de acesso/retensão aprovada pelo grupo.
5. **Inovação:** a solução definida usa lista de espera com confirmação por link de uso único, escopo limitado à oferta e expiração. O cliente não tem conta; o atendente registra sua preferência. Modelar `EntradaListaEspera` e `OfertaHorario` separadamente; a oferta identifica profissional/horário, estado, validade e hash do token. Propagar essa decisão a requisitos, casos, classes, sequências, máquina de estados e persistência.
6. **Acesso e auditoria:** distinguir autenticação, autorização e auditoria. Definir negação padrão, checagem do vínculo, registro de consultas/alterações sensíveis, campos auditados e política de retenção. Hash de senha não é senha recuperável.

As perguntas acima são lacunas do enunciado, não fatos. Registrar as respostas e premissas no dossiê; não apresentar suposições como regras fornecidas pela organização.

## Requisitos candidatos para iniciar o dossiê

IDs são uma proposta inicial; revisar e completar com critérios de aceite testáveis.

### Funcionais

- RF-001 — O sistema deve autenticar usuários ativos sem armazenar nem exibir senha em texto puro.
- RF-002 — O administrador deve criar, consultar, atualizar, ativar e bloquear usuários conforme permissões.
- RF-003 — O administrador deve atribuir papéis e permissões; operações não autorizadas devem ser negadas.
- RF-004 — O administrador deve cadastrar e manter perfis profissionais e áreas de atuação.
- RF-005 — Usuário administrativo autorizado deve cadastrar clientes e manter sua situação.
- RF-006 — O sistema deve criar, encerrar e consultar vínculos entre psicólogos e clientes, mantendo histórico.
- RF-007 — O psicólogo deve gerenciar suas disponibilidades.
- RF-008 — Usuário autorizado deve agendar, confirmar, remarcar ou cancelar, respeitando disponibilidade e conflitos.
- RF-009 — O psicólogo deve consultar os agendamentos de sua atuação autorizada.
- RF-010 — O psicólogo deve registrar a realização ou não realização do atendimento ligado ao agendamento, conforme regra acordada.
- RF-011 — O sistema deve registrar eventos administrativos e de acesso relevantes para auditoria sem incluir segredos.
- RF-012 — O sistema deve registrar preferências de espera, ofertar horários compatíveis e permitir confirmação por link de uso único.

### Não funcionais candidatos

- RNF-001 — Segurança: controle de acesso por papel e contexto de vínculo, com negação por padrão.
- RNF-002 — Proteção de dados: exibir apenas dados necessários à função autorizada; credenciais nunca são recuperáveis em texto puro.
- RNF-003 — Auditabilidade: ações críticas identificam ator, instante, ação, alvo e resultado, sem registrar credenciais ou conteúdo clínico desnecessário.
- RNF-004 — Manutenibilidade: módulos e responsabilidades têm baixo acoplamento e rastreabilidade entre requisitos e modelos.
- RNF-005 — Capacidade de interação: fluxos identificam erros de entrada, conflitos de horário e ações irreversíveis antes da confirmação.
- RNF-006 — Confiabilidade: transições inválidas são recusadas; falhas de notificação externa não alteram silenciosamente o estado do agendamento.
- RNF-007 — Flexibilidade: áreas de atuação são dados configuráveis; regras específicas de cada área não ficam presumidas em heranças artificiais.

Os RNFs precisam de métricas/limiares acordados pelo grupo quando aplicável (por exemplo, tempo de resposta, disponibilidade, recuperação). Não inventar números sem premissa explícita.

### Regras de negócio candidatas

- RN-001 — Somente conta ativa com credenciais válidas inicia sessão.
- RN-002 — Toda operação exige permissão compatível e, para dados de cliente, vínculo profissional ativo ou autorização administrativa explicitamente definida.
- RN-003 — Nenhum perfil pode consultar senha em texto puro; armazenar somente verificador/hash apropriado.
- RN-004 — Um psicólogo não pode ter dois agendamentos sobrepostos em sua agenda; definir também conflito por cliente e disponibilidade.
- RN-005 — Agendamento só pode ser confirmado se estiver em estado elegível e não houver conflito.
- RN-006 — Cancelamento, conclusão e bloqueio devem preservar histórico e ator responsável; não apagar evidência auditável.
- RN-007 — Encerrar vínculo impede novo acesso profissional ao cliente conforme política definida, preservando histórico e auditoria.
- RN-008 — Usar dados fictícios nos exemplos e demonstrações; dados reais de pacientes são proibidos.
- RN-009 — Token de confirmação de oferta é imprevisível, armazenado apenas como hash, restrito a uma oferta, expirável, de uso único e invalidado após uso; nunca permite consultar cadastro, agenda ou histórico.

Especificar exceções, limites e política de retenção antes de tratar essas regras como definitivas.

## Casos de uso para especificar

1. UC-01 Autenticar usuário (ator: usuário; exceções: credencial inválida, conta bloqueada).
2. UC-02 Gerenciar contas, papéis e permissões (administrador).
3. UC-03 Gerenciar perfil e área de atuação (psicólogo/administrador, conforme regra).
4. UC-04 Cadastrar cliente (administrador ou atendente autorizado).
5. UC-05 Manter vínculo profissional-cliente (administrador e/ou psicólogo autorizado).
6. UC-06 Gerenciar disponibilidade (psicólogo).
7. UC-07 Criar/confirmar/remarcar/cancelar agendamento (atores a definir).
8. UC-08 Registrar resultado do atendimento (psicólogo vinculado).
9. UC-09 Consultar auditoria (administrador com permissão específica).
10. UC-10 Usar inovação escolhida.

Cada especificação textual deve conter objetivo, atores, pré-condições, pós-condições, fluxo principal, alternativos e exceções. Produzir pelo menos três diagramas de sequência para casos críticos (sugestão: autenticação/autorização, agendamento sem conflito, encerramento do vínculo e acesso negado).

## Persistência conceitual inicial

Tabelas candidatas: `usuario`, `papel`, `permissao`, `usuario_papel`, `papel_permissao`, `psicologo` (perfil associado a usuário), `area_atuacao`, `psicologo_area`, `cliente`, `vinculo_profissional`, `disponibilidade`, `agendamento`, `atendimento`, `entrada_lista_espera`, `oferta_horario`, `registro_auditoria`. `oferta_horario` guarda a oportunidade individual, seu estado, prazo e hash de token; esses dados não pertencem à entrada permanente da fila.

- PKs estáveis; FKs correspondem às multiplicidades UML.
- Restrições `UNIQUE` para e-mail/login e identificador profissional no escopo correto; `NOT NULL` para campos essenciais.
- Relações muitos-para-muitos têm tabelas associativas (`usuario_papel`, `papel_permissao`, `psicologo_area`).
- `vinculo_profissional` mantém datas/status e não é substituído por associação direta simples.
- Preferir inativação/encerramento a exclusão física de registros com histórico; declarar política e exceções.
- Dicionário precisa registrar tipo, nulabilidade, domínio, regra, origem e dado sensível para cada campo.
- Explicar mapeamento classe ↔ tabela e atributo ↔ coluna; justificar normalização e estratégia de herança.

Não fechar o DER antes de fixar multiplicidades e ciclos de vida nos modelos UML.

## Diagramas e demais entregáveis obrigatórios do PDF

O dossiê deve prever todos estes itens, com fontes editáveis e exportações legíveis:

- Visão, contexto, fronteiras, problema, objetivos, premissas e restrições.
- Glossário; stakeholders e atores.
- Requisitos RF/RNF, regras RN, histórias ou especificações equivalentes, critérios de aceite verificáveis.
- Diagrama de contexto; casos de uso; especificações textuais dos casos.
- Classes de domínio (atributos, operações, visibilidade, tipos, relações, multiplicidades); diagrama de objetos.
- Sequência para pelo menos três casos críticos; comunicação; atividades; máquina de estados.
- Pacotes, componentes/interfaces e implantação.
- DER lógico, modelo relacional, dicionário de dados, mapeamento objeto-relacional, integridade e normalização.
- Matriz de rastreabilidade entre problema, requisito, caso, classe, interação, persistência, qualidade e validação.
- Plano de qualidade selecionando ao menos cinco características da ISO/IEC 25010:2023 com critérios/evidências; qualidade em uso conforme ISO/IEC 25019:2023 quando pertinente.
- Aplicação de ciclo de vida e autoavaliação simplificada do processo, com quadro Processo → Objetivo → Atividades → Produto → Evidência → Situação → Melhoria.
- Decisões, limitações, referências e conclusão.
- Organização do repositório e README, fontes dos diagramas, relatório da função e atuação de cada integrante.
- Vídeo-pitch com pelo menos dois alunos falando, cobrindo problema, solução, inovação, modelos, qualidade, decisões e próximos passos.

Referências históricas retiradas (ISO/IEC 9126-1 e ISO/IEC 15504) devem ser identificadas como tais. O PDF indica ISO/IEC 25010:2023, ISO/IEC 25019:2023, família ISO/IEC 330xx, ISO/IEC/IEEE 12207:2026, 29148:2018, 42010:2022 e UML 2 / ISO/IEC 19505-2:2012. Explicar como cada referência escolhida influencia artefatos; evitar lista decorativa.

## Rastreabilidade e revisão de consistência

Manter uma matriz com ao menos: problema/objetivo → RF/RNF/RN → UC → classes/operações → mensagens/estados → tabela/colunas → característica de qualidade → critério de aceite/evidência. Nenhum item significativo deve ficar órfão. Mudança em requisito deve disparar revisão de casos, classes, sequências, estados, DER e testes conceituais.

Verificar explicitamente as dez consistências do PDF: atores definidos; casos rastreados; conceitos representados no domínio; responsabilidades coesas; mensagens correspondem a operações; estados/transições coerentes; entidades persistentes mapeadas; FKs/multiplicidades alinhadas; dependências arquiteturais planejadas; impacto de mudanças propagado.

## Dificuldade e riscos de modelagem

**Dificuldade geral: alta para um trabalho acadêmico**, principalmente pelo volume de artefatos e exigência de coerência cruzada; não pela complexidade algorítmica. O escopo parece um sistema amplo, e o prazo/equipe não estão informados.

1. **Maior risco — segurança e privacidade:** papéis genéricos não bastam; acesso pode depender de vínculo, estado e finalidade. É fácil desenhar “administrador vê tudo” ou expor dados de saúde sem necessidade. Mitigar com matriz ator × recurso × operação × contexto, negação padrão e auditoria minimizada.
2. **Maior esforço — consistência entre muitos diagramas:** uma regra de agenda repercute em requisito, caso de uso, sequência, estado, classes, restrições relacionais e aceite. Mitigar usando IDs e matriz desde o início, mantendo nomes e estados iguais em todos os artefatos.
3. **Ambiguidade de domínio:** “cliente/paciente”, conta opcional, múltiplos profissionais, dados de atendimento e inovação não têm regra detalhada no enunciado. Mitigar com glossário, premissas explícitas e perguntas ao grupo/organização.
4. **Agenda e estados:** concorrência, fuso horário, sobreposição, remarcação e cancelamento geram casos alternativos. Mitigar com máquina de estados e regras invariantes explícitas antes de desenhar sequência.
5. **Arquitetura e persistência:** os diagramas podem divergir quanto a módulos, interfaces, multiplicidade e histórico. Mitigar derivando o DER do domínio revisado e mostrando classes/tabelas lado a lado.
6. **Normas e processo:** risco de citar padrões sem aplicar critérios observáveis ou tratar norma retirada como atual. Mitigar vinculando cada referência a uma evidência concreta e registrando situação histórica/atual como descrita pelo enunciado.
7. **Prazo e entrega do grupo:** são muitos artefatos, além do pitch, arquivos editáveis e relatório de contribuições. Mitigar dividindo responsáveis, integrando revisões frequentes e reservando uma etapa final para consistência e legibilidade.

## Ordem recomendada de trabalho

1. Confirmar inovação, glossário, papéis/contas, vínculo e limites dos dados de atendimento.
2. Fechar visão, fronteira, atores, premissas e RF/RNF/RN com critérios de aceite.
3. Especificar casos de uso e matriz de rastreabilidade inicial.
4. Modelar classes, multiplicidades, estados e invariantes de agenda/acesso.
5. Derivar objetos de cenário, sequências, comunicação e atividades dos casos aprovados.
6. Derivar DER, dicionário e mapeamento do modelo de domínio.
7. Definir pacotes/componentes/implantação e justificar dependências/interfaces.
8. Aplicar qualidade, ciclo de vida, autoavaliação de processo e referências.
9. Revisar matriz e checklist do PDF; consolidar dossiê, fontes editáveis, relatório e pitch.

## Regras para quem continuar o trabalho

- Leia este arquivo e o PDF antes de alterar o modelo.
- Sempre que receber uma tarefa, verifique explicitamente se o trabalho atende aos critérios do enunciado e às decisões registradas neste guia e no README; revise os artefatos afetados antes de considerar a tarefa concluída.
- Explique em texto o contexto da aplicação e a situação-problema, incluindo organização, necessidades, fronteiras e responsabilidades propostas. O diagrama de contexto é uma síntese visual complementar; não deve ser o único meio de explicar o contexto.
- Para cada tarefa, faça pelo menos duas passagens de conferência: uma para verificar conteúdo e aderência aos critérios; outra para verificar os arquivos finais, ordem, formatação e consistência antes de entregar.
- Preserve o limite: modelagem e discussão; não implementar funcionalidades sem pedido explícito.
- Não invente regras organizacionais como se fossem fatos. Rotule propostas, hipóteses e decisões pendentes.
- Não use dados reais de pacientes.
- Atualize todos os artefatos dependentes quando mudar uma decisão e mantenha IDs estáveis.
- Prefira responsabilidades coesas, baixo acoplamento e herança somente para “é um”. Justifique SOLID e padrões com evidência do modelo.
- Diagramas devem ter uma fonte editável canônica, legenda, finalidade e explicação textual; não manter cópias em formatos concorrentes. Classes, objetos, comunicação, componentes, implantação e DER usam fontes DOT em `Dossie-AV3/fontes/diagramas/`, renderizadas por `render_graphviz.mjs`. Os demais desenhos são definidos na função `diagram()` de `gerar_pdfs.py`. Ao alterar um diagrama, editar sua fonte ativa e conferir a imagem renderizada e a página do PDF. Não gerar arquivos `.puml` paralelos.
- Manter os PDFs individuais por tópico e compilar o arquivo final na sequência da seção 16 de `AV3-AOO.pdf` com `Dossie-AV3/fontes/montar_dossie.py`; executar a montagem e revisar a sequência sempre que mudar um PDF individual.
- Manter capa, folha de rosto (contracapa), resumo, sumário e glossário juntos em PDF independente dentro de `PDFs/00-Elementos-pre-textuais/`; esse arquivo deve iniciar também o PDF compilado. Não duplicar o glossário nos tópicos do corpo. O sumário deve refletir os números de página do PDF final.
- O texto editorial dos PDFs é mantido nos Markdown de `Dossie-AV3/conteudo/`, um arquivo por documento, incluindo elementos pré-textuais e conclusão/referências. Editar esses arquivos como fonte canônica; não reintroduzir parágrafos e tabelas diretamente em `gerar_pdfs.py`, `elementos_pre_textuais.py` ou `montar_dossie.py`. Títulos, subtítulos, parágrafos, listas e tabelas são lidos por `content_loader.py`.
- Ao alterar conteúdo, regenerar PDFs temáticos com `gerar_pdfs.py`, copiar/substituir os PDFs nas pastas temáticas e remontar `Dossie-AV3-completo.pdf` com `montar_dossie.py`; revisar extração do texto, paginação, sumário e aparência final.
- O glossário deve explicar os conceitos do domínio e os termos técnicos que aparecem nos artefatos: siglas de requisitos, UML, arquitetura, persistência/banco de dados, segurança, qualidade e normas. Rever os diagramas, dicionário, matriz e referências ao ampliar ou atualizar o vocabulário.
- Conferir PDFs com ferramentas próprias: extração de texto/metadados e estrutura de páginas com `pypdf`/Poppler; renderização em resolução adequada para revisão visual quando a legibilidade/diagramação precisar ser examinada. Não afirmar que uma conferência visual foi feita sem inspecionar as páginas renderizadas.
- A AV3 vale 10 pontos: 5 para modelagem e 5 para documentação/pitch; use os pesos e o checklist do PDF para priorizar revisão.
