# Proposta de solução — Plataforma Psicologia Integrada

**Documento de referência para todos os artefatos do dossiê AV3**  
Centro Universitário Jorge Amado · Modelagem Orientada a Objetos · AV3

## Solução em uma frase

A **Plataforma Psicologia Integrada (PPI)** centraliza a administração de contas e permissões, perfis de psicólogos, cadastro administrativo de clientes, vínculos profissionais, disponibilidade, agendamentos e o registro mínimo de realização do atendimento, com acesso limitado por papel e vínculo, trilha de auditoria e proteção das credenciais.

## Problema que resolve

A organização mantém cadastros, permissões, atendimentos e agenda em ferramentas dispersas, sem clareza sobre responsabilidades e acesso. A PPI oferece um modelo único para organizar esses processos e seus dados, deixando explícitos os limites entre administração, atuação profissional e informação restrita.

## Usuários e responsabilidades

- **Administrador:** administra contas, papéis, permissões, profissionais, clientes e auditoria. Acesso administrativo não permite visualizar senhas nem conteúdo clínico que não seja necessário à operação.
- **Psicólogo:** administra seu perfil e disponibilidade, consulta clientes com vínculo ativo e acompanha os próprios agendamentos.
- **Atendente (opcional no enunciado, incluído nesta proposta):** realiza cadastros administrativos autorizados; não acessa conteúdo de atendimento.
- **Cliente/paciente:** não recebe conta nesta primeira versão conceitual; seu cadastro é administrativo. A equipe pode registrar sua preferência de horário. Para responder a uma oferta da lista de espera, recebe um link de uso único, restrito àquela oferta e com validade; esse acesso não permite consultar cadastro, agenda ou histórico.
- **Serviço externo de notificação:** envia aviso de confirmação/cancelamento por uma interface substituível. Falha externa não muda o estado confirmado no sistema.

## Escopo incluído

1. Autenticar conta ativa e aplicar autorização por papel e contexto.
2. Administrar usuários, papéis e permissões.
3. Manter perfil profissional, registro e áreas de atuação.
4. Cadastrar cliente e manter vínculos profissionais com histórico.
5. Registrar disponibilidade e gerenciar agendamentos, sem sobreposição do psicólogo ou cliente.
6. Registrar somente o estado e os horários do atendimento (realizado, não realizado ou cancelado), sem prontuário clínico, diagnóstico, nota de sessão ou documento clínico.
7. Auditar alterações administrativas e operações de acesso sensíveis, minimizando os dados registrados.
8. **Inovação escolhida:** lista de espera para encaixe em horários liberados. Preferências podem ser registradas por atendente autorizado. Quando surgir vaga compatível, o sistema sinaliza a oportunidade por notificação; a pessoa confirma por link de uso único. A confirmação revalida a vaga e exige ação humana; o sistema não confirma automaticamente consulta nem toma decisão clínica.

## Fora de escopo

- Prontuário eletrônico, diagnóstico, evolução clínica e conteúdo de sessão.
- Teleatendimento, cobrança, convênio, prescrição e decisão clínica automatizada.
- Aplicativo/portal de cliente e credencial do cliente nesta versão.
- Sincronização bidirecional com calendários externos.
- Implementação executável, API, banco físico e DDL. Este trabalho é modelagem e documentação.

## Premissas e decisões de modelagem

- Uma conta (`Usuario`) pode receber vários papéis. `Psicologo` é um perfil ligado à conta, não uma identidade de autenticação separada. Administrador e atendente são papéis, não subclasses.
- `Cliente` é um registro administrativo sem conta nesta versão. Atendente autorizado registra preferências em nome do cliente. A confirmação de oferta usa token de escopo único, validade definida e uso único; não equivale a uma conta.
- `VinculoProfissional` é entidade associativa temporal; encerra acesso profissional novo quando inativo, sem apagar histórico.
- `Agendamento` e `Atendimento` são conceitos separados. Um agendamento pode originar no máximo um registro mínimo de atendimento. Atendimento sem agendamento fica fora do escopo inicial.
- O horário é armazenado como instante com fuso/offset explícito e apresentado no fuso configurado da organização. A política de fuso precisa ser confirmada.
- Sobreposição é proibida para o psicólogo e para o cliente. Regras de tolerância, duração, antecedência, remarcação e cancelamento são configuráveis após validação da organização.
- A entrada da lista de espera registra preferência e situação. Cada oportunidade enviada é uma `OfertaHorario` separada, com profissional, intervalo, estado, validade e hash do token; a confirmação aceita ou encerra aquela oferta, não a conta do cliente.
- Senhas nunca são armazenadas ou exibidas em texto puro; o modelo registra apenas um verificador seguro. Detalhes criptográficos pertencem ao projeto técnico futuro.
- Auditoria registra ator, instante, ação, alvo e resultado, sem segredo ou narrativa clínica.

## Regras centrais propostas

- **RN-001:** apenas contas ativas com credenciais válidas iniciam sessão.
- **RN-002:** toda operação requer permissão; dados de cliente também requerem vínculo profissional ativo, salvo operação administrativa explicitamente autorizada.
- **RN-003:** senha em texto puro nunca é persistida, consultada ou auditada.
- **RN-004:** não pode haver sobreposição de agendamentos ativos para o mesmo psicólogo ou cliente.
- **RN-005:** confirmar vaga da lista de espera revalida disponibilidade e conflitos antes de criar o agendamento.
- **RN-006:** cancelamento, encerramento de vínculo e bloqueio preservam histórico e autoria; não apagam evidências.
- **RN-007:** o atendente não acessa o registro de atendimento.
- **RN-008:** toda demonstração usa dados inteiramente fictícios.
- **RN-009:** token de confirmação de oferta é imprevisível, armazenado somente como hash, restrito à oferta, expirável e de uso único; não autoriza consulta a cadastro, agenda ou histórico.

Estas são decisões de modelagem propostas pelo grupo, pois o enunciado não detalha todos esses comportamentos. Validar com a equipe/docente e identificar no dossiê o que mudar.

## Visão de domínio resumida

`Usuario` recebe `Papel`; `Papel` concede `Permissao`. Uma conta pode estar associada a um `PerfilPsicologo`; o perfil tem áreas de atuação, disponibilidades e vínculos com clientes. `VinculoProfissional` liga psicólogo e cliente por período e situação. `Agendamento` associa psicólogo e cliente a um intervalo; pode gerar um `Atendimento` mínimo. `RegistroAuditoria` referencia o ator e a operação. `EntradaListaEspera` pertence a um cliente e define disponibilidade/preferências. Cada `OfertaHorario` pertence a uma entrada e referencia um intervalo de um psicólogo; tem estado, validade e hash do token de confirmação. Uma oferta aceita só vira agendamento após revalidar a vaga. O token não concede acesso à conta ou ao histórico do cliente.

## Critérios de sucesso do modelo

- Uma equipe externa consegue entender atores, regras, fluxos, estados, dados e fronteiras sem decisões implícitas.
- Cada caso de uso tem requisito e critério de aceite; cada operação modelada tem responsável conhecido.
- Mensagens de sequência e transições de estado correspondem a operações e regras do domínio.
- Multiplicidades, FKs e tabelas associativas correspondem ao domínio temporal.
- O acesso por papel e vínculo é visível nos casos críticos, inclusive em fluxo negado.
- Cinco ou mais características de qualidade da ISO/IEC 25010:2023 têm critérios/evidências verificáveis; a autoavaliação de processo indica situação e melhoria, sem fingir certificação.
- Diagramas são legíveis, possuem arquivo-fonte editável e explicação no respectivo PDF.

## Dificuldade estimada

**Alta como projeto de análise; moderada como volume de código (não há código nesta entrega).** O maior trabalho é manter a mesma regra coerente em requisitos, caso de uso, classes, sequência, estados e banco. Acesso a dados sensíveis e os casos de agenda/lista de espera exigem exceções e revalidação cuidadosas. Para reduzir risco, os PDFs devem ser produzidos a partir desta proposta, com IDs estáveis e uma matriz de rastreabilidade comum.

## Organização dos PDFs

Cada artefato obrigatório ou grupo documental explicitamente ligado no enunciado recebe PDF independente. Cada tipo de diagrama recebe PDF próprio com propósito, leitura, decisões e relação com os demais modelos. Este README continua sendo a fonte externa de referência da solução; `00-proposta-solucao.pdf` é sua versão de apresentação. Fontes editáveis dos diagramas acompanham os PDFs em `fontes/diagramas/`.

### Índice dos PDFs

- `PDFs/00-Elementos-pre-textuais/00-elementos-pre-textuais.pdf` — capa, folha de rosto (contracapa), resumo, sumário e glossário técnico em arquivo independente; o glossário abrange domínio/requisitos, UML/arquitetura, persistência e segurança/qualidade/normas.
- `PDFs/Dossie-AV3-completo.pdf` — versão compilada com os elementos pré-textuais acima no início, seguida dos tópicos na ordem da seção 16 do enunciado. Para remontar após atualizar os PDFs individuais, executar `python Dossie-AV3/fontes/montar_dossie.py` a partir da raiz do projeto.

- `00-proposta-solucao.pdf` — solução definida.
- `01-visao-escopo.pdf`, `02-glossario-atores.pdf` — visão, stakeholders e atores. O glossário aparece nos elementos pré-textuais.
- `03-requisitos.pdf`, `04-regras-negocio.pdf`, `05-historias-aceite.pdf`, `06-especificacoes-casos-uso.pdf` — requisitos, regras, histórias e especificações.
- `08-diagrama-contexto.pdf` até `21-der-logico.pdf` — um PDF por diagrama; sequências de autenticação, agendamento e lista de espera estão separadas.
- `22-dicionario-mapeamento.pdf`, `23-matriz-rastreabilidade.pdf`, `24-qualidade-normas.pdf`, `25-processo-ciclo-vida.pdf` — persistência, rastreabilidade, qualidade, normas e processo.
- `26-relatorio-equipe-pitch.pdf`, `27-dificuldade-e-decisoes.pdf` — campos do relatório da equipe, roteiro de pitch e discussão crítica.
- `ROTEIRO-VIDEO-PITCH.txt` — roteiro falado para duas pessoas, com indicações de tela e checklist de gravação; preencher nomes e identificação da equipe antes de gravar.

## Padrão gráfico

Todos os PDFs seguem o padrão acadêmico do exemplo de capa fornecido: A4; margens superior/esquerda de 3 cm e inferior/direita de 2 cm; Times New Roman 12 pt no corpo; entrelinha 1,5; parágrafos justificados e com recuo de primeira linha; títulos pretos, em negrito e caixa alta; tabelas e diagramas em preto/cinza. A capa centraliza instituição, curso, autores, título, natureza do trabalho, cidade e ano. As páginas internas trazem numeração no alto à direita. Não usar faixas coloridas ou elementos decorativos. Não diminuir a fonte para forçar conteúdo em uma página.

## Onde editar o conteúdo dos PDFs

O texto de cada PDF está em um arquivo Markdown com o mesmo nome-base dentro de [`conteudo/`](conteudo/). Por exemplo, os textos do dicionário ficam em [`conteudo/22-dicionario-mapeamento.md`](conteudo/22-dicionario-mapeamento.md), enquanto os elementos pré-textuais e a conclusão têm arquivos próprios. Edite esses arquivos para revisar o conteúdo; o gerador lê deles os títulos, subtítulos, parágrafos, listas e tabelas.

As fontes DOT realmente usadas para classes, objetos, comunicação, componentes, implantação e DER ficam em `fontes/diagramas/`. Os demais desenhos são construídos pela função `diagram()` em `fontes/gerar_pdfs.py`. Mantemos somente a fonte ativa de cada figura para evitar versões paralelas que possam divergir. Para gerar os PDFs temáticos, execute `python Dossie-AV3/fontes/gerar_pdfs.py`; depois compile o dossiê com `python Dossie-AV3/fontes/montar_dossie.py`.
