"""Página da Calculadora de FGTS e multa (Yosef, 06/12/2026, ação orgânica pedida pelo Dr. Filipe).

Mesmo modelo da calculadora de horas extras (ferramentas/calc_horas.py). O cálculo roda no navegador
(assets/calc-fgts.js). Lei lida no Planalto: Lei 8.036/1990, arts. 15, 18, 20, 20-A, 20-D; CLT, art. 484-A.
"""
import json

PAGINA = "calculadora-fgts.html"
TITULO_PAG = "Calculadora de FGTS e multa de 40%"
DESCRICAO = ("Calcule a multa do FGTS na demissão e quanto você pode sacar: 40% na dispensa sem justa causa, 20% no "
             "acordo, regra do saque-aniversário e estimativa do saldo pelos depósitos de 8%.")
PALAVRAS_POSTS = ("fgts", "saque-aniversario", "multa-de-40", "seguro-desemprego")

FAQ = [
    ("Sobre o que é calculada a multa de 40%?", "Sobre todos os depósitos feitos durante o contrato, com correção e juros, e não só sobre o saldo de hoje (Lei 8.036/1990, art. 18, § 1º). Saques feitos antes, como o saque-aniversário, não diminuem a base da multa."),
    ("Quem optou pelo saque-aniversário recebe a multa?", "Sim. Na demissão sem justa causa, recebe a multa de 40%, mas não saca o saldo da conta (Lei 8.036/1990, arts. 20-A, § 2º, II, e 20-D, § 7º)."),
    ("Quanto a empresa deposita de FGTS por mês?", "8% da remuneração, incluído o 13º salário (Lei 8.036/1990, art. 15)."),
    ("Na demissão por acordo, quanto recebo?", "Multa de 20% e saque de até 80% do saldo, sem seguro-desemprego (CLT, art. 484-A)."),
    ("O valor da calculadora é o que vou receber?", "É uma estimativa. O valor certo está no extrato do FGTS, que mostra cada depósito; depósito que falta pode ser cobrado (Lei 8.036/1990, art. 25)."),
]

FOTO = "assets/fotos/calculadora.jpg"
FOTO_P = "assets/fotos/calculadora-p.jpg"


def pagina(cabeca, rodape, base_url, fim, versao, e, oab, advogado, nome, site, autor=None):
    url = f"{base_url}{PAGINA}"
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(r)}</p></details>" for q, r in FAQ)
    ld = json.dumps([
        {"@context": "https://schema.org", "@type": "WebApplication", "name": TITULO_PAG, "url": url,
         "applicationCategory": "FinanceApplication", "operatingSystem": "Navegador", "inLanguage": "pt-BR",
         "description": DESCRICAO, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"},
         "author": autor or {"@type": "Person", "name": advogado, "jobTitle": f"Advogado, {oab}", "url": site},
         "publisher": {"@type": "LegalService", "name": nome, "url": site}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in FAQ]},
    ], ensure_ascii=False)
    corpo = f"""<article class="post calculadora">
<div class="conteudo coluna">
  <p class="linha-topo"><b>Direito Trabalhista</b> Ferramenta<a href="index.html#trabalhista">Todos os informativos</a></p>
  <img class="foto-post" src="{FOTO}" width="1200" height="800" fetchpriority="high" alt="">
  <h1>{TITULO_PAG}</h1>
  <div class="resposta"><strong>Na demissão sem justa causa, a multa é de 40% sobre todos os depósitos do contrato.</strong> Informe os dados abaixo para estimar a multa e quanto você pode sacar.</div>
  <form id="calc-fgts" class="calc-form" novalidate>
    <label>Como o contrato terminou
      <select name="tipo">
        <option value="sem_justa">Fui dispensado sem justa causa (ou rescisão indireta)</option>
        <option value="acordo">Demissão por acordo (art. 484-A)</option>
        <option value="reciproca">Culpa recíproca ou força maior reconhecida pela Justiça</option>
        <option value="pedido">Pedi demissão</option>
        <option value="justa">Fui dispensado por justa causa</option>
      </select></label>
    <label>Modalidade do FGTS
      <select name="modalidade"><option value="rescisao">Saque-rescisão (a regra)</option><option value="aniversario">Saque-aniversário</option></select></label>
    <label>Total depositado no contrato, com correção e juros, se souber (R$)<input name="depositos" inputmode="decimal" placeholder="do extrato do FGTS"></label>
    <p class="calc-nota">Não sabe? Informe o salário e o tempo de empresa para uma estimativa.</p>
    <div class="calc-duas">
      <label>Salário mensal (R$)<input name="salario" inputmode="decimal" placeholder="ex.: 2.500,00"></label>
      <label>Meses de empresa<input name="meses" inputmode="numeric" placeholder="ex.: 30"></label>
    </div>
    <label>Saldo de hoje na conta deste contrato, se for diferente (R$)<input name="saldo" inputmode="decimal" placeholder="opcional, para calcular o saque"></label>
    <button class="botao" type="submit">Calcular meu FGTS</button>
  </form>
  <section id="resultado" class="calc-resultado" hidden aria-live="polite"></section>
  <details class="entenda" open><summary>Como o cálculo é feito</summary>
  <div class="texto"><ul>
    <li><b>Depósito mensal:</b> 8% da remuneração, incluído o 13º (Lei 8.036/1990, art. 15). A estimativa soma 8% do salário por mês e do 13º e não inclui correção nem juros.</li>
    <li><b>Multa:</b> 40% dos depósitos do contrato na dispensa sem justa causa (art. 18, § 1º); 20% na culpa recíproca ou força maior (art. 18, § 2º) e na demissão por acordo (CLT, art. 484-A, I, b); nada no pedido de demissão e na justa causa.</li>
    <li><b>Saque:</b> todo o saldo na dispensa sem justa causa, na rescisão indireta, na culpa recíproca e na força maior (art. 20, I); até 80% no acordo (CLT, art. 484-A, § 1º); quem está no saque-aniversário não saca o saldo, mas recebe a multa (arts. 20-A, § 2º, II, e 20-D, § 7º).</li>
  </ul>
  <p>Veja o <a href="fgts-e-seguro-desemprego.html">guia completo de FGTS e seguro-desemprego</a> e a <a href="calculadora-rescisao.html">calculadora de rescisão</a>.</p></div></details>
  <section class="faq"><h2>Perguntas frequentes</h2>{faq}</section>
  <div class="caixa"><b>Base legal</b><ul><li>Lei 8.036/1990, arts. 15, 18, §§ 1º e 2º, 20, I, 20-A, § 2º, II, 20-D, § 7º, e 25</li><li>CLT, art. 484-A</li></ul></div>
  <p class="aviso">Ferramenta informativa, revisada por {e(advogado)}, advogado ({oab}). O resultado é uma estimativa e não substitui a análise do caso com os documentos.</p>
  {fim}
"""
    extra = f'\n<script type="application/ld+json">{ld}</script>'
    return (cabeca(f"{TITULO_PAG} | Saque na demissão", DESCRICAO, url, "", "website", f"{base_url}assets/calculadora-capa.jpg", extra)
            + corpo + rodape("") + f'<script src="assets/calc-fgts.js?v={versao("assets/calc-fgts.js")}" defer></script>\n</body>\n</html>\n')


def cartao_fixo(e):
    return (f'<a class="cartao fixado" data-area="trabalhista" data-fixo="1" href="{PAGINA}">'
            f'<img src="{FOTO_P}" width="480" height="300" loading="lazy" alt="">'
            '<span class="meta">Direito Trabalhista · Ferramenta</span>'
            f'<h2>{e(TITULO_PAG)}</h2>'
            '<span class="resposta-curta">Calcule a multa e o saque do FGTS.</span></a>')


def quadro_post(slug):
    if not any(k in slug for k in PALAVRAS_POSTS):
        return ""
    return ('<div class="caixa calc-chamada"><b>Calculadora de FGTS e multa</b>'
            '<p>Estime a multa de 40% e quanto você pode sacar na saída.</p>'
            f'<a class="botao botao-linha" href="../{PAGINA}">Calcular meu FGTS</a></div>')
