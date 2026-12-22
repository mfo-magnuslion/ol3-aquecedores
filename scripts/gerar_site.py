#!/usr/bin/env python3
"""Gera todas as páginas do site da OL3 Aquecedores.

Cria index.html, uma página por cidade (ex.: aquecedor-a-gas-barueri/),
404.html, sitemap.xml, robots.txt e llms.txt. Os textos ficam aqui; o visual,
em assets/site.css. Não edite os .html à mão: mude aqui e rode

    python3 scripts/gerar_site.py
"""
import html
import json
from pathlib import Path
from urllib.parse import quote

SITE_URL = "https://ol3aquecedores.com.br/"
ROOT = Path(__file__).resolve().parent.parent

WHATSAPP = "5511972360424"
TELEFONE_VISIVEL = "(11) 97236-0424"
TELEFONE_SCHEMA = "+55-11-97236-0424"
CNPJ = "26.618.197/0001-10"
MARCAS = ["Rinnai", "Bosch", "Komeco", "Lorenzetti", "Rheem", "Heliotek"]
PAGAMENTO = "Crédito, débito, Pix e dinheiro"
HORARIO = "24 horas, inclusive fim de semana"
ANALYTICS = '<script defer src="/_vercel/insights/script.js"></script>'
# Tag do Google Ads + conversão "Clique no WhatsApp" (IDs ficam em assets/medicao.js)
MEDICAO = '<script defer src="/assets/medicao.js"></script>'
GTM_ID = "GTM-TTMPNFGV"
GTM_HEAD = ("<!-- Google Tag Manager -->\n"
            "<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':\n"
            "new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],\n"
            "j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=\n"
            "'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);\n"
            f"}})(window,document,'script','dataLayer','{GTM_ID}');</script>\n"
            "<!-- End Google Tag Manager -->")
GTM_BODY = ("<!-- Google Tag Manager (noscript) -->\n"
            f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}"\n'
            'height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n'
            "<!-- End Google Tag Manager (noscript) -->")
HORARIO_SCHEMA = {"@type": "OpeningHoursSpecification",
                  "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                  "opens": "00:00", "closes": "23:59"}

# Ordem = da mais próxima para a mais distante de Jandira.
CIDADES = [
    {"nome": "Jandira", "slug": "jandira", "tempo": None,
     "intro": "Jandira é a base da OL3. É onde chegamos mais rápido, inclusive nas emergências.",
     "detalhe": "Atendemos todos os bairros de Jandira."},
    {"nome": "Barueri", "slug": "barueri", "tempo": "10 minutos",
     "intro": "Barueri faz divisa com Jandira, então o deslocamento é curto.",
     "detalhe": "Atendemos todo o município, incluindo Alphaville e Tamboré, em casas e apartamentos."},
    {"nome": "Itapevi", "slug": "itapevi", "tempo": "10 minutos",
     "intro": "Itapevi faz divisa com Jandira, então o deslocamento é curto.",
     "detalhe": "Atendemos todos os bairros de Itapevi."},
    {"nome": "Carapicuíba", "slug": "carapicuiba", "tempo": "15 minutos",
     "intro": "Carapicuíba fica a poucos minutos de Jandira.",
     "detalhe": "Atendemos todos os bairros de Carapicuíba, em casas e apartamentos."},
    {"nome": "Santana de Parnaíba", "slug": "santana-de-parnaiba", "tempo": "20 minutos",
     "intro": "Chegamos a Santana de Parnaíba pela Castello Branco.",
     "detalhe": "Atendemos o município, incluindo os residenciais de Alphaville."},
    {"nome": "Osasco", "slug": "osasco", "tempo": "20 minutos",
     "intro": "Chegamos a Osasco pela Castello Branco.",
     "detalhe": "Atendemos todos os bairros de Osasco, em casas e apartamentos."},
    {"nome": "Cotia", "slug": "cotia", "tempo": "20 minutos",
     "intro": "Cotia fica a cerca de 20 minutos de Jandira.",
     "detalhe": "Atendemos o município, incluindo a Granja Viana."},
    {"nome": "Vargem Grande Paulista", "slug": "vargem-grande-paulista", "tempo": "25 minutos",
     "intro": "Chegamos a Vargem Grande Paulista pela Raposo Tavares.",
     "detalhe": "Atendemos todo o município, em casas, chácaras e condomínios."},
    {"nome": "São Paulo", "slug": "sao-paulo", "tempo": "25 a 30 minutos",
     "intro": "Atendemos a capital. A zona oeste (Butantã, Jaguaré, Rio Pequeno e Lapa) fica a cerca de 25 a 30 minutos de Jandira.",
     "detalhe": "Para outras regiões da cidade, consulte a disponibilidade pelo WhatsApp."},
    {"nome": "Embu das Artes", "slug": "embu-das-artes", "tempo": "25 a 30 minutos",
     "intro": "Chegamos a Embu das Artes pelo Rodoanel.",
     "detalhe": "Atendemos todos os bairros de Embu das Artes, em casas e apartamentos."},
    {"nome": "Taboão da Serra", "slug": "taboao-da-serra", "tempo": "25 a 30 minutos",
     "intro": "Chegamos a Taboão da Serra pelo Rodoanel e pela Régis Bittencourt.",
     "detalhe": "Atendemos todos os bairros de Taboão da Serra, em casas e apartamentos."},
    {"nome": "Cajamar", "slug": "cajamar", "tempo": "30 minutos",
     "intro": "Chegamos a Cajamar pelo Rodoanel e pela Anhanguera.",
     "detalhe": "Atendemos o município, incluindo Jordanésia e Polvilho."},
    {"nome": "São Roque", "slug": "sao-roque", "tempo": "30 a 35 minutos",
     "intro": "Chegamos a São Roque pela Castello Branco.",
     "detalhe": "Atendemos o município, em casas, chácaras e condomínios."},
    {"nome": "Itapecerica da Serra", "slug": "itapecerica-da-serra", "tempo": "35 minutos",
     "intro": "Chegamos a Itapecerica da Serra pelo Rodoanel e pela Régis Bittencourt.",
     "detalhe": "Atendemos todos os bairros de Itapecerica da Serra, em casas e condomínios."},
]


def pasta(c):
    return f"aquecedor-a-gas-{c['slug']}"


def wa(texto):
    return f"https://wa.me/{WHATSAPP}?text={quote(texto)}"


def esc(t):
    return html.escape(t, quote=True)


def lista(itens):
    return ", ".join(itens[:-1]) + " e " + itens[-1]


# ---------------------------------------------------------------- textos

SERVICOS = [
    {"id": "venda", "nome": "Venda",
     "texto": "Indicamos o modelo certo para os seus chuveiros e o seu tipo de gás. Aparelho, kit e instalação num orçamento só.",
     "itens": ["Modelo na medida da sua casa", "Gás de botijão ou encanado", "Garantia do fabricante"],
     "botao": "Quero comprar", "wa": "Quero comprar um aquecedor a gás com instalação"},
    {"id": "instalacao", "nome": "Instalação",
     "texto": "Aparelho novo, troca do antigo ou do chuveiro elétrico. Já comprou o seu? A gente instala.",
     "itens": ["Água, gás e chaminé ligados", "Teste de vazamento no final", "Dentro da norma NBR 13103"],
     "botao": "Quero instalar", "wa": "Quero um orçamento de instalação de aquecedor a gás"},
    {"id": "manutencao", "nome": "Manutenção",
     "texto": "Conserto do aquecedor que não acende, apaga sozinho ou não esquenta. E revisão para ele não chegar a isso.",
     "itens": ["Limpeza e regulagem da chama", "Verificação de vazamento e exaustão", "Revisão uma vez por ano"],
     "botao": "Quero consertar", "wa": "Preciso de manutenção no meu aquecedor a gás"},
]

TAMANHOS = [
    (1, "1 chuveiro", "15 L/min", "para 1 chuveiro"),
    (2, "2 chuveiros", "20 a 27 L/min", "para 2 chuveiros ao mesmo tempo"),
    (3, "3 ou mais", "27 L/min ou mais", "para 3 ou mais chuveiros ao mesmo tempo"),
]

PASSOS = [
    ("Mande uma foto", "Do aparelho ou do local, pelo WhatsApp."),
    ("Receba o orçamento", "Com tudo o que está incluso. Você decide sem compromisso."),
    ("Fazemos e testamos", "O serviço só termina depois do teste de vazamento."),
]

FAQ = {
    "vendem": ("Vocês vendem o aparelho ou só instalam?",
               "Os dois. Vendemos o aquecedor já com kit e instalação, ou instalamos o que você comprou."),
    "incluso": ("O que está incluso na instalação?",
                "Avaliação da ventilação, fixação do aparelho, ligação de água e gás, chaminé, teste de vazamento e orientação de uso. "
                "Novo ponto de gás ou de água, furo em concreto e adequação da ventilação são à parte, e só entram se você aprovar no orçamento."),
    "banheiro": ("Posso instalar no banheiro?",
                 "Os modelos comuns, não: há risco de intoxicação por monóxido de carbono. "
                 "O lugar certo é a área de serviço ou outro ambiente ventilado, como pede a NBR 13103."),
    "gas": ("Funciona com botijão e com gás encanado?",
            "Sim, mas o aparelho precisa ser do mesmo tipo de gás do imóvel: GLP (botijão) ou GN (encanado). Na dúvida, mande uma foto que a gente confere."),
    "acende": ("Meu aquecedor não acende. O que faço?",
               "Veja se o registro de gás está aberto e, se o modelo usa pilhas, troque-as. Não resolveu? "
               "Mande uma foto do aparelho e do código de erro, se aparecer."),
    "revisao": ("De quanto em quanto tempo devo revisar?",
                "Uma vez por ano. A revisão mantém o aquecedor seguro, econômico e ajuda a preservar a garantia do fabricante."),
    "pagamento": ("Como posso pagar?", "Cartão de crédito, cartão de débito, Pix ou dinheiro."),
}

NAV = [("venda", "Venda"), ("instalacao", "Instalação"), ("manutencao", "Manutenção"),
       ("regioes", "Onde atendemos"), ("duvidas", "Dúvidas")]


# ---------------------------------------------------------------- dados para o Google

EMPRESA_ID = SITE_URL + "#empresa"


def jsonld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + "\n</script>"


def empresa_schema():
    return {
        "@context": "https://schema.org",
        "@type": "HVACBusiness",
        "@id": EMPRESA_ID,
        "name": "OL3 Aquecedores",
        "description": "Venda, instalação e manutenção de aquecedores a gás de passagem (GLP e gás natural) conforme a ABNT NBR 13103. Técnico formado pelo SENAI.",
        "url": SITE_URL,
        "logo": SITE_URL + "assets/logo-fundo-claro.svg",
        "image": SITE_URL + "assets/og-image.jpg",
        "telephone": TELEFONE_SCHEMA,
        "taxID": CNPJ,
        "address": {"@type": "PostalAddress", "addressLocality": "Jandira", "addressRegion": "SP", "addressCountry": "BR"},
        "areaServed": [{"@type": "City", "name": c["nome"]} for c in CIDADES],
        "paymentAccepted": "Cartão de crédito, cartão de débito, Pix, dinheiro",
        "openingHoursSpecification": HORARIO_SCHEMA,
        "knowsAbout": ["Aquecedor a gás de passagem", "ABNT NBR 13103", "GLP", "Gás natural"] + MARCAS,
        "contactPoint": {"@type": "ContactPoint", "telephone": TELEFONE_SCHEMA, "contactType": "customer service",
                         "availableLanguage": "Portuguese", "contactOption": "WhatsApp"},
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": f"{s['nome']} de aquecedor a gás"}} for s in SERVICOS],
    }


def faq_schema(perguntas):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in perguntas],
    }


# ---------------------------------------------------------------- partes da página

FLAME = "M32 4c4 9 15 15.5 15 29a15 15 0 0 1-30 0c0-7.5 3.8-12.3 7.5-15.5 0 6.4 2.7 9.6 6.4 10.7C29.8 19.6 29.8 12 32 4z"
FLAME_IN = "M32 32c2.6 4.2 6.4 6.8 6.4 11.6a6.4 6.4 0 0 1-12.8 0c0-3.2 1.6-5.3 3.2-6.9 0 2.7 1.1 4.3 3.2 4.8 0-3.2-.3-6.4 0-9.5z"

ICONES = f"""<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <symbol id="i-wa" viewBox="0 0 24 24"><path d="M21 12a9 9 0 0 1-13.5 7.8L3 21l1.3-4.4A9 9 0 1 1 21 12z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
    <symbol id="i-check" viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
    <symbol id="i-ducha" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 2v4M4 12a8 6 0 0 1 16 0z" stroke-linejoin="round"/><path d="M7 16v1M12 16v1M17 16v1M7 21v.5M12 21v.5M17 21v.5"/></g></symbol>
    <symbol id="i-flame" viewBox="0 0 64 64"><path d="{FLAME}" fill="#FACC15"/><path d="{FLAME_IN}" fill="#12263A"/></symbol>
  </defs>
</svg>"""

# Desenho do aquecedor: chaminé, visor e as três ligações (água fria, gás, água quente).
AQUECEDOR = f"""<svg class="heater" viewBox="0 0 360 500" role="img" aria-label="Desenho de um aquecedor a gás com o visor marcando 40 graus">
      <path d="M150 -300h60v392h-60z" fill="#C9D3DA"/><path d="M150 -286h60M150 -264h60M150 -242h60M150 -220h60M150 -198h60M150 -176h60M150 -154h60M150 -132h60M150 -110h60M150 -88h60M150 -66h60M150 -44h60M150 -22h60M150 0h60M150 22h60M150 44h60M150 66h60" stroke="#A9B7C1" stroke-width="4"/>
      <path d="M102 408v500" stroke="#60A5FA" stroke-width="12"/><path d="M180 408v500" stroke="#FACC15" stroke-width="12"/><path d="M258 408v500" stroke="#F97316" stroke-width="12"/>
      <rect x="40" y="84" width="280" height="330" rx="22" fill="#F4F7F9"/><path d="M40 372h280v20a22 22 0 0 1-22 22H62a22 22 0 0 1-22-22z" fill="#DCE4EA"/>
      <rect x="135" y="128" width="90" height="108" rx="45" fill="#0B1B2B"/>
      <g class="heater-flame" transform="translate(140 138) scale(1.25)"><path d="{FLAME}" fill="#FACC15"/><path d="{FLAME_IN}" fill="#F97316"/></g>
      <rect x="110" y="268" width="140" height="72" rx="12" fill="#0B1B2B"/><text class="heater-temp" x="180" y="321" text-anchor="middle">40°</text>
      <g class="heater-tag"><text x="102" y="399" text-anchor="middle">fria</text><text x="180" y="399" text-anchor="middle">gás</text><text x="258" y="399" text-anchor="middle">quente</text></g>
    </svg>"""

# O visor sobe de 22° a 40° uma vez, ao abrir. Sem JavaScript ou com movimento reduzido, fica em 40°.
AQUECER = """<script>
(function(){var t=document.querySelector(".heater-temp");
if(!t||matchMedia("(prefers-reduced-motion: reduce)").matches)return;
var g=22,i=setInterval(function(){g++;t.textContent=g+"°";if(g>=40)clearInterval(i)},70);t.textContent=g+"°"})();
</script>"""


def ico(nome, tam=20):
    return f'<svg width="{tam}" height="{tam}" aria-hidden="true"><use href="#i-{nome}"/></svg>'


def botao(texto, mensagem, classe):
    return f'<a class="btn {classe}" href="{esc(wa(mensagem))}">{ico("wa")}{esc(texto)}</a>'


def tags_compartilhar():
    """Imagem e dados da prévia quando o link é compartilhado (WhatsApp, Facebook...)."""
    return (f'<meta property="og:image" content="{SITE_URL}assets/og-image.jpg">\n'
            '<meta property="og:image:width" content="1200">\n'
            '<meta property="og:image:height" content="630">\n'
            '<meta property="og:image:alt" content="OL3 Aquecedores: venda, instalação e manutenção de aquecedor a gás">\n'
            '<meta property="og:locale" content="pt_BR">\n'
            '<meta property="og:site_name" content="OL3 Aquecedores">\n'
            '<meta name="twitter:card" content="summary_large_image">')


def cabeca(titulo, descricao, url, raiz, schemas, indexar=True):
    seo = (f'<meta name="description" content="{esc(descricao)}">\n<link rel="canonical" href="{url}">\n'
           f'<meta property="og:title" content="{esc(titulo)}">\n<meta property="og:description" content="{esc(descricao)}">\n'
           f'<meta property="og:type" content="website">\n<meta property="og:url" content="{url}">\n{tags_compartilhar()}'
           if indexar else '<meta name="robots" content="noindex">')
    dados = "\n".join(jsonld(s) for s in schemas)
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
{GTM_HEAD}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(titulo)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
{seo}
<meta name="theme-color" content="#12263A">
<link rel="icon" href="{raiz}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100,700;100,800;112,800;112,900&amp;family=Source+Sans+3:wght@400;600;700&amp;display=swap">
<link rel="stylesheet" href="{raiz}assets/site.css">
{dados}
</head>
<body>
{GTM_BODY}

{ICONES}
"""


def marca(href):
    return (f'<a class="brand" href="{href}" aria-label="OL3 Aquecedores, início">'
            f'<span class="brand-mark">{ico("flame", 26)}</span><span class="brand-name"><b>OL3</b><small>AQUECEDORES</small></span></a>')


def topo(home, mensagem):
    links = "".join(f'<a href="{home}#{a}">{t}</a>' for a, t in NAV)
    return f"""<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="top">
  <div class="wrap top-bar">
    {marca(home or '#conteudo')}
    <nav class="nav" aria-label="Principal">{links}</nav>
    <a class="btn btn--whats" href="{esc(wa(mensagem))}" aria-label="WhatsApp {TELEFONE_VISIVEL}">{ico("wa")}<span>{TELEFONE_VISIVEL}</span></a>
  </div>
</header>
"""


def hero(antes, h1, lead, provas, onde=""):
    provas_html = "".join(f"<li>{ico('check', 18)}{esc(p)}</li>" for p in provas)
    return f"""<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      {antes}
      <h1>{h1}</h1>
      <p class="lead">{esc(lead)}</p>
      <div class="actions">
        {botao("Pedir orçamento", f"Olá! Gostaria de um orçamento para aquecedor a gás{onde}.", "btn--flame")}
        <a class="btn btn--ghost" href="{esc(wa(f'Olá! Meu aquecedor parou e preciso de atendimento{onde}.'))}">Meu aquecedor parou</a>
      </div>
      <ul class="proof">{provas_html}</ul>
    </div>
    {AQUECEDOR}
  </div>
</section>
"""


def servicos(titulo, onde=""):
    blocos = ""
    for s in SERVICOS:
        itens = "".join(f"<li>{ico('check', 18)}{esc(i)}</li>" for i in s["itens"])
        blocos += f"""
      <article class="service" id="{s['id']}">
        <h3>{s['nome']}</h3>
        <p>{esc(s['texto'])}</p>
        <ul>{itens}</ul>
        {botao(s['botao'], f"Olá! {s['wa']}{onde}.", "btn--line")}
      </article>"""
    return f"""<section class="band">
  <div class="wrap">
    <h2>{esc(titulo)}</h2>
    <div class="services">{blocos}
    </div>
    <p class="brands">Trabalhamos com {lista(MARCAS)}.</p>
  </div>
</section>
"""


def tamanhos(onde=""):
    linhas = ""
    for n, rotulo, vazao, msg in TAMANHOS:
        linhas += f"""
      <li><a href="{esc(wa(f'Olá! Quero um aquecedor a gás {msg}{onde}.'))}">
        <span class="size-ico">{ico('ducha', 26) * n}</span><span class="size-n">{rotulo}</span><b>{vazao}</b><span class="size-go">Pedir orçamento</span></a></li>"""
    return f"""<section class="band band--mist" id="tamanho">
  <div class="wrap split">
    <div class="split-head">
      <h2>Qual tamanho serve na sua casa?</h2>
      <p class="lead">Conte quantos chuveiros ficam ligados ao mesmo tempo.</p>
      <p class="fine">Valores de referência. Confirmamos o modelo pela vazão das suas duchas.</p>
    </div>
    <ul class="sizes">{linhas}
    </ul>
  </div>
</section>
"""


def emergencia(onde=""):
    return f"""<section class="alert" id="emergencia">
  <div class="wrap alert-in">
    <div>
      <h2>Aquecedor parou? Chame a qualquer hora.</h2>
      <p>Atendemos 24 horas, inclusive no fim de semana. Sentiu cheiro de gás? Feche o registro, abra as janelas e não ligue nada elétrico.</p>
    </div>
    {botao("Chamar agora", f"Olá! Meu aquecedor parou e preciso de atendimento{onde}.", "btn--navy")}
  </div>
</section>
"""


def passos():
    itens = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in PASSOS)
    return f"""<section class="band" id="como-funciona">
  <div class="wrap">
    <h2>Como funciona</h2>
    <ol class="steps">{itens}</ol>
    <div class="who" id="quem-somos">
      <span class="monogram" aria-hidden="true">MF</span>
      <p><strong>Quem vai à sua casa é o Miquéias Ferreira.</strong> Técnico formado pelo SENAI e responsável por cada atendimento da OL3, do orçamento à revisão.</p>
    </div>
  </div>
</section>
"""


def regioes(prefixo, titulo, atual=None):
    itens = "\n".join(f'      <li><a href="{prefixo}{pasta(c)}/">{esc(c["nome"])}</a></li>' for c in CIDADES if c is not atual)
    return f"""<section class="band band--navy" id="regioes">
  <div class="wrap split">
    <div class="split-head">
      <h2>{esc(titulo)}</h2>
      <p class="lead">Não achou a sua? <a href="{esc(wa('Olá! Vocês atendem na minha cidade?'))}">Pergunte no WhatsApp</a>.</p>
    </div>
    <ul class="cities">
{itens}
    </ul>
  </div>
</section>
"""


def duvidas(perguntas):
    itens = "\n".join(f"      <details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in perguntas)
    return f"""<section class="band" id="duvidas">
  <div class="wrap split">
    <div class="split-head"><h2>Dúvidas</h2></div>
    <div class="qa">
{itens}
    </div>
  </div>
</section>
"""


def fim(mensagem):
    return f"""<section class="band band--mist">
  <div class="wrap cta">
    <h2>Mande uma foto. A gente responde com o orçamento.</h2>
    {botao(f"WhatsApp {TELEFONE_VISIVEL}", mensagem, "btn--whats")}
  </div>
</section>

</main>

<footer>
  <div class="wrap foot">
    <span>OL3 Aquecedores · Venda, instalação e manutenção de aquecedor a gás</span>
    <span>CNPJ {CNPJ}</span>
  </div>
</footer>

<div class="mbar">{botao("Chamar no WhatsApp", mensagem, "btn--whats")}</div>
{AQUECER}
{ANALYTICS}
{MEDICAO}
</body>
</html>
"""


# ---------------------------------------------------------------- páginas

def pagina_home():
    perguntas = [FAQ[k] for k in ("vendem", "incluso", "gas", "banheiro", "acende", "revisao", "pagamento")]
    msg = "Olá! Vim pelo site e gostaria de um orçamento."
    return "".join([
        cabeca("Aquecedor a Gás em Jandira e Região | Venda e Instalação",
               "Venda, instalação e manutenção de aquecedor a gás em Jandira, Barueri, Osasco, Cotia e região. Técnico formado pelo SENAI, 24 horas. Orçamento no WhatsApp.",
               SITE_URL, "", [empresa_schema(), faq_schema(perguntas)]),
        topo("", msg), '<main id="conteudo">\n\n',
        hero('<span class="status"><i aria-hidden="true"></i>Atendimento 24 horas</span>',
             "Aquecedor a gás: <em>venda, instalação e manutenção.</em>",
             f"Um técnico só, do começo ao fim: indica o aparelho certo, instala dentro da norma e faz a revisão. Em Jandira e mais {len(CIDADES) - 1} cidades da região.",
             ["Técnico formado pelo SENAI", "Norma NBR 13103", "Serviço com garantia"]), "\n",
        servicos("Do que você precisa?"), "\n", tamanhos(), "\n", emergencia(), "\n", passos(), "\n",
        regioes("", f"Atendemos {len(CIDADES)} cidades"), "\n", duvidas(perguntas), "\n", fim(msg)])


def pagina_cidade(c):
    nome, url, onde = c["nome"], SITE_URL + pasta(c) + "/", f" em {c['nome']}"
    titulo = f"Aquecedor a Gás em {nome} | Venda e Instalação | OL3"
    if len(titulo) > 60:  # o Google corta títulos longos
        titulo = f"Aquecedor a Gás em {nome} | OL3 Aquecedores"
    descricao = (f"Venda, instalação e manutenção de aquecedor a gás em {nome}. "
                 "Atendimento 24h, inclusive fim de semana. Técnico formado pelo SENAI.")
    distancia = f"A cerca de {c['tempo']} de Jandira" if c["tempo"] else "Nossa base é em Jandira"
    perguntas = [(f"Vocês atendem em {nome}?", f"Sim. {c['detalhe']} {distancia}{', sem trânsito' if c['tempo'] else ''}.")]
    perguntas += [FAQ[k] for k in ("vendem", "incluso", "banheiro", "pagamento")]
    servico = {
        "@context": "https://schema.org", "@type": "Service",
        "name": f"Venda, instalação e manutenção de aquecedor a gás em {nome}",
        "serviceType": "Venda, instalação e manutenção de aquecedor a gás",
        "provider": {"@id": EMPRESA_ID, "@type": "HVACBusiness", "name": "OL3 Aquecedores", "telephone": TELEFONE_SCHEMA, "url": SITE_URL},
        "areaServed": {"@type": "City", "name": nome}, "hoursAvailable": HORARIO_SCHEMA, "url": url,
    }
    trilha = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE_URL},
                            {"@type": "ListItem", "position": 2, "name": f"Aquecedor a gás em {nome}", "item": url}],
    }
    msg = f"Olá! Vim pelo site e gostaria de um orçamento para aquecedor a gás em {nome}."
    return "".join([
        cabeca(titulo, descricao, url, "../", [servico, trilha, faq_schema(perguntas)]),
        topo("../", msg), '<main id="conteudo">\n\n',
        hero(f'<nav class="crumbs" aria-label="Você está em"><a href="../">Início</a> <span aria-hidden="true">/</span> {esc(nome)}</nav>',
             f"Aquecedor a gás em {esc(nome)}: <em>venda, instalação e manutenção.</em>",
             f"{c['intro']} {c['detalhe']}",
             [distancia, "Atendimento 24 horas", "Técnico formado pelo SENAI", "Serviço com garantia"], onde), "\n",
        servicos(f"O que fazemos em {nome}", onde), "\n", tamanhos(onde), "\n", emergencia(onde), "\n", passos(), "\n",
        duvidas(perguntas), "\n", regioes("../", "Também atendemos", c), "\n", fim(msg)])


def pagina_404():
    """Página de erro (a Vercel a usa para endereços que não existem). Caminhos absolutos: vale para qualquer URL."""
    return cabeca("Página não encontrada | OL3 Aquecedores", "", "", "/", [], indexar=False) + f"""
<main id="conteudo">
<section class="hero hero--full">
  <div class="wrap hero-copy">
    {marca("/")}
    <h1>Esta página não existe.</h1>
    <p class="lead">O endereço pode ter mudado. Volte ao início ou fale com a gente no WhatsApp, 24 horas.</p>
    <div class="actions">
      {botao("Chamar no WhatsApp", "Olá! Vim pelo site e gostaria de atendimento.", "btn--flame")}
      <a class="btn btn--ghost" href="/">Ir para o início</a>
    </div>
  </div>
</section>
</main>
{ANALYTICS}
{MEDICAO}
</body>
</html>
"""


def llms_txt():
    """Resumo da empresa para assistentes de IA (padrão llms.txt)."""
    linhas = [
        "# OL3 Aquecedores", "",
        "> Venda, instalação e manutenção de aquecedores a gás de passagem (GLP e gás natural) em Jandira e região, "
        "na Grande São Paulo. Atendimento 24 horas, inclusive no fim de semana. "
        "Técnico formado pelo SENAI, serviço conforme a norma ABNT NBR 13103.",
        "", "## Dados da empresa", "",
        "- Nome: OL3 Aquecedores", f"- CNPJ: {CNPJ}",
        "- Responsável técnico: Miquéias Ferreira, técnico formado pelo SENAI",
        "- Base: Jandira, SP (atende na casa do cliente; não há loja para visita)",
        f"- WhatsApp e telefone: {TELEFONE_VISIVEL}", f"- Site: {SITE_URL}", f"- Horário: {HORARIO}",
        f"- Pagamento: {PAGAMENTO}", f"- Marcas: {lista(MARCAS)}",
        "- Tipos de gás: GLP (botijão) e gás natural (encanado)", "- Serviço com garantia",
        "", "## Serviços", "",
    ]
    linhas += [f"- {s['nome']}: {s['texto']}" for s in SERVICOS]
    linhas += ["", "## Tamanho do aquecedor (referência)", ""]
    linhas += [f"- {rotulo}{' ao mesmo tempo' if n > 1 else ''}: {vazao}" for n, rotulo, vazao, _ in TAMANHOS]
    linhas += ["", "## Perguntas frequentes", ""]
    linhas += [f"- {q} {a}" for q, a in FAQ.values()]
    linhas += ["", "## Cidades atendidas", ""]
    linhas += [f"- [{c['nome']}]({SITE_URL}{pasta(c)}/)" + (f": cerca de {c['tempo']} de Jandira" if c["tempo"] else ": base da empresa") for c in CIDADES]
    return "\n".join(linhas) + "\n"


def main():
    (ROOT / "index.html").write_text(pagina_home(), encoding="utf-8")
    urls = [SITE_URL]
    for c in CIDADES:
        destino = ROOT / pasta(c)
        destino.mkdir(exist_ok=True)
        (destino / "index.html").write_text(pagina_cidade(c), encoding="utf-8")
        urls.append(SITE_URL + pasta(c) + "/")
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"  <url><loc>{u}</loc></url>" for u in urls]
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (ROOT / "404.html").write_text(pagina_404(), encoding="utf-8")
    (ROOT / "llms.txt").write_text(llms_txt(), encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")
    print(f"{len(urls)} páginas no sitemap")


if __name__ == "__main__":
    main()
