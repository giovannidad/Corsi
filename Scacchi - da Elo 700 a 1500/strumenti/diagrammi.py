#!/usr/bin/env python3
"""Diagrammi e controlli per il corso di scacchi (richiede python-chess, python-pptx, Stockfish, Chrome).

    python3 diagrammi.py md SORGENTE OUT.md    sostituisce le righe @@D con diagrammi SVG, controllandole
    python3 diagrammi.py slide FILE.json OUT   genera il deck, con le slide di tipo "diagramma"

Riga di diagramma:  @@D FEN | didascalia | frecce (e2e4,g1f3) | controlli separati da ;
Controlli (notazione italiana R D T A C):
    matto:Dh7#        la mossa è legale e dà matto
    migliore:Cc7+     Stockfish la considera la mossa migliore
    linea:e4 e5 Cf3   la sequenza è legale dalla posizione
    stallo / scacco_matto   stato della posizione
"""
import hashlib, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

import chess, chess.engine, chess.svg

SKILL = Path.home() / ".claude/skills/corso/scripts"
COLORI = {"square light": "#F0EEDF", "square dark": "#93A891", "coord": "#17261F", "margin": "#FFFFFF",
          "arrow green": "#7D5F17cc"}
IT = str.maketrans("KQRBN", "RDTAC")
EN = str.maketrans("RDTAC", "KQRBN")
_motore = None
errori = []


def motore():
    global _motore
    if _motore is None:
        _motore = chess.engine.SimpleEngine.popen_uci(shutil.which("stockfish"))
    return _motore


def frecce(testo):
    return [(chess.parse_square(a[:2]), chess.parse_square(a[2:4]))
            for a in testo.replace(" ", "").split(",") if a]


def svg(fen, f="", size=300):
    return chess.svg.board(chess.Board(fen), arrows=frecce(f), size=size, colors=COLORI, coordinates=True)


def controlla(dove, fen, controlli):
    b = chess.Board(fen)
    # una posizione di studio deve essere legale
    if not b.is_valid():
        errori.append(f"{dove}: posizione non valida {b.status()!r} {fen}")
        return
    for c in [c.strip() for c in controlli.split(";") if c.strip()]:
        tipo, _, val = c.partition(":")
        try:
            if tipo == "matto":
                x = b.copy(); x.push_san(val.translate(EN))
                if not x.is_checkmate():
                    errori.append(f"{dove}: {val} non dà matto")
            elif tipo == "linea":
                x = b.copy()
                for m in val.split():
                    x.push_san(m.translate(EN))
            elif tipo == "stallo":
                if not b.is_stalemate():
                    errori.append(f"{dove}: non è stallo")
            elif tipo == "scacco_matto":
                if not b.is_checkmate():
                    errori.append(f"{dove}: non è matto")
            elif tipo == "migliore":
                mossa = b.parse_san(val.translate(EN))
                info = motore().analyse(b, chess.engine.Limit(depth=18), multipv=3)
                righe = [(b.san(i["pv"][0]).translate(IT), str(i["score"].pov(b.turn))) for i in info]
                if info[0]["pv"][0] != mossa:
                    errori.append(f"{dove}: {val} non è la migliore. Stockfish: {righe}  {fen}")
                else:
                    print(f"  ok {dove} {val}: {righe}")
            else:
                errori.append(f"{dove}: controllo sconosciuto {tipo}")
        except ValueError as e:
            errori.append(f"{dove}: {c} -> {e}  {fen}")


def md(sorgente, file):
    file = Path(file)
    cartella = file.parent / "diagrammi"
    cartella.mkdir(exist_ok=True)
    out, n = [], 0
    for riga in Path(sorgente).read_text(encoding="utf-8").split("\n"):
        if not riga.startswith("@@D "):
            out.append(riga)
            continue
        campi = [c.strip() for c in riga[4:].split("|")] + ["", "", ""]
        fen, dida, fr, ctr = campi[:4]
        n += 1
        controlla(f"{file.name} diagramma {n}", fen, ctr)
        nome = hashlib.sha1((fen + fr).encode()).hexdigest()[:10] + ".svg"
        (cartella / nome).write_text(svg(fen, fr), encoding="utf-8")
        turno = "Tocca al Bianco" if chess.Board(fen).turn else "Tocca al Nero"
        out += [f"![{dida or turno}](diagrammi/{nome})", "", "*" + f"{turno}. {dida}".strip() + "*"]
    file.write_text("\n".join(out), encoding="utf-8")
    print(f"{file.name}: {n} diagrammi")


def png(fen, fr, dest):
    from diagrammi import trova_chrome  # noqa
    with tempfile.TemporaryDirectory() as t:
        h = Path(t) / "d.html"
        h.write_text("<body style='margin:0'>" + svg(fen, fr, 800), encoding="utf-8")
        subprocess.run([trova_chrome(), "--headless=new", "--disable-gpu", f"--user-data-dir={t}/p",
                        "--window-size=800,800", "--hide-scrollbars", f"--screenshot={dest}", h.as_uri()],
                       capture_output=True, timeout=120)


def trova_chrome():
    return "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def slide(spec_file, uscita):
    sys.path.insert(0, str(SKILL))
    import crea_slide as cs
    from pptx.util import Inches

    class Deck(cs.Deck):
        def diagramma(self, d):
            s = self.nuova()
            self.titolo(s, d["titolo"])
            controlla(f"slide {self.n}", d["fen"], d.get("controlli", ""))
            with tempfile.TemporaryDirectory() as t:
                img = f"{t}/d.png"
                png(d["fen"], d.get("frecce", ""), img)
                s.shapes.add_picture(img, cs.MX, Inches(1.95), Inches(4.75), Inches(4.75))
            turno = "Tocca al Bianco" if chess.Board(d["fen"]).turn else "Tocca al Nero"
            x, w = cs.MX + Inches(5.3), cs.LARGH - Inches(5.3)
            self.testo(s, x, Inches(2.0), w, Inches(0.5), turno, size=20, bold=True, colore=self.c["accento"])
            for p in d["punti"]:
                cs.controlla(self.n, "punto", p, "punto")
            self.elenco(s, x, Inches(2.75), w, Inches(3.9), d["punti"], size=22)
            self.piede(s)
            return s

    spec = json.loads(Path(spec_file).read_text(encoding="utf-8"))
    deck = Deck(spec)
    deck.costruisci(uscita)
    print(f"Creato {uscita}: {deck.n} slide")
    for a in cs.avvisi:
        print("AVVISO", a)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent))
    sys.dont_write_bytecode = True
    try:
        if sys.argv[1] == "md":
            md(sys.argv[2], sys.argv[3])
        else:
            slide(sys.argv[2], sys.argv[3])
    finally:
        if _motore:
            _motore.quit()
        for e in errori:
            print("ERRORE", e)
