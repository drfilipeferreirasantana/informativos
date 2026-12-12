"""Selo do Revisor Editorial (12/12/2026, aprovado pelo Dr. Filipe).

Informativo com data a partir de CORTE só entra no ar com o selo. O selo fica em
revisao/selos.json e guarda a impressão do texto, da foto e da arte: mudou uma
palavra ou a imagem, o selo cai e a revisão é refeita. Quem escreve não dá o selo;
as conferências estão em cerebro-yosef, 18-playbooks/revisor-editorial-conferencia.md.

Uso:
  python -X utf8 ferramentas/revisao.py pendentes [--dias 7]
  python -X utf8 ferramentas/revisao.py anteriores [--max 3]   (os que já estavam no ar, nunca revisados)
  python -X utf8 ferramentas/revisao.py registrar SLUG veredito.json
     veredito.json: {"veredito": "aprovado" ou "reprovado", "impressao": "...",
                     "fontes": ["https://..."], "diz": "...", "erros": ["..."]}
"""
import hashlib
import json
import sys
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SELOS = RAIZ / "revisao" / "selos.json"
CORTE = "2026-12-13"
CAMPOS = ("titulo", "destaque", "resumo", "pontos", "exemplo", "corpo", "faq", "base", "fontes", "data")


def impressao(p):
    h = hashlib.sha256(json.dumps([p.get(c) or "" for c in CAMPOS], ensure_ascii=False).replace("\\r\\n", "\\n").encode("utf-8"))
    for arq in (f"assets/fotos/posts/{p['slug']}.jpg", f"imagens/{p['slug']}-instagram.jpg", f"imagens/{p['slug']}-capa.jpg"):
        arq = RAIZ / arq
        h.update(arq.read_bytes() if arq.exists() else b"sem arquivo")
    return h.hexdigest()


def ler_selos():
    return json.loads(SELOS.read_text(encoding="utf-8")) if SELOS.exists() else {}


def gravar_selos(selos):
    SELOS.parent.mkdir(exist_ok=True)
    SELOS.write_text(json.dumps(selos, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


def situacao(p, selos):
    """aprovado | reprovado | anterior (no ar antes do corte, sem revisão) | alterado | sem selo"""
    s = selos.get(p["slug"])
    if not s:
        return "sem selo"
    return s["veredito"] if s["impressao"] == impressao(p) else "alterado"


def pode_ir_ao_ar(p, selos):
    return situacao(p, selos) in ("aprovado", "anterior")


def posts():
    return [json.loads(a.read_text(encoding="utf-8")) for a in sorted((RAIZ / "conteudo").glob("*.json"))]


def argumento(nome, padrao):
    return int(sys.argv[sys.argv.index(nome) + 1]) if nome in sys.argv else padrao


def main():
    acao = sys.argv[1] if len(sys.argv) > 1 else ""
    selos = ler_selos()
    if acao in ("pendentes", "anteriores"):
        if acao == "pendentes":
            limite = (date.today() + timedelta(days=argumento("--dias", 7))).isoformat()
            lista = [p for p in posts() if p["data"] <= limite and not pode_ir_ao_ar(p, selos)]
        else:
            lista = [p for p in reversed(posts()) if situacao(p, selos) == "anterior"][:argumento("--max", 3)]
        print(json.dumps([{"slug": p["slug"], "data": p["data"], "titulo": p["titulo"], "situacao": situacao(p, selos),
                           "erros": selos.get(p["slug"], {}).get("erros", []), "impressao": impressao(p)} for p in lista],
                         ensure_ascii=False, indent=1))
        return
    if acao == "registrar" and len(sys.argv) == 4:
        slug = sys.argv[2]
        p = next((x for x in posts() if x["slug"] == slug), None)
        if not p:
            sys.exit(f"Informativo não encontrado: {slug}")
        v = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
        fontes, erros, diz = v.get("fontes") or [], v.get("erros") or [], str(v.get("diz") or "").strip()
        if v.get("impressao") != impressao(p):
            sys.exit("O informativo mudou depois da leitura. Leia de novo e revise a versão atual.")
        if v.get("veredito") == "aprovado":
            if not fontes or not diz or erros:
                sys.exit("Para aprovar: fonte aberta, o que ela diz e nenhum erro pendente.")
        elif v.get("veredito") != "reprovado" or not erros:
            sys.exit("Veredito: 'aprovado', ou 'reprovado' com os erros.")
        selos[slug] = {"veredito": v["veredito"], "impressao": v["impressao"], "em": date.today().isoformat(),
                       "fontes": fontes, "diz": diz, "erros": erros, "no_ar": selos.get(slug, {}).get("no_ar", False)}
        gravar_selos(selos)
        print(f"{slug}: {v['veredito']}")
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
