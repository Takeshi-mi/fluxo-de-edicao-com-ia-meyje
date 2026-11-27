"""Mesmo teste do Shotcut, salvo como projeto do Kdenlive e renderizado pelo melt do Kdenlive.

Uso: python scripts/teste_kdenlive.py [--sem-render]
Saída: testes/kdenlive/teste_16x9_v01.kdenlive, teste_9x16_v01.kdenlive e os MP4.
"""
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from kdenlive_mlt import salvar_kdenlive  # noqa: E402
from teste_shotcut import montar  # noqa: E402

PASTA = Path(__file__).resolve().parent.parent / "testes" / "kdenlive"
MELT = Path(r"C:\Program Files\kdenlive\bin\melt.exe")
PERFIS = {"16x9": "atsc_1080p_2997", "9x16": ""}   # o Kdenlive não tem vertical a 29,97


def main():
    renderiza = "--sem-render" not in sys.argv
    for nome, (w, h) in {"16x9": (1920, 1080), "9x16": (1080, 1920)}.items():
        proj = salvar_kdenlive(montar(w, h), PASTA / f"teste_{nome}_v01.kdenlive", perfil=PERFIS[nome])
        print("projeto:", proj)
        if renderiza:
            mp4 = PASTA / f"teste_{nome}_v01.mp4"
            t0 = time.time()
            subprocess.run([str(MELT), "-silent", str(proj), "-consumer", f"avformat:{mp4}",
                            "vcodec=libx264", "crf=23", "preset=veryfast", "acodec=aac", "ab=192k",
                            "real_time=-2"], check=True, capture_output=True)
            print(f"render: {mp4} ({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
