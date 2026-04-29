# Resumo de documentos DOCX

Projeto simples para gerar um resumo de arquivos `.docx` usando um modelo seq2seq da biblioteca Transformers.

## Funcionalidades
- Lê um arquivo `.docx`
- Divide o texto em blocos para lidar com documentos longos
- Gera um resumo e salva em arquivo `.txt`

## Requisitos
- Python 3.9+ (recomendado)
- Dependências:
  - `transformers`
  - `torch`
  - `python-docx`

## Instalação
Crie e ative um ambiente virtual (opcional) e instale as dependências:

```bash
pip install transformers torch python-docx
```

## Como usar
1. Coloque o arquivo de entrada na pasta do projeto (ex.: `CbJr.docx`).
2. Execute o script:

```bash
python summarization.py
```

O resumo será salvo em `summaryCbJr.txt`.

## Configurações
Você pode definir o modelo de sumarização via variável de ambiente:

```bash
set SUMMARY_MODEL=facebook/bart-large-cnn
```

Modelos alternativos compatíveis (exemplos):
- `facebook/bart-large-cnn`
- `google/pegasus-xsum`

## Estrutura do projeto
```
summary/
  summarization.py
  CbJr.docx
  summaryCbJr.txt
```

## Observações
- Documentos muito longos são divididos em blocos antes da sumarização.
- A execução pode baixar o modelo na primeira vez (requer internet).
