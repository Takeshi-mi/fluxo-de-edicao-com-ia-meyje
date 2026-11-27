"""Escreve projetos do Kdenlive (.kdenlive, documento 1.1) a partir do mesmo `Projeto` do Shotcut.

Formato copiado de um projeto real da suíte de testes do Kdenlive (tests/dataset/test-keyframes.kdenlive,
tag v26.08.3) e das definições de efeito (data/effects/qtblend.xml, fadein.xml, fadeout.xml, volume.xml).

Diferenças em relação ao Shotcut, que este módulo resolve:
- Clipe de câmera vira duas peças: vídeo numa trilha V e áudio numa trilha A, agrupadas (AVSplit).
- Cada trilha é um <tractor> com duas <playlist> (para os mixes).
- Há um clipe-mestre no bin, um <chain> de vídeo e um de áudio por arquivo, a sequência (com uuid)
  e um tractor final de projeto.
- Marcadores vão em JSON na sequência; a cor vem de uma categoria definida no bin.
"""
from __future__ import annotations

import hashlib
import json
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path

from shotcut_mlt import Projeto, VERSAO_MLT, _prop, _sub

VERSAO_KDENLIVE = "26.08.3"


def hash_kdenlive(arquivo: str | Path) -> str:
    """md5 do arquivo inteiro (até 2 MB) ou do primeiro + último 1 MB, como o Kdenlive calcula."""
    p = Path(arquivo)
    tam = p.stat().st_size
    with p.open("rb") as f:
        if tam > 2_000_000:
            dados = f.read(1_000_000)
            f.seek(tam - 1_000_000)
            dados += f.read()
        else:
            dados = f.read()
    return hashlib.md5(dados).hexdigest()


def _timecode(frames: int, fps_redondo: int) -> str:
    s, ff = divmod(frames, fps_redondo)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}:{ff:02d}"


def _filtros_entrada(entrada: ET.Element, clipe, parte: str, contador: list) -> None:
    """Filtros dentro da <entry>.

    Medido no melt 7.43: a posição que o filtro vê é a do ARQUIVO DE ORIGEM. Por isso todo filtro
    leva in/out no tempo da origem; os keyframes ficam relativos ao `in` do filtro (começo do clipe).
    """
    ini, fim = clipe.entrada, clipe.saida
    for tipo, valor in clipe.filtros:
        if parte == "video" and tipo == "affine":
            f = _sub(entrada, "filter", id=f"filter{contador[0]}", **{"in": ini, "out": fim})
            for k, v in [("rect", valor), ("rotation", 0), ("compositing", 0), ("distort", 0),
                         ("rotate_center", 1), ("mlt_service", "qtblend"), ("kdenlive_id", "qtblend"),
                         ("kdenlive:collapsed", 0)]:
                _prop(f, k, v)
        elif parte == "audio" and tipo == "fade_in":
            f = _sub(entrada, "filter", id=f"filter{contador[0]}", **{"in": ini, "out": ini + valor - 1})
            for k, v in [("window", 75), ("max_gain", "20dB"), ("gain", 0), ("end", 1),
                         ("mlt_service", "volume"), ("kdenlive_id", "fadein")]:
                _prop(f, k, v)
        elif parte == "audio" and tipo == "fade_out":
            f = _sub(entrada, "filter", id=f"filter{contador[0]}", **{"in": fim - valor + 1, "out": fim})
            for k, v in [("window", 75), ("max_gain", "20dB"), ("gain", 1), ("end", 0),
                         ("mlt_service", "volume"), ("kdenlive_id", "fadeout")]:
                _prop(f, k, v)
        elif parte == "audio" and tipo == "ganho":
            f = _sub(entrada, "filter", id=f"filter{contador[0]}", **{"in": ini, "out": fim})
            for k, v in [("window", 75), ("max_gain", "20dB"), ("level", valor),
                         ("mlt_service", "volume"), ("kdenlive_id", "volume")]:
                _prop(f, k, v)
        else:
            continue
        contador[0] += 1


def _filtros_internos_audio(pai: ET.Element, contador: list, com_nivel: bool = True) -> None:
    lista = [("volume", [("window", 75), ("max_gain", "20dB")]),
             ("panner", [("channel", -1), ("start", 0.5)])]
    if com_nivel:
        lista.append(("audiolevel", [("iec_scale", 0), ("dbpeak", 1)]))
    for servico, extra in lista:
        f = _sub(pai, "filter", id=f"filter{contador[0]}")
        contador[0] += 1
        for k, v in extra + [("mlt_service", servico)]:
            _prop(f, k, v)
        if servico != "audiolevel":
            _prop(f, "internal_added", 237)
        _prop(f, "disable", 1)


def salvar_kdenlive(p: Projeto, caminho: str | Path, perfil: str = "") -> Path:
    caminho = Path(caminho)
    total = max(p.duracao(), 1)
    fps_redondo = round(float(p.fps))
    doc_uuid = "{" + str(uuid.uuid4()) + "}"
    contador_filtro = [0]

    raiz = ET.Element("mlt", {"LC_NUMERIC": "C", "producer": "main_bin", "version": VERSAO_MLT, "root": ""})
    from math import gcd
    g = gcd(p.largura, p.altura)
    _sub(raiz, "profile", frame_rate_num=p.fps.numerator, frame_rate_den=p.fps.denominator,
         sample_aspect_num=1, sample_aspect_den=1, display_aspect_num=p.largura // g,
         display_aspect_den=p.altura // g, colorspace=709, progressive=1,
         description=f"{p.largura}x{p.altura} {float(p.fps):.2f} fps", width=p.largura, height=p.altura)

    # --- clipes do bin: um por arquivo ---
    arquivos = []
    for t in p.trilhas:
        for _, c in t.itens:
            if c.arquivo not in arquivos:
                arquivos.append(c.arquivo)
    ids = {a: 4 + i for i, a in enumerate(arquivos)}     # 2 = pasta Sequences, 3 = a sequência
    infos = {a: p._sonda(a) for a in arquivos}

    def chain(id_, arquivo, extra=()):
        info = infos[arquivo]
        comp = round(info["duracao"] * p.fps)
        ch = _sub(raiz, "chain", id=id_, out=comp - 1)
        caminho_abs = Path(arquivo).resolve()
        for k, v in [("length", comp), ("eof", "pause"), ("resource", caminho_abs.as_posix()),
                     ("mlt_service", "avformat-novalidate"), ("seekable", 1),
                     ("audio_index", info["audio_index"]), ("video_index", info["video_index"]),
                     ("kdenlive:clipname", ""), ("kdenlive:clip_type", 0), ("kdenlive:folderid", -1),
                     ("kdenlive:id", ids[arquivo]), ("mute_on_pause", 0),
                     ("kdenlive:file_size", caminho_abs.stat().st_size),
                     ("kdenlive:file_hash", hash_kdenlive(caminho_abs))] + list(extra):
            _prop(ch, k, v)
        return ch

    for a in arquivos:
        chain(f"bin{ids[a]}", a)

    preto = _sub(raiz, "producer", id="producer0", **{"in": 0, "out": total - 1})
    for k, v in [("length", 2147483647), ("eof", "continue"), ("resource", "black"),
                 ("aspect_ratio", 1), ("mlt_service", "color"), ("kdenlive:playlistid", "black_track"),
                 ("mlt_image_format", "rgba"), ("set.test_audio", 0)]:
        _prop(preto, k, v)

    # --- trilhas do Kdenlive: cada trilha V do projeto ganha uma trilha A com o áudio dos clipes ---
    # ordem na sequência: áudios de cima para baixo (A_n ... A1), depois vídeos (V1 ... V_n)
    video = [t for t in p.trilhas if t.tipo == "video"]
    audio_proprio = [t for t in p.trilhas if t.tipo == "audio"]
    limpo = lambda nome: nome.split(" ", 1)[-1]  # "V1 camera" -> "camera"  # noqa: E731
    trilhas_a = [(limpo(t.nome) + " (audio)", t, "audio") for t in video]
    trilhas_a += [(limpo(t.nome), t, "audio") for t in audio_proprio]
    trilhas_v = [(limpo(t.nome), t, "video") for t in video]
    ordem = list(reversed(trilhas_a)) + trilhas_v       # índice 0 = primeira depois do preto

    chains_uso: dict[tuple, str] = {}
    posicoes: dict[tuple, list] = {}                   # (trilha_original, inicio) -> [(idx, inicio)]
    tractors = []
    n_pl = 0
    for idx, (nome, trilha, parte) in enumerate(ordem):
        for a in {c.arquivo for _, c in trilha.itens}:
            chave = (a, parte)
            if chave not in chains_uso:
                id_ = f"chain{len(chains_uso)}"
                teste = [("set.test_audio", 1), ("set.test_image", 0)] if parte == "video" \
                    else [("set.test_audio", 0), ("set.test_image", 1)]
                chain(id_, a, [("xml", "was here")] + teste)
                chains_uso[chave] = id_
        pl_a = _sub(raiz, "playlist", id=f"playlist{n_pl}")
        pl_b = _sub(raiz, "playlist", id=f"playlist{n_pl + 1}")
        if parte == "audio":
            _prop(pl_a, "kdenlive:audio_track", 1)
            _prop(pl_b, "kdenlive:audio_track", 1)
        cursor = 0
        for inicio, clipe in trilha.itens:
            if inicio > cursor:
                _sub(pl_a, "blank", length=inicio - cursor)
            e = _sub(pl_a, "entry", producer=chains_uso[(clipe.arquivo, parte)],
                     **{"in": clipe.entrada, "out": clipe.saida})
            _prop(e, "kdenlive:id", ids[clipe.arquivo])
            _filtros_entrada(e, clipe, parte, contador_filtro)
            cursor = inicio + clipe.duracao
            posicoes.setdefault((id(trilha), inicio), []).append(idx)
        tr = _sub(raiz, "tractor", id=f"tractor{len(tractors)}", **{"in": 0, "out": total - 1})
        if parte == "audio":
            _prop(tr, "kdenlive:audio_track", 1)
        for k, v in [("kdenlive:trackheight", 67), ("kdenlive:timeline_active", 1),
                     ("kdenlive:collapsed", 0), ("kdenlive:track_name", nome),
                     ("kdenlive:thumbs_format", ""), ("kdenlive:audio_rec", "")]:
            _prop(tr, k, v)
        esconder = "video" if parte == "audio" else "audio"
        _sub(tr, "track", hide=esconder, producer=pl_a.get("id"))
        _sub(tr, "track", hide=esconder, producer=pl_b.get("id"))
        if parte == "audio":
            _filtros_internos_audio(tr, contador_filtro)
        tractors.append((tr.get("id"), parte))
        n_pl += 2

    # --- sequência ---
    grupos = [{"type": "AVSplit", "children": [{"data": f"{i}:{pos}", "leaf": "clip", "type": "Leaf"}
                                               for i in idxs]}
              for (tid, pos), idxs in posicoes.items() if len(idxs) == 2]
    cores = []
    for _, _, _, cor in p.marcadores:
        if cor not in cores:
            cores.append(cor)
    marcadores = [{"pos": ini, "comment": texto, "type": cores.index(cor), "duration": fim - ini}
                  for ini, fim, texto, cor in sorted(p.marcadores)]
    categorias = [{"color": c, "comment": f"Claude {i + 1}", "index": i} for i, c in enumerate(cores)] or \
                 [{"color": "#9b59b6", "comment": "Category 1", "index": 0}]

    seq = _sub(raiz, "tractor", id=f"tractor{len(tractors)}", **{"in": 0, "out": total - 1})
    n_trilhas = len(ordem)
    primeira_v = next(i for i, (_, _, parte) in enumerate(ordem) if parte == "video") + 1
    for k, v in [("kdenlive:duration", _timecode(total, fps_redondo)), ("kdenlive:maxduration", total),
                 ("kdenlive:clipname", "Sequencia 1"), ("kdenlive:description", ""),
                 ("kdenlive:uuid", doc_uuid), ("kdenlive:producer_type", 17), ("kdenlive:id", 3),
                 ("kdenlive:clip_type", 0), ("kdenlive:folderid", 2),
                 ("kdenlive:sequenceproperties.activeTrack", primeira_v),
                 ("kdenlive:sequenceproperties.audioChannels", 2),
                 ("kdenlive:sequenceproperties.audioTarget", primeira_v - 1),
                 ("kdenlive:sequenceproperties.disablepreview", 0),
                 ("kdenlive:sequenceproperties.documentuuid", doc_uuid),
                 ("kdenlive:sequenceproperties.hasAudio", 1), ("kdenlive:sequenceproperties.hasVideo", 1),
                 ("kdenlive:sequenceproperties.position", 0), ("kdenlive:sequenceproperties.scrollPos", 0),
                 ("kdenlive:sequenceproperties.tracks", n_trilhas),
                 ("kdenlive:sequenceproperties.tracksCount", n_trilhas),
                 ("kdenlive:sequenceproperties.verticalzoom", 1),
                 ("kdenlive:sequenceproperties.videoTarget", primeira_v),
                 ("kdenlive:sequenceproperties.zonein", 0), ("kdenlive:sequenceproperties.zoneout", total),
                 ("kdenlive:sequenceproperties.zoom", 8),
                 ("kdenlive:sequenceproperties.groups", json.dumps(grupos, indent=4)),
                 ("kdenlive:sequenceproperties.guides", json.dumps(marcadores, indent=4, ensure_ascii=False))]:
        _prop(seq, k, v)
    _sub(seq, "track", producer="producer0")
    for tid, _ in tractors:
        _sub(seq, "track", producer=tid)
    for i, (_, parte) in enumerate(tractors, start=1):
        t = _sub(seq, "transition", id=f"transition{i - 1}")
        if parte == "audio":
            props = [("a_track", 0), ("b_track", i), ("mlt_service", "mix"), ("kdenlive_id", "mix"),
                     ("internal_added", 237), ("always_active", 1), ("accepts_blanks", 1), ("sum", 1)]
        else:
            props = [("a_track", 0), ("b_track", i), ("compositing", 0), ("distort", 0),
                     ("rotate_center", 0), ("mlt_service", "qtblend"), ("kdenlive_id", "qtblend"),
                     ("always_active", 1), ("internal_added", 237)]
        for k, v in props:
            _prop(t, k, v)
    _filtros_internos_audio(seq, contador_filtro, com_nivel=False)

    # --- bin ---
    binp = _sub(raiz, "playlist", id="main_bin")
    for k, v in [("kdenlive:folder.-1.2", "Sequences"),
                 ("kdenlive:docproperties.activetimeline", doc_uuid),
                 ("kdenlive:docproperties.audioChannels", 2),
                 ("kdenlive:docproperties.browserurl", ""),
                 ("kdenlive:docproperties.compositing", 1),
                 ("kdenlive:docproperties.documentid", int(time.time() * 1000)),
                 ("kdenlive:docproperties.enableTimelineZone", 0),
                 ("kdenlive:docproperties.enableexternalproxy", 0),
                 ("kdenlive:docproperties.enableproxy", 0),
                 ("kdenlive:docproperties.externalproxyparams", ""),
                 ("kdenlive:docproperties.generateimageproxy", 0),
                 ("kdenlive:docproperties.generateproxy", 0),
                 ("kdenlive:docproperties.guidesCategories", json.dumps(categorias, indent=4)),
                 ("kdenlive:docproperties.kdenliveversion", VERSAO_KDENLIVE),
                 ("kdenlive:docproperties.opensequences", doc_uuid),
                 ("kdenlive:docproperties.previewextension", ""),
                 ("kdenlive:docproperties.previewparameters", ""),
                 ("kdenlive:docproperties.profile", perfil),
                 ("kdenlive:docproperties.proxyextension", ""),
                 ("kdenlive:docproperties.proxyimageminsize", 2000),
                 ("kdenlive:docproperties.proxyimagesize", 800),
                 ("kdenlive:docproperties.proxyminsize", 1000),
                 ("kdenlive:docproperties.proxyparams", ""),
                 ("kdenlive:docproperties.proxyresize", 640),
                 ("kdenlive:docproperties.seekOffset", 30000),
                 ("kdenlive:docproperties.uuid", doc_uuid),
                 ("kdenlive:docproperties.version", "1.1"),
                 ("kdenlive:expandedFolders", ""), ("kdenlive:binZoom", 5),
                 ("kdenlive:documentnotes", ""), ("xml_retain", 1)]:
        _prop(binp, k, v)
    for a in arquivos:
        comp = round(infos[a]["duracao"] * p.fps)
        _sub(binp, "entry", producer=f"bin{ids[a]}", **{"in": 0, "out": comp - 1})
    _sub(binp, "entry", producer=seq.get("id"), **{"in": 0, "out": total - 1})

    final = _sub(raiz, "tractor", id=f"tractor{len(tractors) + 1}", **{"in": 0, "out": total - 1})
    _prop(final, "kdenlive:projectTractor", 1)
    _sub(final, "track", producer=seq.get("id"), **{"in": 0, "out": total - 1})

    ET.indent(raiz, space=" ")
    caminho.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(raiz).write(caminho, encoding="utf-8", xml_declaration=True)
    return caminho
