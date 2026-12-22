# OL3 Aquecedores

Site da OL3 Aquecedores: venda, instalação e manutenção de aquecedores a gás de passagem em Jandira e região.

Site estático (HTML + CSS), sem etapa de build. Para ver localmente:

```bash
python3 -m http.server 8000
```

e abra http://localhost:8000.

## Estrutura

Todas as páginas são geradas por `scripts/gerar_site.py`. Não edite os `.html` à mão: mude os
textos, cidades ou o endereço do site no topo do script e rode:

```bash
python3 scripts/gerar_site.py
```

- `index.html`, `aquecedor-a-gas-<cidade>/` e `404.html`: páginas geradas
- `sitemap.xml`, `robots.txt` e `llms.txt`: gerados
- `assets/site.css`: visual de todas as páginas
- `assets/medicao.js`: conversão do Google Ads (clique no WhatsApp)

Os ids `#venda`, `#instalacao`, `#manutencao`, `#emergencia`, `#regioes` e `#duvidas` podem estar em
links de anúncios. Não os renomeie.

## Publicação

Hospedado na Vercel (projeto `ol3-aquecedores`) no domínio https://ol3aquecedores.com.br/, com publicação automática a cada push no ramo `main`.
