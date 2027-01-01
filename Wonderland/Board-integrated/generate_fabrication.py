"""Génère les fichiers de fabrication JLCPCB de la carte et de la plaque.

Usage : python3 generate_fabrication.py (KiCad 7 ou plus : module pcbnew et kicad-cli).
Le remplissage des zones est celui enregistré dans le PCB : relancer le DRC avant.

Sorties, pour chaque PCB : <dossier>/gerber/ et <dossier>/production_files/ (GERBER zip),
et pour la carte BOM et CPL des composants soudés par JLCPCB.
"""
import csv
import glob
import os
import re
import shutil
import subprocess
import zipfile
from collections import defaultdict

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
LAYERS = "F.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts"
PCBS = [
    ("Wonderland.kicad_pcb", "jlcpcb", True),
    ("generated_pcbs/plate.kicad_pcb", "generated_pcbs/plate-jlcpcb", False),
]

# Références LCSC des composants qui n'ont pas de champ LCSC dans le schéma
LCSC_BY_VALUE = {
    "1N4148": "C81598",  # 1N4148W, SOD-123
    "RP2040": "C2040",
    "W25Q32JVS": "C179173",  # W25Q32JVSSIQ, SOIC-8 208 mil
}

# Soudés à la main : sockets, LED à montage inversé, pièces traversantes
HAND_SOLDERED = re.compile(r"CPG151101S11|SK6803MINI|SW_RST|THQWGD001|Conn_01x03")

# Angle à ajouter pour passer de l'empreinte KiCad à celle de JLCPCB (bases
# JLCKicadTools et JLC-Plugin-for-KiCad). À vérifier dans l'aperçu de JLCPCB.
ROTATIONS = [
    (r"^SOT-23", 180),
    (r"^SOIC-8", 270),
    (r"^VSSOP-8", 180),
    (r"^RP2040-QFN-56", 270),
]


def export_gerbers(pcb, out, name):
    gerber = os.path.join(out, "gerber")
    shutil.rmtree(gerber, ignore_errors=True)
    os.makedirs(gerber)
    os.makedirs(os.path.join(out, "production_files"), exist_ok=True)
    subprocess.run(["kicad-cli", "pcb", "export", "gerbers", "--subtract-soldermask",
                    "--layers", LAYERS, "-o", gerber + os.sep, pcb], check=True)
    subprocess.run(["kicad-cli", "pcb", "export", "drill", "--format", "excellon",
                    "--excellon-separate-th", "--excellon-units", "mm",
                    "--excellon-oval-format", "alternate", "--drill-origin", "absolute",
                    "-o", gerber + os.sep, pcb], check=True)
    for job in glob.glob(os.path.join(gerber, "*.gbrjob")):
        os.remove(job)
    archive = os.path.join(out, "production_files", "GERBER-%s.zip" % name)
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(glob.glob(os.path.join(gerber, "*"))):
            z.write(path, os.path.basename(path))


def natural(ref):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", ref)]


def export_assembly(pcb, out, name):
    board = pcbnew.LoadBoard(pcb)
    rows, groups = [], defaultdict(list)
    for fp in board.GetFootprints():
        value, ref = fp.GetValue(), fp.GetReference()
        if not fp.GetAttributes() & (pcbnew.FP_SMD | pcbnew.FP_THROUGH_HOLE):
            continue
        if fp.GetAttributes() & pcbnew.FP_EXCLUDE_FROM_BOM or HAND_SOLDERED.search(value):
            continue
        if hasattr(fp, "GetProperties"):
            lcsc = fp.GetProperties().get("LCSC", "")
        else:  # KiCad 8 et plus
            lcsc = fp.GetFieldText("LCSC") if fp.HasFieldByName("LCSC") else ""
        lcsc = lcsc or LCSC_BY_VALUE.get(value, "")
        if not lcsc:
            raise SystemExit("Référence LCSC manquante : %s (%s)" % (ref, value))
        package = str(fp.GetFPID().GetLibItemName())
        bottom = fp.GetLayer() == pcbnew.B_Cu
        angle = fp.GetOrientationDegrees()
        if bottom:
            angle = 180 - angle
        angle += next((a for pattern, a in ROTATIONS if re.search(pattern, package)), 0)
        pos = fp.GetPosition()
        rows.append([ref, value, package, "%.4f" % pcbnew.ToMM(pos.x),
                     "%.4f" % -pcbnew.ToMM(pos.y), "%g" % (round(angle, 3) % 360),
                     "bottom" if bottom else "top"])
        groups[(value, package, lcsc)].append(ref)
    folder = os.path.join(out, "production_files")
    with open(os.path.join(folder, "CPL-%s.csv" % name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Designator", "Val", "Package", "Mid X", "Mid Y", "Rotation", "Layer"])
        w.writerows(sorted(rows, key=lambda r: natural(r[0])))
    with open(os.path.join(folder, "BOM-%s.csv" % name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["Comment", "Designator", "Footprint", "LCSC"])
        for (value, package, lcsc), refs in sorted(groups.items()):
            w.writerow([value, ",".join(sorted(refs, key=natural)), package, lcsc])


for source, folder, assembled in PCBS:
    pcb, out = os.path.join(HERE, source), os.path.join(HERE, folder)
    name = os.path.splitext(os.path.basename(pcb))[0]
    export_gerbers(pcb, out, name)
    if assembled:
        export_assembly(pcb, out, name)
