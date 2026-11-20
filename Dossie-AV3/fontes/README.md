# Geração dos documentos

## Como o Markdown vira PDF

O texto editorial dos documentos fica em `Dossie-AV3/conteudo/`, em arquivos Markdown. Edite esses arquivos como fonte canônica; os PDFs são saídas geradas e não devem ser alterados manualmente. O carregador `content_loader.py` lê títulos (`#` e `##`), parágrafos, listas com `- ` e tabelas Markdown. Nos elementos pré-textuais, `<br/>` dentro de uma célula da tabela cria uma quebra de linha, por exemplo para listar os integrantes um abaixo do outro.

O gerador `gerar_pdfs.py` aplica a formatação acadêmica e compõe os documentos temáticos. O script `elementos_pre_textuais.py` monta capa, folha de rosto, sumário, glossário e resumo, usando os campos em `00-elementos-pre-textuais.md`. Por fim, `montar_dossie.py` reúne os PDFs individuais na ordem definida e atualiza o sumário do documento completo.

Para regenerar somente os elementos pré-textuais e o dossiê completo, execute da raiz do repositório:

```powershell
python Dossie-AV3/fontes/montar_dossie.py
```

Para regenerar um PDF temático, use o comando `gerar_dossie.py --topic ... --only ...` descrito abaixo e, quando a mudança precisar constar no arquivo compilado, execute também `montar_dossie.py`.

Execute os comandos a partir da raiz do projeto (`D:\Arquivos\GitHub\Av3-Analise-OO`) ou informe o caminho completo do script. Os PDFs individuais são gravados diretamente na pasta temática correspondente dentro de `Dossie-AV3/PDFs/`.

## Gerar todos os tópicos e o dossiê completo

```powershell
python Dossie-AV3/fontes/gerar_dossie.py
```

Esse comando executa os geradores temáticos, cria os elementos pré-textuais e monta `Dossie-AV3/PDFs/Dossie-AV3-completo.pdf`.

## Gerar uma pasta temática

Execute o script correspondente:

| Pasta de saída | Comando |
|---|---|
| `01-Proposta` | `python Dossie-AV3/fontes/geradores/gerar_proposta.py` |
| `02-Visao-e-requisitos` | `python Dossie-AV3/fontes/geradores/gerar_visao_requisitos.py` |
| `03-Diagramas` | `python Dossie-AV3/fontes/geradores/gerar_diagramas.py` |
| `04-Persistencia` | `python Dossie-AV3/fontes/geradores/gerar_persistencia.py` |
| `05-Qualidade-e-processo` | `python Dossie-AV3/fontes/geradores/gerar_qualidade.py` |
| `06-Entrega` | `python Dossie-AV3/fontes/geradores/gerar_entrega.py` |

Esses scripts atualizam os PDFs do tópico indicado; eles não recompilam o dossiê completo.

## Gerar somente um PDF

Use o gerador geral com `--topic` e `--only`. O nome deve ser o nome do arquivo PDF:

```powershell
python Dossie-AV3/fontes/gerar_dossie.py --topic 03-Diagramas --only 09-diagrama-casos-uso.pdf
```

Para atualizar mais de um PDF no mesmo tópico, repita `--only`:

```powershell
python Dossie-AV3/fontes/gerar_dossie.py --topic 03-Diagramas --only 09-diagrama-casos-uso.pdf --only 18-maquina-estados.pdf
```

Após uma geração parcial, atualize também o arquivo compilado se quiser que ele inclua as mudanças:

```powershell
python Dossie-AV3/fontes/montar_dossie.py
```

## Arquivos principais

- `gerar_dossie.py`: coordenador geral; sem opções, gera todos os tópicos e recompila o dossiê.
- `geradores/gerar_*.py`: geradores individuais por pasta temática.
- `gerar_pdfs.py`: mecanismo compartilhado usado pelos geradores temáticos.
- `montar_dossie.py`: monta o PDF completo a partir dos PDFs já existentes nas pastas temáticas.
- `elementos_pre_textuais.py`: gera o PDF de elementos pré-textuais durante a montagem do dossiê.
- `conteudo/` (em `Dossie-AV3/`): textos que alimentam os PDFs; `fontes/diagramas/` contém fontes editáveis de diagramas.
