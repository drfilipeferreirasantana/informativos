"""Página da Calculadora de horas extras (Yosef, 06/12/2026, ação orgânica aprovada pelo Dr. Filipe).

Já com a nova jornada da Emenda Constitucional 141/2026 (42 horas a partir de 16/12/2026; 40 horas
um ano depois) e os divisores 210 e 200 do Decreto 13.173/2026, art. 5º. O cálculo roda no
navegador (assets/calc-horas.js). Mesmo modelo da calculadora de rescisão (ferramentas/calculadora.py).
"""
import json

PAGINA = "calculadora-horas-extras.html"
TITULO_PAG = "Calculadora de horas extras"
DESCRICAO = ("Calcule o valor da hora extra com a nova jornada de 42 horas: salário-hora pelo divisor 210 ou 200, "
             "adicional de 50% ou o da sua convenção e o total do mês.")
# informativos que recebem o quadro "Calcule as suas horas extras"
PALAVRAS_POSTS = ("hora-extra", "horas-extras", "banco-de-horas", "jornada", "escala", "6x1", "setima-e-oitava",
                  "controle-de-ponto", "responder-chefe", "16-de-dezembro")

FAQ = [
    ("Como se calcula o valor da hora extra?", "Divide-se o salário mensal pelo divisor da jornada para achar o valor da hora normal. A hora extra vale essa hora com pelo menos 50% a mais (Constituição, art. 7º, XVI)."),
    ("Qual divisor usar depois de 16 de dezembro de 2026?", "Para a jornada de 42 horas semanais, o divisor 210; para a de 40 horas, o divisor 200. Se a lei, a convenção ou o contrato preveem divisor menor, vale o mais favorável ao empregado (Decreto 13.173/2026, art. 5º)."),
    ("Minha convenção paga mais de 50%. E agora?", "Escolha o percentual da sua convenção na calculadora. O mínimo da Constituição é 50%, e a convenção ou o contrato podem prever mais."),
    ("O valor da calculadora é o que vou receber?", "É uma estimativa bruta, antes de INSS e Imposto de Renda. Adicionais, comissões, o reflexo nas outras verbas e as horas reais registradas mudam o resultado."),
]

FOTO = "assets/fotos/posts/horas-extras-limite-e-adicional.jpg"
FOTO_P = "assets/fotos/posts/horas-extras-limite-e-adicional-p.jpg"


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
  <div class="resposta"><strong>A hora extra vale pelo menos 50% a mais que a hora normal.</strong> A partir de 16 de dezembro de 2026, a jornada normal passa a ter no máximo 42 horas por semana, e o valor da hora é calculado pelo divisor 210. Informe os dados abaixo para estimar quanto valem as suas horas extras.</div>
  <form id="calc-horas" class="calc-form" novalidate>
    <label>Salário mensal (R$)<input name="salario" inputmode="decimal" placeholder="ex.: 2.500,00" required></label>
    <label>Jornada normal
      <select name="divisor">
        <option value="210" selected>42 horas por semana (a partir de 16/12/2026): divisor 210</option>
        <option value="200">40 horas por semana: divisor 200</option>
        <option value="outro">Divisor menor, da convenção ou do contrato</option>
      </select></label>
    <label id="linha-divisor" hidden>Divisor da convenção ou do contrato<input name="outro" inputmode="numeric" placeholder="ex.: 180"></label>
    <div class="calc-duas">
      <label>Horas extras no mês<input name="horas" inputmode="decimal" placeholder="ex.: 20" required></label>
      <label>Adicional
        <select name="adicional">
          <option value="50" selected>50% (mínimo da Constituição)</option>
          <option value="60">60%</option><option value="70">70%</option><option value="75">75%</option>
          <option value="80">80%</option><option value="100">100%</option>
        </select></label>
    </div>
    <button class="botao" type="submit">Calcular minhas horas extras</button>
  </form>
  <section id="resultado" class="calc-resultado" hidden aria-live="polite"></section>
  <details class="entenda" open><summary>Como o cálculo é feito</summary>
  <div class="texto"><ul>
    <li><b>Hora normal:</b> salário mensal dividido pelo divisor da jornada. O divisor é 210 para 42 horas semanais e 200 para 40 horas; divisor menor previsto em lei, convenção, acordo coletivo ou jornada contratual menor prevalece, por ser mais favorável ao empregado (Decreto 13.173/2026, art. 5º).</li>
    <li><b>Hora extra:</b> a hora normal com o adicional, de pelo menos 50% (Constituição, art. 7º, XVI; CLT, art. 59, § 1º).</li>
    <li><b>Limite:</b> em regra, no máximo 2 horas extras por dia (CLT, art. 59).</li>
  </ul>
  <p>A jornada normal passa a 42 horas semanais em 16/12/2026 e a 40 horas um ano depois, sem redução de salário (Emenda Constitucional 141/2026, arts. 2º e 6º). Veja o <a href="horas-extras-e-jornada.html">guia completo de horas extras e jornada</a>.</p></div></details>
  <section class="faq"><h2>Perguntas frequentes</h2>{faq}</section>
  <div class="caixa"><b>Base legal</b><ul><li>Constituição Federal, art. 7º, XIII e XVI</li><li>Emenda Constitucional 141/2026, arts. 2º e 6º</li><li>Decreto 13.173/2026, art. 5º (divisores 210 e 200)</li><li>CLT, art. 59, caput e § 1º</li></ul></div>
  <p class="aviso">Ferramenta informativa, revisada por {e(advogado)}, advogado ({oab}). O resultado é uma estimativa e não substitui a análise do caso com os documentos.</p>
  {fim}
"""
    extra = f'\n<script type="application/ld+json">{ld}</script>'
    return (cabeca(f"{TITULO_PAG} | Nova jornada de 42 horas", DESCRICAO, url, "", "website", f"{base_url}{FOTO}", extra)
            + corpo + rodape("") + f'<script src="assets/calc-horas.js?v={versao("assets/calc-horas.js")}" defer></script>\n</body>\n</html>\n')


def cartao_fixo(e):
    return (f'<a class="cartao fixado" data-area="trabalhista" data-fixo="1" href="{PAGINA}">'
            f'<img src="{FOTO_P}" width="480" height="300" loading="lazy" alt="">'
            '<span class="meta">Direito Trabalhista · Ferramenta</span>'
            f'<h2>{e(TITULO_PAG)}</h2>'
            '<span class="resposta-curta">Calcule suas horas extras com a nova jornada.</span></a>')


def quadro_post(slug):
    if not any(k in slug for k in PALAVRAS_POSTS):
        return ""
    return ('<div class="caixa calc-chamada"><b>Calculadora de horas extras</b>'
            '<p>Estime o valor da hora extra com a nova jornada de 42 horas.</p>'
            f'<a class="botao botao-linha" href="../{PAGINA}">Calcular minhas horas extras</a></div>')
