"""Gera e renderiza os projetos de teste do Shotcut (16:9 e 9:16).

Uso: python scripts/teste_shotcut.py [--sem-render]
Saída: testes/shotcut/teste_16x9_v01.mlt, teste_9x16_v01.mlt e os MP4 renderizados.

Mídia de teste (testes/shotcut/midia): CLIPE A (20 s) e CLIPE B (12 s), 29,97 fps, com o
número do frame e o timecode gravados na imagem e uma linha vermelha no centro horizontal.
Cada segmento tem 90 frames, então os cortes caem em 90, 180 e 270 na timeline.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shotcut_mlt import Clipe, Projeto, renderizar  # noqa: E402

PASTA = Path(__file__).resolve().parent.parent / "testes" / "shotcut"
A = str(PASTA / "midia" / "teste_A.mp4")
B = str(PASTA / "midia" / "teste_B.mp4")
SFX = str(PASTA / "midia" / "sfx_teste.wav")

# (arquivo, entrada, saída) no tempo da origem: deve aparecer "frame <entrada>" no 1º quadro.
CORTES = [(A, 60, 149), (A, 240, 329), (B, 30, 119), (A, 420, 509)]


def montar(largura, altura):
    p = Projeto(largura, altura)
    v1 = p.trilha("V1 camera", "video")
    a1 = p.trilha("A1 sfx", "audio")
    vertical = altura > largura
    fonte = (1920, 1080)
    esc = lambda s, cx=0.5: p.escala(s, cx=cx, fonte=fonte)  # noqa: E731

    for n, (arq, ent, sai) in enumerate(CORTES, start=1):
        c = Clipe(arq, ent, sai, nome=f"s{n:03d}").fades()
        if n == 1:    # plano aberto, parado
            c.enquadrar([(0, esc(1.0), "linear")])
        elif n == 2:  # plano fechado (alternância no corte); no vertical, pan seguindo o "rosto"
            if vertical:
                c.enquadrar([(0, esc(1.0, 0.3), "sine.inout"), (89, esc(1.0, 0.7), "linear")])
            else:
                c.enquadrar([(0, esc(1.25), "linear")])
        elif n == 3:  # punch na "palavra" do frame 30 do clipe: expo.out em 9 frames
            c.enquadrar([(0, esc(1.0), "linear"), (29, esc(1.0), "expo.out"), (38, esc(1.15), "linear")])
        else:         # aproximação lenta e contínua
            c.enquadrar([(0, esc(1.0), "sine.inout"), (89, esc(1.10), "linear")])
        v1.adicionar(c)

    punch = 180 + 29
    a1.adicionar(Clipe(SFX, 0, 17, nome="sfx01 impacto").ganho(-12).fades(0, 2), em=punch)

    p.marcador(90, "corte s002: deve mostrar 'frame 240'", "#ff0000")
    p.marcador(punch, "cam01 punch + sfx01", "#0080ff", fim=punch + 9)
    p.marcador(270, "s004: aproximacao lenta 100->110%", "#00a000")
    return p


def main():
    renderiza = "--sem-render" not in sys.argv
    for nome, (w, h) in {"16x9": (1920, 1080), "9x16": (1080, 1920)}.items():
        mlt = montar(w, h).salvar(PASTA / f"teste_{nome}_v01.mlt")
        print("projeto:", mlt)
        if renderiza:
            mp4 = renderizar(mlt, PASTA / f"teste_{nome}_v01.mp4")
            print("render:", mp4)


if __name__ == "__main__":
    main()
