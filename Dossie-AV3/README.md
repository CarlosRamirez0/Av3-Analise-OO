# Proposta de solução — Plataforma Psicologia Integrada

**Documento de referência para todos os artefatos do dossiê AV3**  
Centro Universitário Jorge Amado · Modelagem Orientada a Objetos · AV3

## Solução em uma frase

A **Plataforma Psicologia Integrada (PPI)** centraliza a administração de contas, perfis de psicólogos, cadastro administrativo de clientes, vínculos profissionais, disponibilidade, agendamentos e o registro mínimo de realização do atendimento, com autorização definida por tipo fixo de conta e contexto, trilha de auditoria e proteção das credenciais.

## Problema que resolve

A organização mantém cadastros, permissões, atendimentos e agenda em ferramentas dispersas, sem clareza sobre responsabilidades e acesso. A PPI oferece um modelo único para organizar esses processos e seus dados, deixando explícitos os limites entre administração, atuação profissional e informação restrita.

## Usuários e responsabilidades

- **Administrador:** administra contas, profissionais, clientes e auditoria e consulta o painel geral. O painel apresenta, de forma agregada, a quantidade de agendamentos no período selecionado, os atendimentos realizados e os agendamentos cancelados; não exibe conteúdo clínico nem identificação de clientes.
- **Psicólogo:** administra seu perfil e disponibilidade, consulta clientes com vínculo ativo e acompanha os próprios agendamentos.
- **Atendente (opcional no enunciado, incluído nesta proposta):** realiza cadastros administrativos autorizados; não acessa conteúdo de atendimento.
- **Cliente/paciente:** tem conta com cargo Cliente e perfil próprio, criados por administrador ou atendente autorizado; autocadastro não está no escopo. Só consegue entrar após a conta existir e estar ativa. A política segura de entrega/ativação da credencial inicial ainda precisa ser definida. Consulta somente seus agendamentos e pode responder a uma oferta da lista de espera por link de uso único, restrito àquela oferta; o link não dá acesso à conta, agenda geral ou histórico. Não há canal para iniciar contato ou trocar mensagens com o psicólogo pela PPI.
- **Serviço externo de notificação:** envia aviso de confirmação/cancelamento por uma interface substituível. Falha externa não muda o estado confirmado no sistema.

## Escopo incluído

1. Autenticar conta ativa e aplicar autorização pelo cargo da conta e pelo contexto.
2. Administrar usuários e seus cargos; as regras de autorização ficam na lógica da aplicação.
3. Manter perfil profissional, registro e áreas de atuação.
4. Cadastrar cliente e manter vínculos profissionais com histórico.
5. Registrar disponibilidade e gerenciar agendamentos, sem sobreposição do psicólogo ou cliente.
6. Registrar somente o resultado operacional mínimo do atendimento (realizado ou não realizado) e seus horários; cancelamento é estado do agendamento. Não há prontuário, diagnóstico, nota de sessão ou documento clínico.
7. Auditar alterações administrativas e operações de acesso sensíveis, minimizando os dados registrados.
8. **Inovação escolhida:** lista de espera para encaixe em horários liberados. Preferências podem ser registradas por atendente autorizado. Quando surgir vaga compatível, o sistema sinaliza a oportunidade por notificação; a pessoa confirma por link de uso único. A confirmação revalida a vaga e exige ação humana; o sistema não confirma automaticamente consulta nem toma decisão clínica.
9. Consultar painel geral administrativo com três totais agregados: quantidade de agendamentos no período selecionado, atendimentos realizados e agendamentos cancelados. A consulta não apresenta nomes, identificadores de clientes nem conteúdo clínico.
10. Consultar histórico mínimo de atendimentos com vínculo ativo para psicólogo e conforme regra administrativa fixa para administrador; atendente não acessa.
11. Permitir que cliente autenticado consulte somente os próprios agendamentos.

## Fora de escopo

- Prontuário eletrônico, diagnóstico, evolução clínica e conteúdo de sessão.
- Teleatendimento, cobrança, convênio, prescrição e decisão clínica automatizada.
- Funções de cliente além de autenticar, consultar os próprios agendamentos e responder a uma oferta por link restrito.
- Canal de contato ou troca de mensagens entre cliente e psicólogo dentro da plataforma; isso não foi especificado na orientação e não faz parte desta proposta.
- Sincronização bidirecional com calendários externos.
- Implementação executável, API, banco físico e DDL. Este trabalho é modelagem e documentação.

## Premissas e decisões de modelagem

- Cada conta (`Usuario`) tem exatamente um `Cargo`: Psicólogo, Administrador, Atendente ou Cliente. CARGO é uma tabela de referência com quatro registros fixos; cada usuário aponta para um cargo por FK direta. A aplicação define operações e verifica contexto/vínculo, sem tabela de permissões delegáveis. `Psicologo` e `Cliente` são perfis associados às respectivas contas.
- Atendente autorizado pode registrar preferências em nome do cliente. A confirmação de oferta usa token de escopo único, validade definida e uso único; esse link continua restrito à resposta da oferta e não substitui a conta do cliente.
- `VinculoProfissional` é entidade associativa temporal; encerra acesso profissional novo quando inativo, sem apagar histórico.
- `Agendamento` e `Atendimento` são conceitos separados. Um agendamento pode originar no máximo um registro mínimo de atendimento. Atendimento sem agendamento fica fora do escopo inicial.
- Agendamento segue estados AGENDADO, CONFIRMADO, CANCELADO ou REMARCADO. Remarcar encerra o original e cria novo registro ligado a ele; não sobrescreve histórico. Atendimento guarda apenas resultado operacional e horários.
- Psicólogo consulta o histórico mínimo somente de clientes com vínculo ativo; administrador segue regra fixa e finalidade administrativa explícita. O painel administrativo mostra totais agregados de agendamentos no período selecionado, atendimentos realizados e agendamentos cancelados, sem identificar clientes nem exibir conteúdo clínico.
- O horário é armazenado como instante com fuso/offset explícito e apresentado no fuso configurado da organização. A política de fuso precisa ser confirmada.
- Sobreposição é proibida para o psicólogo e para o cliente. Regras de tolerância, duração, antecedência, remarcação e cancelamento são configuráveis após validação da organização.
- A entrada da lista de espera registra preferência e situação. Cada oportunidade enviada é uma `OfertaHorario` separada, com profissional, intervalo, estado, validade e hash do token; a confirmação aceita ou encerra aquela oferta, não a conta do cliente.
- O link da lista de espera serve somente para aceitar/recusar uma oferta operacional; ele não é chat, canal de contato com o psicólogo nem acesso geral à plataforma. A orientação não define como cliente e psicólogo iniciariam comunicação.
- Senhas nunca são armazenadas ou exibidas em texto puro; o modelo registra apenas um verificador seguro. Detalhes criptográficos pertencem ao projeto técnico futuro.
- Auditoria registra ator, instante, ação, alvo e resultado, sem segredo ou narrativa clínica.

## Regras centrais propostas

- **RN-001:** apenas contas ativas com credenciais válidas iniciam sessão.
- **RN-002:** a aplicação autoriza conforme cargo e contexto; dados de cliente também requerem vínculo profissional ativo, salvo regra administrativa explicitamente definida.
- **RN-003:** senha em texto puro nunca é persistida, consultada ou auditada.
- **RN-004:** não pode haver sobreposição de agendamentos ativos para o mesmo psicólogo ou cliente.
- **RN-005:** confirmar vaga da lista de espera revalida disponibilidade e conflitos antes de criar o agendamento.
- **RN-006:** cancelamento, encerramento de vínculo e bloqueio preservam histórico e autoria; não apagam evidências.
- **RN-007:** o atendente não acessa o registro de atendimento.
- **RN-008:** toda demonstração usa dados inteiramente fictícios.
- **RN-009:** token de confirmação de oferta é imprevisível, armazenado somente como hash, restrito à oferta, expirável e de uso único; não autoriza consulta a cadastro, agenda ou histórico.
- **RN-010:** agendamento só transita entre estados permitidos; cancelados e remarcados permanecem no histórico; remarcação mantém o mesmo cliente e psicólogo e cria novo registro ligado ao anterior.
- **RN-011:** histórico de atendimento só é consultado por psicólogo com vínculo ativo ou administrador conforme regra administrativa explícita; atendente não acessa.
- **RN-012:** painel geral é acessível apenas ao administrador autorizado e apresenta a quantidade de agendamentos no período selecionado, atendimentos realizados e agendamentos cancelados em totais agregados, sem identificar clientes nem exibir conteúdo clínico.
- **RN-013:** cliente autenticado consulta somente agendamentos do próprio perfil; não consulta histórico de atendimento nem dados de outro cliente.

Estas são decisões de modelagem propostas pelo grupo, pois o enunciado não detalha todos esses comportamentos. Validar com a equipe/docente e identificar no dossiê o que mudar.

## Visão de domínio resumida

`Usuario` referencia exatamente um registro de `Cargo`: Psicólogo, Administrador, Atendente ou Cliente. A aplicação decide a autorização segundo o cargo e o contexto da operação; não há associação Cargo-Permissao nem delegação individual de direitos. As contas de Psicólogo e Cliente têm perfis próprios; o perfil do psicólogo tem áreas de atuação, disponibilidades e vínculos com clientes. `VinculoProfissional` liga psicólogo e cliente por período e situação. `Agendamento` associa psicólogo e cliente a um intervalo e preserva o estado de cada reserva; a remarcação liga o novo registro ao anterior. Pode gerar um `Atendimento` mínimo consultável conforme autorização. `RegistroAuditoria` referencia o ator e a operação. O painel geral lê dados administrativos existentes, sem tabela de conteúdo clínico. `EntradaListaEspera` pertence a um cliente e define disponibilidade/preferências. Cada `OfertaHorario` pertence a uma entrada e referencia um intervalo de um psicólogo; tem estado, validade e hash do token. O token só permite responder àquela oferta; as demais funções do cliente exigem sua conta e seguem as regras de acesso do sistema.

## Critérios de sucesso do modelo

- Uma equipe externa consegue entender atores, regras, fluxos, estados, dados e fronteiras sem decisões implícitas.
- Cada caso de uso tem requisito e critério de aceite; cada operação modelada tem responsável conhecido.
- Mensagens de sequência e transições de estado correspondem a operações e regras do domínio.
- Multiplicidades, FKs e tabelas associativas correspondem ao domínio temporal.
- O acesso por tipo fixo de conta, contexto e vínculo é visível nos casos críticos, inclusive em fluxo negado.
- RF-001 a RF-015, incluindo painel administrativo, consulta restrita ao histórico e consulta de agendamentos pelo cliente, possuem casos, critérios de aceite e rastreabilidade.
- Cinco ou mais características de qualidade da ISO/IEC 25010:2023 têm critérios/evidências verificáveis; a autoavaliação de processo indica situação e melhoria, sem fingir certificação.
- Diagramas são legíveis, possuem arquivo-fonte editável e explicação no respectivo PDF.

## Dificuldade estimada

**Alta como projeto de análise; moderada como volume de código (não há código nesta entrega).** O maior trabalho é manter a mesma regra coerente em requisitos, caso de uso, classes, sequência, estados e banco. Acesso a dados sensíveis e os casos de agenda/lista de espera exigem exceções e revalidação cuidadosas. Para reduzir risco, os PDFs devem ser produzidos a partir desta proposta, com IDs estáveis e uma matriz de rastreabilidade comum.

## Organização dos PDFs

Cada artefato obrigatório ou grupo documental explicitamente ligado no enunciado recebe PDF independente. Cada tipo de diagrama recebe PDF próprio com propósito, leitura, decisões e relação com os demais modelos. Este README continua sendo a fonte externa de referência da solução; `01-proposta-solucao.pdf` é sua versão de apresentação. Fontes editáveis dos diagramas acompanham os PDFs em `fontes/diagramas/`.

### Índice dos PDFs

- `PDFs/00-Elementos-pre-textuais/00-elementos-pre-textuais.pdf` — capa, folha de rosto (contracapa), resumo, sumário e glossário técnico em arquivo independente; o glossário abrange domínio/requisitos, UML/arquitetura, persistência e segurança/qualidade/normas.
- `PDFs/Dossie-AV3-completo.pdf` — versão compilada com os elementos pré-textuais acima no início, seguida dos tópicos na ordem da seção 16 do enunciado e dos anexos de relatório de participação e decisões/dificuldades. O PDF separado do roteiro do pitch não integra o dossiê compilado. Para remontar após atualizar os PDFs individuais, executar `python Dossie-AV3/fontes/montar_dossie.py` a partir da raiz do projeto.

- `01-proposta-solucao.pdf` — solução definida.
- `02-visao-escopo.pdf`, `03-glossario-atores.pdf` — visão, stakeholders e atores. O glossário aparece nos elementos pré-textuais.
- `04-requisitos.pdf`, `05-regras-negocio.pdf`, `06-historias-aceite.pdf`, `07-especificacoes-casos-uso.pdf` — requisitos, regras, histórias e especificações.
- `08-diagrama-contexto.pdf` até `23-der-logico.pdf` — um PDF por diagrama; as sequências 12 a 16 cobrem autenticação, agendamento, lista de espera, cadastro de cliente e gerenciamento de contas, cada uma em documento próprio.
- `24-dicionario-mapeamento.pdf`, `25-matriz-rastreabilidade.pdf`, `26-qualidade-normas.pdf`, `27-processo-ciclo-vida.pdf` — persistência, rastreabilidade, qualidade, normas e processo.
- `28-relatorio-equipe.pdf` — relatório de participação da equipe; incluído como anexo no dossiê compilado.
- `29-dificuldade-e-decisoes.pdf` — discussão crítica, riscos e decisões.
- `30-roteiro-video-pitch.pdf` — divisão sugerida da apresentação e checklist de gravação, em PDF separado e fora do dossiê compilado.
- `ROTEIRO-VIDEO-PITCH.txt` — roteiro falado detalhado de apoio à gravação; preencher nomes e identificação da equipe antes de gravar.

## Padrão gráfico

Todos os PDFs seguem o padrão acadêmico do exemplo de capa fornecido: A4; margens superior/esquerda de 3 cm e inferior/direita de 2 cm; Times New Roman 12 pt no corpo; entrelinha 1,5; parágrafos justificados e com recuo de primeira linha; títulos pretos, em negrito e caixa alta; tabelas e diagramas em preto/cinza. A capa centraliza instituição, curso, autores, título, natureza do trabalho, cidade e ano. As páginas internas trazem numeração no alto à direita. Não usar faixas coloridas ou elementos decorativos. Não diminuir a fonte para forçar conteúdo em uma página.

## Onde editar o conteúdo dos PDFs

O texto de cada PDF está em um arquivo Markdown com o mesmo nome-base dentro de [`conteudo/`](conteudo/). Por exemplo, os textos do dicionário ficam em [`conteudo/24-dicionario-mapeamento.md`](conteudo/24-dicionario-mapeamento.md), enquanto os elementos pré-textuais e a conclusão têm arquivos próprios. Edite esses arquivos para revisar o conteúdo; o gerador lê deles os títulos, subtítulos, parágrafos, listas e tabelas.

As fontes DOT realmente usadas para classes, objetos, comunicação, componentes, implantação e DER ficam em `fontes/diagramas/`. Os demais desenhos são construídos por `fontes/gerar_pdfs.py`. Os scripts temáticos em `fontes/geradores/` chamam esse gerador com escopo limitado à pasta correspondente, e todos os PDFs são gravados diretamente em sua pasta temática.

Para gerar todos os tópicos e recompilar o dossiê, execute `python Dossie-AV3/fontes/gerar_dossie.py`. Para gerar uma pasta específica, execute o respectivo script em `fontes/geradores/`; por exemplo, `python Dossie-AV3/fontes/geradores/gerar_diagramas.py`. Para atualizar apenas um PDF e recompilar depois, use `python Dossie-AV3/fontes/gerar_dossie.py --topic 03-Diagramas --only 09-diagrama-casos-uso.pdf` e então `python Dossie-AV3/fontes/montar_dossie.py`. A opção `--only` pode ser repetida para mais de um PDF no mesmo tópico.
