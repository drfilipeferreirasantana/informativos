"""Reels com música de fundo (ordem do Dr. Filipe em 07/12/2026: "é possível colocar fundo
musical nos posts do Instagram?").

A API do Instagram não põe música da biblioteca do aplicativo em post de foto. Por isso a arte
do Instagram (imagens/SLUG-instagram.jpg) vira um Reel de 10 segundos (imagens/SLUG-reel.mp4):
fundo azul-marinho, zoom lento e música embutida. O sistema do escritório, ao publicar no
Instagram, usa o Reel quando ele existe; senão, publica a foto.

Música: arquivos de assets/musicas (.mp3, .m4a ou .wav), em rodízio. Só entra música própria ou
com licença para uso comercial em redes sociais. Se a pasta estiver vazia, o script cria uma trilha
original (trilha-original-1.wav), sem direito autoral de terceiros.

Só gera para informativos publicados nos últimos DIAS dias, para o repositório não crescer demais.
Uso: python ferramentas/reels.py   (precisa do ffmpeg; sem ele, avisa e sai sem erro)
"""
import json, math, random, shutil, struct, subprocess, sys, wave
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MUSICAS = RAIZ / "assets" / "musicas"
DIAS = 10
DURACAO = 10


def trilha_original(destino, segundos=14, taxa=44100):
    """Trilha calma e original: acordes suaves (Dó, Lá menor, Fá, Sol) com arpejo leve."""
    random.seed(7)
    acordes = [[261.63, 329.63, 392.00, 493.88], [220.00, 261.63, 329.63, 392.00],
               [174.61, 220.00, 261.63, 329.63], [196.00, 246.94, 293.66, 392.00]]
    n = segundos * taxa
    por_acorde = n // len(acordes)
    dados = bytearray()
    for i in range(n):
        t = i / taxa
        k = min(i // por_acorde, len(acordes) - 1)
        pos = (i - k * por_acorde) / por_acorde
        env = min(1.0, pos * 6) * min(1.0, (1 - pos) * 6)
        v = sum(math.sin(2 * math.pi * f * t) + 0.25 * math.sin(4 * math.pi * f * t) for f in acordes[k]) * 0.06 * env
        nota = acordes[k][int(t * 4) % 4] * 2
        fase = (t * 4) % 1
        v += math.sin(2 * math.pi * nota * t) * 0.05 * math.exp(-fase * 5)
        geral = min(1.0, t / 1.5) * min(1.0, (segundos - t) / 2.0)
        s = max(-1.0, min(1.0, v * geral))
        dados += struct.pack("<hh", int(s * 30000), int(s * 30000))
    with wave.open(str(destino), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(taxa); w.writeframes(bytes(dados))


def musicas():
    MUSICAS.mkdir(parents=True, exist_ok=True)
    lista = sorted(p for p in MUSICAS.iterdir() if p.suffix.lower() in (".mp3", ".m4a", ".wav"))
    if not lista:
        destino = MUSICAS / "trilha-original-1.wav"
        trilha_original(destino)
        lista = [destino]
    return lista


def recentes():
    limite = (date.today() - timedelta(days=DIAS)).isoformat()
    hoje = date.today().isoformat()
    for f in sorted((RAIZ / "conteudo").glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        if limite <= str(d.get("data", "")) <= hoje and (RAIZ / "posts" / f"{d['slug']}.html").exists():
            yield d["slug"]


def gerar(arte, musica, destino):
    quadros = DURACAO * 30
    # 11/12/2026: o zoom antigo (zoom+0.0006 ate 1.08) parava aos 4,4 s e o video ficava congelado
    # ate o fim, aos trancos. Agora o zoom vai de 1 a 1,05 ao longo dos 10 s inteiros, sobre a arte
    # ampliada 2x (movimento liso) e com zoom menor (a foto e a estrela nao encostam na borda).
    # A arte sobe para y=180: a resposta e a OAB saem de baixo da legenda e dos botoes do Reels.
    filtro = (f"[0:v]scale=2160:2700:flags=lanczos,zoompan=z='1+0.05*on/{quadros - 1}':d={quadros}:"
              f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1350:fps=30,"
              f"pad=1080:1920:0:180:color=0x13233f,format=yuv420p[v];"
              f"[1:a]afade=t=in:d=1,afade=t=out:st={DURACAO - 1.5}:d=1.5,volume=0.8[a]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(arte), "-i", str(musica),
           "-filter_complex", filtro, "-map", "[v]", "-map", "[a]", "-t", str(DURACAO),
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-c:a", "aac", "-b:a", "128k",
           "-movflags", "+faststart", str(destino)]
    subprocess.run(cmd, check=True)


def main():
    if not shutil.which("ffmpeg"):
        print("ffmpeg não encontrado: Reels não gerados (as fotos continuam valendo).")
        return
    faixas = musicas()
    feitos = 0
    for i, slug in enumerate(recentes()):
        arte = RAIZ / "imagens" / f"{slug}-instagram.jpg"
        destino = RAIZ / "imagens" / f"{slug}-reel.mp4"
        if not arte.exists() or destino.exists():
            continue
        gerar(arte, faixas[i % len(faixas)], destino)
        feitos += 1
    print(f"{feitos} Reel(s) gerado(s).")


if __name__ == "__main__":
    sys.exit(main())
