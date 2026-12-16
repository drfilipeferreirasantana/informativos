"""Informativos en español (16/12/2026, pedido do Dr. Filipe).

Seção separada, só para o público que lê espanhol (migrantes que trabalham no Brasil):
  conteudo-es/AAAA-MM-DD-slug.json  ->  es/SLUG.html
  es/index.html                          página da seção, só com os posts em espanhol
  sitemap-es.xml                         mapa próprio (o robots.txt aponta para ele)

Fica de fora da página inicial, da busca, das notícias, das artes e do sitemap.xml em português.
O sistema do escritório só lê o sitemap.xml, então estes posts não geram rascunhos de redes em português.

Selo do Revisor Editorial: igual aos posts em português, guardado em revisao/selos.json com a chave
"es/SLUG". Post sem selo aprovado (ou com texto ou foto mudados depois do selo) não vai ao ar.
  python -X utf8 ferramentas/espanol.py                     gera a seção
  python -X utf8 ferramentas/espanol.py impressao SLUG      mostra a impressão para registrar o selo

Formato do .json: slug, data, titulo, destaque, resumo, pontos (frases), exemplo, corpo (HTML),
faq [[pergunta, resposta]], base, fontes [[nome, url]], video (opcional), foto {fonte, url, licenca}.
Foto em assets/fotos/posts/es-SLUG.jpg (1200x800).
"""
import hashlib
import html
import json
import sys
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
BASE = "https://informativos.escritorioferreiraadv.com.br/"
SELOS = RAIZ / "revisao" / "selos.json"
WHATSAPP = "https://wa.me/5527995187279"
WHATS_GERAL = f'{WHATSAPP}?text={quote("¡Hola! Vengo de los informativos en español y quiero hablar con el despacho.")}'
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
CAMPOS = ("titulo", "destaque", "resumo", "pontos", "exemplo", "corpo", "faq", "base", "fontes", "video", "data")
WHATS_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.6-1.2.1-.2 0-.3 0-.5l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1.1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1 .2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>'
e = html.escape


def data_es(d):
    a, m, dia = d.split("-")
    return f"{int(dia)} de {MESES[int(m) - 1]} de {a}"


def posts():
    lista = [json.loads(a.read_text(encoding="utf-8")) for a in sorted((RAIZ / "conteudo-es").glob("*.json"))]
    for p in lista:
        texto = json.dumps(p, ensure_ascii=False)
        if "—" in texto or "–" in texto:
            sys.exit(f"{p['slug']}: texto com travessão.")
        if not (RAIZ / f"assets/fotos/posts/es-{p['slug']}.jpg").exists():
            sys.exit(f"{p['slug']}: falta a foto assets/fotos/posts/es-{p['slug']}.jpg")
    return sorted(lista, key=lambda p: p["data"], reverse=True)


def impressao(p):
    h = hashlib.sha256(json.dumps([p.get(c) or "" for c in CAMPOS], ensure_ascii=False).encode("utf-8"))
    h.update((RAIZ / f"assets/fotos/posts/es-{p['slug']}.jpg").read_bytes())
    return h.hexdigest()


def aprovado(p):
    selos = json.loads(SELOS.read_text(encoding="utf-8")) if SELOS.exists() else {}
    s = selos.get(f"es/{p['slug']}")
    return bool(s) and s.get("veredito") == "aprovado" and s.get("impressao") == impressao(p)


def cabeca(titulo, descricao, url, imagem=""):
    og = f'<meta property="og:image" content="{imagem}">\n' if imagem else ""
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(descricao)}">
<meta name="theme-color" content="#ece7de">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(descricao)}">
<meta property="og:type" content="article">
<meta property="og:locale" content="es_LA">
<meta property="og:site_name" content="Informativos Ferreira Advogados">
<meta property="og:url" content="{url}">
{og}<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{url}">
<link rel="icon" type="image/png" href="../assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/estilo.css">
"""


def topo():
    return f"""<body>
<a class="pular" href="#conteudo">Ir al contenido</a>
<header class="topo">
<div class="conteudo">
  <a class="marca" href="index.html"><img src="../assets/emblema-escuro.png" width="26" height="26" alt=""><b>Informativos en español</b></a>
  <nav aria-label="Principal">
    <a href="index.html">Informativos en español</a>
    <a class="nav-whats" href="{WHATS_GERAL}" target="_blank" rel="noopener">{WHATS_SVG}<span>WhatsApp</span></a>
  </nav>
</div>
</header>
"""


def rodape():
    return f"""<footer class="rodape">
<div class="conteudo">
  <div class="grade">
    <div class="rodape-logo">
      <img src="../assets/emblema-prata.png" width="96" height="96" alt="Logo de Ferreira Advogados">
      <b>Ferreira Advogados</b><small>Escritório de Advocacia</small>
      <p class="assinatura-marca">Su derecho importa. Nosotros lo defendemos.</p>
    </div>
    <div>
      <h3>Informativos en español</h3>
      <p>Editor responsable: Dr. Filipe Ferreira Santana · OAB/ES 37.159</p>
      <p>Av. Prefeito Samuel Batista Cruz, 2832, Centro, Linhares/ES, Brasil</p>
    </div>
    <div>
      <h3>Contacto</h3>
      <ul class="contatos">
<li><a href="{WHATS_GERAL}" target="_blank" rel="noopener" aria-label="WhatsApp"><span>WhatsApp: +55 27 99518-7279 (puede escribir en español)</span></a></li>
<li><a href="mailto:contato@escritorioferreiraadv.com.br" aria-label="Correo"><span>contato@escritorioferreiraadv.com.br</span></a></li>
</ul>
    </div>
  </div>
  <p class="legal">Contenido informativo, que no sustituye el análisis individual de cada situación.</p>
</div>
</footer>
<script src="../assets/rastreio.js" defer></script>
</body>
</html>
"""


def pagina_post(p):
    url = f"{BASE}es/{p['slug']}.html"
    foto = f"{BASE}assets/fotos/posts/es-{p['slug']}.jpg"
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": p["titulo"], "description": p["resumo"],
           "datePublished": p["data"], "inLanguage": "es", "mainEntityOfPage": url, "image": [foto],
           "author": {"@type": "Person", "name": "Filipe Ferreira Santana", "jobTitle": "Abogado, OAB/ES 37.159", "url": f"{BASE}autor.html"},
           "publisher": {"@type": "LegalService", "name": "Ferreira Advogados", "url": "https://escritorioferreiraadv.com.br/", "logo": f"{BASE}assets/emblema-prata.png"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "es",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in p["faq"]]}]
    whats = f'{WHATSAPP}?text={quote("¡Hola! Leí el informativo «" + p["titulo"] + "» y quiero hablar con el despacho.")}'
    compartir = f'https://wa.me/?text={quote(p["titulo"] + " " + url)}'
    pontos = "".join(f"<li><p>{e(x)}</p></li>" for x in p["pontos"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(r)}</p></details>" for q, r in p["faq"])
    base = "".join(f"<li>{e(b)}</li>" for b in p["base"])
    fontes = "".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, u in p["fontes"])
    video = (f'<p class="acoes"><a class="botao botao-linha" href="{e(p["video"])}" target="_blank" rel="noopener">Vea el video en español (1 minuto)</a></p>'
             if p.get("video") else "")
    return (cabeca(f"{p['titulo']} | Informativos en español", p["resumo"], url, foto)
            + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n</head>\n' + topo()
            + f"""<main id="conteudo">
<article class="post">
<div class="conteudo coluna">
  <p class="linha-topo"><b>Derecho del Trabajo</b> {data_es(p['data'])}</p>
  <img class="foto-post" src="../assets/fotos/posts/es-{p['slug']}.jpg" width="1200" height="800" fetchpriority="high" alt="">
  <h1>{e(p['titulo'])}</h1>
  <div class="resposta"><strong>{e(p['destaque'])}</strong> {e(p['resumo'])}</div>
  <ol class="pontos">{pontos}</ol>
  {video}
  <aside class="exemplo"><span class="rotulo">Ejemplo</span><p>{e(p['exemplo'])}</p><small>Situación ilustrativa, con nombre inventado.</small></aside>
  <details class="entenda" open><summary>Entienda mejor</summary><div class="texto">{p['corpo']}</div></details>
  <section class="faq"><h2>Preguntas frecuentes</h2>{faq}</section>
  <div class="caixa"><b>Base legal</b><ul>{base}</ul></div>
  <div class="caixa"><b>Fuentes oficiales</b><ul>{fontes}</ul></div>
  <p class="aviso">Publicado el <time datetime="{p['data']}">{data_es(p['data'])}</time>. Texto informativo. Cada situación depende de un análisis propio.</p>
  <section class="autor">
    <img class="autor-foto" src="../assets/advogado.jpg" width="240" height="300" loading="lazy" alt="Filipe Ferreira Santana, abogado">
    <div>
      <span class="rotulo">Quién escribe</span>
      <h2><a href="../autor.html" rel="author">Filipe Ferreira</a></h2>
      <p class="credenciais">Filipe Ferreira Santana, abogado, OAB/ES 37.159.</p>
      <p>El despacho Ferreira Advogados atiende en Derecho del Trabajo en Linhares/ES y en línea para todo Brasil. Puede escribirnos en español.</p>
      <p class="acoes"><a class="botao botao-whatsapp" href="{whats}" target="_blank" rel="noopener">{WHATS_SVG}<span>Escribir por WhatsApp</span></a>
      <a class="botao botao-linha" href="{compartir}" target="_blank" rel="noopener">Compartir con quien lo necesite</a></p>
    </div>
  </section>
</div>
</article>
</main>
""" + rodape())


def pagina_indice(lista):
    url = f"{BASE}es/index.html"
    cartoes = "".join(f"""<a class="cartao" href="{p['slug']}.html"><img src="../assets/fotos/posts/es-{p['slug']}.jpg" width="480" height="300" loading="lazy" alt="">
<span class="meta">Derecho del Trabajo · {data_es(p['data'])}</span><h2>{e(p['titulo'])}</h2><span class="resposta-curta">{e(p['destaque'])}</span></a>""" for p in lista)
    return (cabeca("Informativos en español | Ferreira Advogados",
                   "Información clara, en español, sobre los derechos laborales de quien vino de otro país a trabajar en Brasil.", url)
            + "</head>\n" + topo()
            + f"""<main id="conteudo">
<section class="leia">
<div class="conteudo">
  <h1>Informativos en español</h1>
  <p>Información clara sobre los derechos laborales de quien vino de otro país a trabajar en Brasil. Puede escribirnos en español.</p>
  <div class="lista">{cartoes}</div>
</div>
</section>
</main>
""" + rodape())


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "impressao":
        p = next(x for x in posts() if x["slug"] == sys.argv[2])
        print(impressao(p))
        return
    no_ar = [p for p in posts() if aprovado(p)]
    pasta = RAIZ / "es"
    pasta.mkdir(exist_ok=True)
    for velho in pasta.glob("*.html"):
        velho.unlink()
    for p in no_ar:
        (pasta / f"{p['slug']}.html").write_text(pagina_post(p), encoding="utf-8", newline="\n")
    linhas = ""
    if no_ar:
        (pasta / "index.html").write_text(pagina_indice(no_ar), encoding="utf-8", newline="\n")
        urls = [(f"{BASE}es/index.html", no_ar[0]["data"])] + [(f"{BASE}es/{p['slug']}.html", p["data"]) for p in no_ar]
        linhas = "\n".join(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls)
    (RAIZ / "sitemap-es.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{linhas}\n</urlset>\n',
        encoding="utf-8", newline="\n")
    fora = [p["slug"] for p in posts() if not aprovado(p)]
    print(f"Español: {len(no_ar)} no ar" + (f"; sem selo: {', '.join(fora)}" if fora else ""))


if __name__ == "__main__":
    main()
