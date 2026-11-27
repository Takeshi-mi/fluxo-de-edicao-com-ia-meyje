"""Escreve projetos do Shotcut (.mlt) a partir de cortes, zooms, sons e marcadores.

Formato copiado do Shotcut 26.11.15 / MLT 7.43 (nomes de filtro e propriedades lidos de
share/shotcut/qml/filters). O que já foi conferido está em testes/shotcut/VALIDACAO.md.

Regras:
- Todo tempo é em frames inteiros, na taxa do projeto (nada de segundos soltos).
- Entrada e saída dos clipes ficam no tempo do arquivo de origem; `saida` é inclusiva.
- Keyframes de filtro são relativos ao primeiro frame do clipe na timeline.
- Cada clipe da timeline vira um <chain> próprio, para carregar os filtros dele.
"""
from __future__ import annotations

import json
import math
import subprocess
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path

VERSAO_SHOTCUT = "26.11.15"
VERSAO_MLT = "7.43.0"

# Curvas de keyframe do MLT. Medidas quadro a quadro no melt 7.43: '', e, q, c, p, $, ~.
# As demais seguem o mesmo padrão da tabela do MLT (conferir antes de confiar).
CURVAS = {
    "linear": "", "discreto": "|", "suave": "~", "natural": "$",
    "sine.in": "a", "sine.out": "b", "sine.inout": "c",
    "quad.in": "d", "quad.out": "e", "quad.inout": "f",      # power1 no GSAP
    "cubic.in": "g", "cubic.out": "h", "cubic.inout": "i",   # power2
    "quart.in": "j", "quart.out": "k", "quart.inout": "l",   # power3
    "quint.in": "m", "quint.out": "n", "quint.inout": "o",   # power4
    "expo.in": "p", "expo.out": "q", "expo.inout": "r",
}


def sondar(arquivo: str | Path) -> dict:
    """Duração, índices de stream e tamanho do vídeo como ele APARECE (celular em pé: o arquivo
    guarda 1280x720 com rotação -90; o melt desvira sozinho, então largura/altura vêm trocadas)."""
    saida = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration:stream=index,codec_type,width,height:stream_side_data=rotation",
         "-of", "json", str(arquivo)],
        capture_output=True, text=True, check=True).stdout
    dados = json.loads(saida)
    info = {"duracao": float(dados["format"]["duration"]), "video_index": -1, "audio_index": -1}
    for s in dados["streams"]:
        if s["codec_type"] == "video" and info["video_index"] < 0:
            rot = next((int(d.get("rotation", 0)) for d in s.get("side_data_list", [])), 0)
            w, h = (s["height"], s["width"]) if abs(rot) % 180 == 90 else (s["width"], s["height"])
            info.update(video_index=s["index"], largura=w, altura=h, rotacao=rot)
        elif s["codec_type"] == "audio" and info["audio_index"] < 0:
            info["audio_index"] = s["index"]
    return info


def _sub(pai: ET.Element, tag: str, **attrs) -> ET.Element:
    return ET.SubElement(pai, tag, {k: str(v) for k, v in attrs.items()})


def _prop(pai: ET.Element, nome: str, valor) -> None:
    _sub(pai, "property", name=nome).text = str(valor)


def _rect(r) -> str:
    x, y, w, h = r
    return f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} 1"


@dataclass
class Clipe:
    arquivo: str
    entrada: int          # frame de origem (inclusivo)
    saida: int            # frame de origem (inclusivo)
    nome: str = ""
    filtros: list = field(default_factory=list)

    @property
    def duracao(self) -> int:
        return self.saida - self.entrada + 1

    # --- vídeo ---
    def enquadrar(self, keyframes: list[tuple[int, tuple, str]]) -> "Clipe":
        """Escala/posição por keyframe: [(frame_relativo, (x, y, w, h), curva_do_trecho_seguinte)]."""
        valor = ";".join(f"{f}{CURVAS[c]}={_rect(r)}" for f, r, c in keyframes)
        self.filtros.append(("affine", valor))
        return self

    # --- áudio ---
    def fades(self, entrada: int = 2, saida: int = 2) -> "Clipe":
        """Fades curtos de áudio para tirar estalos. O Shotcut usa no mínimo 2 frames."""
        if entrada:
            self.filtros.append(("fade_in", max(entrada, 2)))
        if saida:
            self.filtros.append(("fade_out", max(saida, 2)))
        return self

    def ganho(self, db: float) -> "Clipe":
        self.filtros.append(("ganho", db))
        return self


@dataclass
class Trilha:
    nome: str
    tipo: str             # "video" ou "audio"
    itens: list = field(default_factory=list)   # (frame_na_timeline, Clipe)

    def fim(self) -> int:
        return max((t + c.duracao for t, c in self.itens), default=0)

    def adicionar(self, clipe: Clipe, em: int | None = None) -> Clipe:
        """Coloca o clipe em `em` (frame da timeline) ou logo depois do último."""
        inicio = self.fim() if em is None else em
        if any(inicio < t + c.duracao and t < inicio + clipe.duracao for t, c in self.itens):
            raise ValueError(f"{self.nome}: clipe sobreposto em {inicio}")
        self.itens.append((inicio, clipe))
        self.itens.sort(key=lambda i: i[0])
        return clipe


class Projeto:
    def __init__(self, largura: int, altura: int, fps: Fraction = Fraction(30000, 1001)):
        self.largura, self.altura, self.fps = largura, altura, Fraction(fps)
        self.trilhas: list[Trilha] = []
        self.marcadores: list[tuple[int, int, str, str]] = []
        self._sondas: dict[str, dict] = {}

    # --- montagem ---
    def trilha(self, nome: str, tipo: str = "video") -> Trilha:
        t = Trilha(nome, tipo)
        self.trilhas.append(t)
        return t

    def marcador(self, frame: int, texto: str, cor: str = "#ff0000", fim: int | None = None) -> None:
        self.marcadores.append((frame, frame if fim is None else fim, texto, cor))

    def escala(self, s: float, cx: float = 0.5, cy: float = 0.5, fonte=None) -> tuple:
        """Retângulo que preenche o quadro com zoom `s`, centrado no ponto (cx, cy) da fonte.

        Sem `fonte`, considera a fonte com o mesmo formato do projeto. Com `fonte=(w, h)`,
        preenche o quadro cortando o que sobra (ex.: horizontal dentro de um vertical).
        """
        fw, fh = fonte or (self.largura, self.altura)
        base = max(self.largura / fw, self.altura / fh) * s
        w, h = fw * base, fh * base
        x = self.largura / 2 - cx * w
        y = self.altura / 2 - cy * h
        x = min(0, max(self.largura - w, x))   # nunca mostrar a borda
        y = min(0, max(self.altura - h, y))
        return (x, y, w, h)

    def duracao(self) -> int:
        return max((t.fim() for t in self.trilhas), default=0)

    # --- escrita ---
    def _sonda(self, arquivo: str) -> dict:
        if arquivo not in self._sondas:
            self._sondas[arquivo] = sondar(arquivo)
        return self._sondas[arquivo]

    def salvar(self, caminho: str | Path) -> Path:
        caminho = Path(caminho)
        total = max(self.duracao(), 1)
        raiz = ET.Element("mlt", {"LC_NUMERIC": "C", "version": VERSAO_MLT,
                                  "title": f"Shotcut version {VERSAO_SHOTCUT}", "producer": "main_bin"})
        perfil = {"description": f"{self.largura}x{self.altura} {float(self.fps):.2f} fps",
                  "width": self.largura, "height": self.altura, "progressive": 1,
                  "sample_aspect_num": 1, "sample_aspect_den": 1,
                  "display_aspect_num": self.largura // math.gcd(self.largura, self.altura),
                  "display_aspect_den": self.altura // math.gcd(self.largura, self.altura),
                  "frame_rate_num": self.fps.numerator, "frame_rate_den": self.fps.denominator,
                  "colorspace": 709}
        _sub(raiz, "profile", **perfil)
        _prop(_sub(raiz, "playlist", id="main_bin"), "xml_retain", 1)

        preto = _sub(raiz, "producer", id="black", **{"in": 0, "out": total - 1})
        for k, v in [("length", total), ("eof", "pause"), ("resource", 0), ("aspect_ratio", 1),
                     ("mlt_service", "color"), ("mlt_image_format", "rgba"), ("set.test_audio", 0)]:
            _prop(preto, k, v)
        _sub(_sub(raiz, "playlist", id="background"), "entry", producer="black",
             **{"in": 0, "out": total - 1})

        n_chain = n_filtro = 0
        playlists = []
        for i, trilha in enumerate(self.trilhas):
            pl = ET.Element("playlist", id=f"playlist{i}")
            _prop(pl, "shotcut:video" if trilha.tipo == "video" else "shotcut:audio", 1)
            _prop(pl, "shotcut:name", trilha.nome)
            cursor = 0
            for inicio, clipe in trilha.itens:
                if inicio > cursor:
                    _sub(pl, "blank", length=inicio - cursor)
                info = self._sonda(clipe.arquivo)
                comprimento = round(info["duracao"] * self.fps)
                ch = _sub(raiz, "chain", id=f"chain{n_chain}", out=comprimento - 1)
                for k, v in [("length", comprimento), ("eof", "pause"),
                             ("resource", Path(clipe.arquivo).resolve().as_posix()),
                             ("mlt_service", "avformat-novalidate"), ("seekable", 1),
                             ("audio_index", info["audio_index"]),
                             ("video_index", info["video_index"] if trilha.tipo == "video" else -1),
                             ("mute_on_pause", 0),
                             ("shotcut:caption", clipe.nome or Path(clipe.arquivo).name),
                             ("xml", "was here")]:
                    _prop(ch, k, v)
                for tipo, valor in clipe.filtros:
                    f = _sub(ch, "filter", id=f"filter{n_filtro}",
                             **{"in": clipe.entrada, "out": clipe.saida})
                    n_filtro += 1
                    if tipo == "affine":
                        for k, v in [("background", "color:#00000000"), ("mlt_service", "affine"),
                                     ("shotcut:filter", "affineSizePosition"),
                                     ("transition.fill", 1), ("transition.distort", 0),
                                     ("transition.rect", valor), ("transition.valign", "middle"),
                                     ("transition.halign", "center"), ("shotcut:animIn", 0),
                                     ("shotcut:animOut", 0), ("transition.threads", 0)]:
                            _prop(f, k, v)
                    elif tipo == "fade_in":
                        for k, v in [("window", 75), ("max_gain", "20dB"),
                                     ("level", f"0=-60;{valor - 1}=0"), ("mlt_service", "volume"),
                                     ("shotcut:filter", "fadeInVolume"), ("shotcut:animIn", valor)]:
                            _prop(f, k, v)
                    elif tipo == "fade_out":
                        d = clipe.duracao
                        for k, v in [("window", 75), ("max_gain", "20dB"),
                                     ("level", f"{d - valor}=0;{d - 1}=-60"), ("mlt_service", "volume"),
                                     ("shotcut:filter", "fadeOutVolume"), ("shotcut:animOut", valor)]:
                            _prop(f, k, v)
                    elif tipo == "ganho":
                        for k, v in [("window", 75), ("max_gain", "20dB"), ("level", valor),
                                     ("mlt_service", "volume"), ("shotcut:filter", "audioGain")]:
                            _prop(f, k, v)
                _sub(pl, "entry", producer=f"chain{n_chain}",
                     **{"in": clipe.entrada, "out": clipe.saida})
                n_chain += 1
                cursor = inicio + clipe.duracao
            playlists.append((pl, trilha))
        for pl, _ in playlists:
            raiz.append(pl)

        tr = _sub(raiz, "tractor", id="tractor0", title=f"Shotcut version {VERSAO_SHOTCUT}",
                  **{"in": 0, "out": total - 1})
        _prop(tr, "shotcut", 1)
        _prop(tr, "shotcut:projectAudioChannels", 2)
        _prop(tr, "shotcut:projectFolder", 0)
        if self.marcadores:
            lista = _sub(tr, "properties", name="shotcut:markers")
            for n, (ini, fim, texto, cor) in enumerate(sorted(self.marcadores)):
                m = _sub(lista, "properties", name=str(n))
                _prop(m, "text", texto)
                _prop(m, "start", ini)
                _prop(m, "end", fim)
                _prop(m, "color", cor)
        _sub(tr, "track", producer="background")
        for i, (_, trilha) in enumerate(playlists, start=1):
            attrs = {"producer": f"playlist{i - 1}"}
            if trilha.tipo == "audio":
                attrs["hide"] = "video"
            _sub(tr, "track", **attrs)
        n_tr = 0
        primeira_video = True
        for i, (_, trilha) in enumerate(playlists, start=1):
            mix = _sub(tr, "transition", id=f"transition{n_tr}")
            n_tr += 1
            for k, v in [("a_track", 0), ("b_track", i), ("mlt_service", "mix"),
                         ("always_active", 1), ("sum", 1)]:
                _prop(mix, k, v)
            if trilha.tipo == "video":
                bl = _sub(tr, "transition", id=f"transition{n_tr}")
                n_tr += 1
                for k, v in [("a_track", 0), ("b_track", i), ("version", "0.1"),
                             ("mlt_service", "frei0r.cairoblend"), ("threads", 0),
                             ("disable", 1 if primeira_video else 0)]:
                    _prop(bl, k, v)
                primeira_video = False

        ET.indent(raiz, space="  ")
        caminho.parent.mkdir(parents=True, exist_ok=True)
        ET.ElementTree(raiz).write(caminho, encoding="utf-8", xml_declaration=True)
        return caminho


def renderizar(projeto: str | Path, saida: str | Path, rapido: bool = True) -> Path:
    """Renderiza o .mlt com o melt do Shotcut (o mesmo motor que o Shotcut usa)."""
    melt = Path(r"C:\Program Files\Shotcut\melt.exe")
    args = [str(melt), "-silent", str(projeto), "-consumer", f"avformat:{saida}",
            "vcodec=libx264", f"crf={23 if rapido else 18}", f"preset={'veryfast' if rapido else 'medium'}",
            "acodec=aac", "ab=192k", "real_time=-2"]
    subprocess.run(args, check=True, capture_output=True)
    return Path(saida)
