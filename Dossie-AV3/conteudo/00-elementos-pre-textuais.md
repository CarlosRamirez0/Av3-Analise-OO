# Elementos pré-textuais

> Capa, folha de rosto, sumário, glossário e resumo

## Capa

| Campo | Texto |
| --- | --- |
| Instituição | Centro Universitário Jorge Amado |
| Curso | Modelagem Orientada a Objetos |
| Integrantes | Carlos Ramirez Copque da Silva<br/>Kauan Mendonça Cunha<br/>Leonardo Severo Ramos de Almeida |
| Título | Dossiê de Modelagem de Software |
| Solução | Plataforma Psicologia Integrada (PPI) |
| Natureza | Projeto Acadêmico — AV3 |
| Cidade | Salvador |
| Ano | 2026 |

## Folha de rosto

| Campo | Texto |
| --- | --- |
| Instituição | CENTRO UNIVERSITÁRIO JORGE AMADO |
| Curso / unidade curricular | CURSO / UNIDADE CURRICULAR: MODELAGEM ORIENTADA A OBJETOS |
| Integrantes | Carlos Ramirez Copque da Silva<br/>Kauan Mendonça Cunha<br/>Leonardo Severo Ramos de Almeida |
| Título | DOSSIÊ DE MODELAGEM DE SOFTWARE |
| Solução | Plataforma Psicologia Integrada (PPI) |
| Natureza | Dossiê acadêmico de análise e modelagem orientada a objetos, elaborado como atividade avaliativa AV3. |
| Cidade | Salvador |
| Ano | 2026 |

## Resumo

Este dossiê apresenta a análise e a modelagem orientada a objetos da Plataforma Psicologia Integrada (PPI), proposta para organizar contas, cadastros, vínculos profissionais, disponibilidade, agendamentos e registros operacionais em uma organização que reúne psicólogos de diferentes áreas. A modelagem estabelece quatro cargos fixos — administrador, psicólogo, atendente e cliente — e define controles de acesso por cargo, contexto e vínculo ativo. Inclui cadastro administrativo de clientes, gestão do ciclo dos agendamentos, registro mínimo de atendimento e um painel administrativo com totais agregados de agendamentos por período, atendimentos realizados e agendamentos cancelados. Como inovação, propõe uma lista de espera que oferece horários liberados ao cliente por um link individual, temporário e de uso único, com confirmação humana e revalidação da disponibilidade. Requisitos, regras, casos de uso, diagramas UML, modelo de persistência, rastreabilidade e critérios de qualidade compõem a especificação. O trabalho é conceitual, orienta uma implementação futura e não inclui prontuário, diagnóstico ou conteúdo clínico.

## Palavras-chave

análise orientada a objetos; modelagem; agenda; privacidade; lista de espera.

## GLOSSÁRIO — DOMÍNIO E REQUISITOS

| Termo | Definição |
| --- | --- |
| PPI | Plataforma Psicologia Integrada, solução conceitual modelada neste dossiê. |
| Stakeholder | Pessoa ou grupo afetado pelo sistema ou que possui interesse, responsabilidade ou preocupação sobre ele. |
| Ator | Papel externo que interage com o sistema em um caso de uso; pode ser pessoa ou sistema externo. |
| Caso de uso | Descrição de um objetivo que um ator alcança por meio de interações com o sistema. |
| Especificação textual | Descrição estruturada do caso de uso com objetivo, atores, condições e fluxos. |
| Requisito funcional (RF) | Comportamento ou serviço que o sistema deve oferecer. |
| Requisito não funcional (RNF) | Condição ou qualidade que limita ou caracteriza como o sistema deve operar. |
| Regra de negócio (RN) | Política ou restrição do domínio que orienta decisões e operações. |
| UC | Abreviação usada para identificar um caso de uso (Use Case). |
| Critério de aceite | Condição observável que permite verificar se requisito ou história foi atendido. |
| Rastreabilidade | Relação documentada entre necessidades, requisitos, modelos, dados e critérios de verificação. |
| CRUD | Criar, consultar, atualizar e excluir registros; neste modelo, dados históricos são encerrados/inativados em vez de apagados fisicamente. |
| Conta/usuário | Identidade de autenticação, credenciais e estado de acesso. |
| Cargo | Referência fixa associada a cada conta: Administrador, Psicólogo, Atendente ou Cliente. |
| Permissão | Regra interna da aplicação que autoriza ação conforme cargo, contexto e vínculo; não é cadastro delegável no modelo. |
| Psicólogo | Perfil profissional associado a uma conta de usuário. |
| Cliente | Perfil da pessoa atendida associado a uma conta de cargo CLIENTE. |
| Vínculo profissional | Relação temporal entre psicólogo e cliente que delimita o acesso. |
| Disponibilidade | Intervalo em que o psicólogo aceita agendamentos. |
| Agendamento | Reserva de intervalo para psicólogo e cliente. |
| Atendimento | Registro mínimo de realização associado a um agendamento. |
| Histórico mínimo de atendimento | Consulta a datas, situação e resultado operacional mínimo, protegida por vínculo profissional ou regra administrativa explícita. |
| Painel geral | Visão administrativa com totais agregados de agendamentos no período selecionado, atendimentos realizados e agendamentos cancelados; não identifica clientes nem exibe conteúdo clínico. |
| Remarcação | Encerramento do agendamento anterior e criação de outro registro ligado a ele. |
| Estado do agendamento | Situação do registro: AGENDADO, CONFIRMADO, CANCELADO ou REMARCADO. |
| Lista de espera | Preferência por horário futuro liberado, sujeita à confirmação humana. |
| Oferta de horário | Convite individual, temporário e de uso único para ocupar um horário liberado. |
| Auditoria | Registro mínimo de ator, ação, instante, alvo e resultado. |

## GLOSSÁRIO — UML E ARQUITETURA

| Termo | Definição |
| --- | --- |
| UML | Unified Modeling Language (Linguagem de Modelagem Unificada), linguagem visual padronizada para especificar, visualizar e documentar sistemas. |
| Diagrama de classes | Modelo estrutural de classes, atributos, operações e relacionamentos. |
| Classe | Descrição de um tipo de objeto, incluindo dados e responsabilidades comuns. |
| Diagrama de objetos | Representação de instâncias concretas e seus vínculos em um cenário. |
| Associação | Relacionamento estrutural entre classificadores, como classes. |
| Classe associativa | Classe que representa um relacionamento e guarda dados próprios dele, como o vínculo profissional. |
| Multiplicidade | Limites mínimo e máximo de instâncias relacionadas, como 0..1 ou 1..*. |
| Generalização | Relação de herança em que uma classe especializada é um tipo da classe geral. |
| Diagrama de sequência | Mostra participantes e mensagens em ordem temporal para um cenário. |
| Mensagem | Comunicação ou chamada entre participantes de uma interação. |
| Diagrama de comunicação | Mostra participantes, vínculos e mensagens numeradas de uma interação. |
| Diagrama de atividades | Representa fluxo de ações, decisões, caminhos alternativos e encerramentos. |
| Máquina de estados | Modelo dos estados possíveis de um objeto e das transições que os alteram. |
| Estado e transição | Estado é uma condição que limita o comportamento de um objeto; transição é a mudança entre estados disparada por evento, condição ou operação. |
| Pacote | Agrupamento lógico de elementos do modelo e mecanismo para organizar dependências. |
| Componente | Parte modular do sistema com responsabilidades e interfaces definidas. |
| Interface | Contrato de operações ou serviços oferecidos ou exigidos por um componente. |
| Adaptador e Fachada | Padrões de projeto: o Adaptador traduz uma interface para outra; a Fachada oferece um ponto de acesso simplificado a um conjunto de serviços. |
| Diagrama de implantação | Representa nós de execução, ambientes e distribuição dos componentes. |
| Arquitetura de software | Organização dos elementos, responsabilidades, interfaces e relações do sistema. |

## GLOSSÁRIO — DADOS E PERSISTÊNCIA

| Termo | Definição |
| --- | --- |
| DER | Diagrama Entidade-Relacionamento: representação de entidades, atributos e relacionamentos persistidos. |
| Entidade | Tipo de objeto ou conceito do domínio sobre o qual se guardam dados. |
| Atributo | Propriedade que descreve uma classe, entidade ou registro. |
| Modelo relacional | Organização de dados em tabelas relacionadas por chaves e restrições. |
| Tabela associativa | Tabela que representa uma relação muitos-para-muitos e pode guardar atributos da relação. |
| PK (chave primária) | Coluna ou conjunto de colunas que identifica cada registro de forma única. |
| FK (chave estrangeira) | Coluna ou conjunto de colunas que referencia uma chave de outra tabela. |
| UQ (restrição de unicidade) | Regra que impede valores duplicados em uma coluna ou combinação de colunas. |
| N:M | Cardinalidade muitos-para-muitos: várias instâncias de cada lado podem se relacionar. |
| Cardinalidade | Quantidade mínima e máxima de ocorrências permitidas em um relacionamento de dados. |
| UUID | Universally Unique Identifier (Identificador Universalmente Único), valor usado para identificar registros. |
| Timestamp com fuso | Data e hora associadas a uma referência de fuso/offset para representar instantes sem ambiguidade. |
| ENUM | Tipo de dado cujo valor deve pertencer a um conjunto fechado de opções nomeadas. |
| Dicionário de dados | Catálogo de campos com tipo, obrigatoriedade, domínio, regra e significado. |
| Mapeamento objeto-relacional (ORM) | Correspondência entre classes/objetos do domínio e tabelas/colunas relacionais. |
| Normalização | Organização das relações para reduzir repetição e anomalias de atualização. |
| Integridade referencial | Consistência das referências entre registros relacionados, normalmente garantida por chaves. |
| SQL | Structured Query Language (Linguagem de Consulta Estruturada), usada para definir, consultar e manipular dados relacionais. |

## GLOSSÁRIO — SEGURANÇA, QUALIDADE E NORMAS

| Termo | Definição |
| --- | --- |
| Autenticação | Verificação da identidade apresentada por uma conta ou mecanismo de acesso. |
| Autorização | Decisão sobre quais ações uma identidade pode executar em determinado contexto. |
| Controle por tipo de conta e contexto | Autorização que considera o tipo fixo da conta e condições da operação, como vínculo profissional ativo. |
| Negação por padrão | Princípio de recusar uma operação quando as regras internas de autorização não permitem a ação. |
| Privilégio mínimo | Conceder somente o acesso necessário para a responsabilidade atribuída. |
| Trilha de auditoria | Registro de eventos com ator, instante, ação, alvo e resultado para revisão posterior. |
| Hash | Resumo criptográfico unidirecional usado para verificar um segredo sem armazená-lo em forma recuperável. |
| Token, hash e uso único | Token é um valor de posse que autoriza uma ação delimitada; seu hash permite validá-lo sem guardar o valor original; no uso único, perde validade após a primeira confirmação. |
| Minimização de dados | Limitar coleta, acesso e retenção ao necessário para a finalidade declarada. |
| API | Application Programming Interface (Interface de Programação de Aplicações): contrato programático pelo qual sistemas ou componentes solicitam serviços. |
| HTTP / HTTPS / TLS | HTTP é o protocolo de transferência de hipertexto; HTTPS protege essa comunicação usando TLS (segurança da camada de transporte). |
| Ciclo de vida de software | Conjunto de processos e etapas que acompanham o sistema desde concepção até operação, manutenção e retirada. |
| ISO/IEC 25010:2023 | Referência de modelo de qualidade de produto para sistemas e software, aplicada no plano de qualidade. |
| ISO/IEC 25019:2023 | Referência de qualidade em uso, relacionada à eficácia, eficiência, satisfação e mitigação de risco. |
| ISO/IEC/IEEE 29148:2018 | Referência para engenharia de requisitos e sua especificação/rastreabilidade. |
| ISO/IEC/IEEE 42010:2022 | Referência para descrição de arquitetura, stakeholders, preocupações e pontos de vista. |
| ISO/IEC 19505-2:2012 | Especificação da superestrutura da UML citada como referência de notação. |
| ISO/IEC/IEEE 12207:2026 | Referência para processos do ciclo de vida de sistemas e software. |
| Família ISO/IEC 330xx | Referências para avaliação de processos; aqui apoiam uma autoavaliação acadêmica simplificada. |
| Referências históricas ISO/IEC 9126-1 e 15504 | Normas citadas no dossiê como referências retiradas/históricas, não como base vigente do plano de qualidade. |
