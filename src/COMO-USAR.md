# Como atualizar o site da A12

O site é gerado a partir desta pasta `src/`. Depois de qualquer mudança, rode na raiz do repositório:

    pip install jinja2 markdown
    python3 src/build.py

e envie os arquivos gerados para o GitHub (a Vercel publica sozinha).

## Publicar um artigo novo
1. Crie um arquivo em `src/artigos/` com o nome `AAAA-MM-DD-titulo-do-artigo.md`.
2. Copie o cabeçalho de um artigo existente (titulo, resumo, data, autor, categoria).
3. Escreva o texto em Markdown (## para subtítulos, - para listas, **negrito**).
4. Rode o `build.py`. Artigos com data futura ficam guardados e só aparecem na data.

## Outras edições
- Textos gerais, FAQ, depoimentos, números, logos e modelos 3D: `src/conteudo.py`
- Projetos do portfólio: `src/projetos_origem.json`
- Serviços: `src/servicos_origem.json`
- Visual (cores, fontes): `assets/site.css`
