# Geração dos documentos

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
