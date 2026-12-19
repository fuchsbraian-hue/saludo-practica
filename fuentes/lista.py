# Lista de compras con foto – módulo de recuperación rev. F, 1 módulo, llave esférica manual.
import os, sys, html, glob, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iconos import ICON

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "img")

# (clave de foto, producto, cómo pedirlo, cantidad, búsqueda para la foto)
G = [
 ("CASA DE HIERROS", "#5b6b7a", [
  ("c4040", "Caño estructural 40x40x1,6", "Barra de 6 m. 4 patas de 1766,85 (salen 3 por barra) (hoja P-12).", "2 barras", "caño estructural 40x40x1.6"),
  ("c1", "Caño de hierro negro 1\" – ROSCADO", "El común de gas/agua. Pedir: \"cortado a 105, roscado en las dos puntas\". Boquilla en el caño de salida (P-09).", "1", "caño hierro negro 1 pulgada roscado"),
  ("pl2", "Planchuela 2\" x 1/4\"", "50,8 x 6,35. Pedazo de 500 mm o 1 m. Soporte del pulmón (P-08).", "1", "planchuela hierro 2 x 1/4"),
  ("pl1", "Planchuela 1\" x 1/4\"", "25,4 x 6,35. Pedazo de 500 mm o 1 m. Brazos de la araña (P-10).", "1", "planchuela hierro 1 x 1/4"),
  ("m16", "Varilla roscada M16 x 2 zincada", "1 metro. Que diga M16 (no 5/16). Cuelgue del cartucho (P-11).", "1", "varilla roscada m16 zincada"),
 ]),
 ("CASA DE SANITARIOS / NEUMÁTICA", "#2f6f9f", [
  ("mc1", "Media cupla para soldar 1\"", "Acero, serie 3000, rosca BSPT. Salida del pulmón.", "1", "media cupla para soldar 1 pulgada"),
  ("mc12", "Media cupla para soldar 1/2\"", "Acero, serie 3000, rosca BSPT. Entrada de aire.", "1", "media cupla para soldar 1/2 pulgada"),
  ("mc14", "Media cupla para soldar 1/4\"", "Rosca BSP. Purga (va en la tapa de abajo).", "1", "media cupla 1/4 soldar"),
  ("n1", "Niple 1\" x 50", "Hierro, rosca BSP. Pulmón → llave.", "1", "niple hierro 1 pulgada"),
  ("ll1", "Llave esférica 1\" de BRONCE", "Paso total, de palanca. NO de PVC.", "1", "llave esferica 1 pulgada bronce paso total"),
  ("co1", "Codo 1\" hembra-hembra", "Hierro o galvanizado, 90°. Va ADENTRO del caño de salida, soplando abajo (P-09).", "1", "codo galvanizado 1 pulgada hembra hembra"),
  ("cu1", "Cupla 1\" hierro o galvanizada", "Afuera de la boquilla, para enroscar la espiga (P-09).", "1", "cupla galvanizada 1 pulgada"),
  ("es1", "Espiga 1\" de bronce, rosca macho", "Para manguera de 25 mm. Una en la llave del pulmón y otra en la cupla de la boquilla.", "2", "espiga bronce 1 pulgada rosca macho"),
  ("man1", "Manguera de aire 1\" (25 mm)", "10 bar o más. Llave → boquilla (medir en obra).", "1 m", "manguera aire comprimido 1 pulgada"),
  ("ab1", "Abrazadera sinfín para manguera 1\"", "Acero inoxidable o zincada, rango 25–40 mm.", "4", "abrazadera sinfin manguera 1 pulgada"),
  ("n14", "Niple 1/4\"", "Bronce o hierro. Purga.", "1", "niple 1/4 bronce"),
  ("ll14", "Llave esférica 1/4\" de bronce", "Mini llave hembra-hembra. Purga de abajo.", "1", "mini llave esferica 1/4 bronce"),
  ("fr", "Filtro-regulador 1/2\" con manómetro", "Con trampa de agua. Entrada de aire del compresor.", "1", "filtro regulador aire 1/2 manometro"),
  ("n12", "Niple 1/2\"", "Hierro, rosca BSP. Entrada de aire.", "2", "niple hierro 1/2 pulgada"),
  ("ar12", "Acople rápido 1/2\"", "Según cómo llegue la línea del compresor.", "1", "acople rapido aire comprimido 1/2"),
  ("tef", "Cinta teflón", "Para todas las roscas.", "2", "cinta teflon"),
  ("sr", "Sellador de roscas", "Tipo traba / sellador anaeróbico para roscas.", "1", "sellador de roscas anaerobico"),
 ]),
 ("BULONERÍA", "#7a5b2f", [
  ("b825", "Bulón M8 x 25 + tuerca + arandela ancha Ø24", "Colgar el pulmón del fondo.", "2 juegos", "bulon m8 x 25 tuerca arandela"),
  ("b870", "Bulón M8 x 70 + tuerca + 2 arandelas", "Patas de adelante al marco del túnel. Verificar el largo en obra.", "4 juegos", "bulon m8 x 70"),
  ("t12", "Tuerca M12", "4 se sueldan a los pies y 4 son contratuercas.", "8", "tuerca hexagonal m12"),
  ("b1260", "Bulón M12 x 60", "Pies regulables.", "4", "bulon m12 x 60"),
  ("a16", "Arandela plana M16 (DIN 125)", "Cuelgue del cartucho.", "1", "arandela plana m16"),
  ("tu16", "Tuerca de unión (acople) M16 – 48 mm", "Hexagonal, 24 entre caras, rosca de punta a punta. Se le suelda arriba una tapita de chapa 1/8\" de 30 x 30 (recorte del láser): queda ciega. Reemplaza al buje torneado (P-10).", "1", None),
  ("ma16", "Tuerca mariposa M16 de acero", "Aprieta el cartucho A MANO (P-11). Reemplaza a la perilla.", "1", None),
 ]),
 ("PROVEEDOR DE FILTROS INDUSTRIALES", "#8a3b3b", [
  ("@cartucho", "Cartucho filtrante", "Ø325 x 600. Boca Ø215 interior ARRIBA con junta de goma o PU. Fondo cerrado con agujero central Ø17–20. Medio: poliéster para polvo (mejor PTFE). Hoja P-11.", "1", None),
 ]),
 ("CASA DE GOMAS", "#333333", [
  ("ag60", "Arandela de goma Ø60 x 5, agujero Ø17", "Va entre la mariposa y el fondo del cartucho.", "1", "arandela de goma"),
  ("tg30", "Taco de goma Ø30 x 6", "Debajo de cada pie.", "4", "taco de goma"),
  ("bur", "Burlete goma esponja autoadhesivo", "4 x 20 mm aprox. Contra el marco del túnel.", "3 m", "burlete goma esponja autoadhesivo"),
 ]),
 ("VENTILACIÓN / FERRETERÍA INDUSTRIAL", "#5a4a8a", [
  ("duc", "Manguera flexible Ø200 interior", "Del caño de salida Ø195 del módulo al caño Ø195 de la turbina (agarra 60 en cada punta). Medir en obra.", "0,5–1 m", "ducto flexible aluminio"),
  ("ab180", "Abrazadera para Ø200", "Una en cada punta de la manguera. O fleje sinfín cortado a medida.", "2", "abrazadera sin fin gran diametro"),
 ]),
 ("FERRETERÍA Y CONSUMIBLES", "#6b6b2f", [
  ("mig", "Alambre MIG 0,8 – 1 kg", "Macizo ER70S-6 si soldás CON gas; tubular si soldás SIN gas.", "1", "alambre mig 0.8 1 kg"),
  ("sika", "Sikaflex 221 (sellador poliuretano)", "Cartucho 300 ml. Uniones de chapa por adentro.", "2", "sikaflex 221"),
  ("copa", "Mechas copa Ø30, Ø18 y Ø34", "O una mecha escalonada. Ø30 y Ø18: caño del pulmón. Ø34: boquilla en el caño Ø195 (P-05).", "1 + 1 + 1", "mecha copa bimetalica"),
  ("disc", "Discos de corte y discos flap", "115 mm.", "varios", "disco de corte 115 metal"),
  ("fib", "Fibra indeleble", "Marcar \"AFUERA\" y las líneas del caño.", "1", "marcador indeleble"),
  ("anti", "Antióxido / pintura", "Opcional.", "–", "antioxido convertidor"),
 ]),
 ("ELÉCTRICO", "#2f7a6b", [
  ("gm", "Cable, llave o guardamotor para la turbina", "Según la potencia de la turbina usada.", "–", "guardamotor"),
 ]),
]


def svg_buje():
    return """<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><defs><pattern id="h" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="4" stroke="#444" stroke-width="0.8"/></pattern></defs>
<path d="M28 10 H72 V88 L69 91 H58 V35 L50 28 L42 35 V91 H31 L28 88 Z" fill="url(#h)" stroke="#000" stroke-width="1.2"/>
<line x1="50" y1="4" x2="50" y2="96" stroke="#000" stroke-width="0.4" stroke-dasharray="6 2 1 2"/>
<text x="50" y="99" font-size="7" text-anchor="middle" font-family="Arial">M16 ciega</text>
<text x="50" y="8" font-size="6.5" text-anchor="middle" font-family="Arial">Ø32 x 45</text></svg>"""


def svg_perilla():
    return """<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
<rect x="18" y="30" width="64" height="22" rx="4" fill="#3a3a3a" stroke="#000"/>
<rect x="38" y="52" width="24" height="16" fill="#b7c3cf" stroke="#000"/>
<line x1="50" y1="20" x2="50" y2="90" stroke="#000" stroke-width="0.4" stroke-dasharray="6 2 1 2"/>
<text x="50" y="24" font-size="7" text-anchor="middle" font-family="Arial">Ø60</text>
<text x="50" y="82" font-size="7" text-anchor="middle" font-family="Arial">rosca M16 hembra</text></svg>"""


def svg_cartucho():
    pl = "".join(f'<line x1="{x}" y1="14" x2="{x}" y2="88" stroke="#b59b5a" stroke-width="0.7"/>' for x in range(22, 80, 4) if not 37 < x < 63)
    return f"""<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
<rect x="20" y="12" width="60" height="78" fill="#f3efe0" stroke="#000"/>{pl}
<rect x="36" y="12" width="28" height="74" fill="#fff" stroke="#888" stroke-width="0.5"/>
<rect x="20" y="88" width="60" height="3" fill="#888"/><rect x="34" y="9" width="32" height="3" fill="#333"/>
<text x="50" y="7" font-size="6.5" text-anchor="middle" font-family="Arial">boca Ø215 arriba</text>
<text x="50" y="99" font-size="6.5" text-anchor="middle" font-family="Arial">Ø325 x 600</text></svg>"""


DRAW = {"@buje": svg_buje, "@perilla": svg_perilla, "@cartucho": svg_cartucho}


def img_html(key):
    if key in DRAW:
        return DRAW[key]()
    if key in ICON:
        return ICON[key]()
    f = sorted(glob.glob(os.path.join(IMG, key + ".*")))
    if f:
        return f'<img src="file://{f[0]}">'
    return '<div class="nofoto">sin foto</div>'


def build(out):
    h = ["<!DOCTYPE html><html><head><meta charset='utf-8'><style>",
         "body{font-family:Arial,Helvetica,sans-serif;margin:0;color:#111}",
         ".sec.np{page-break-before:always}.sec{margin-bottom:5mm}",
         ".band{color:#fff;padding:3mm 4mm;font-size:15pt;font-weight:bold;border-radius:2mm;margin-bottom:3mm}",
         ".band small{font-weight:normal;font-size:9pt;opacity:.9;display:block}",
         ".it{display:flex;align-items:center;border:0.3mm solid #ccc;border-radius:2mm;margin-bottom:2.5mm;padding:1.5mm;page-break-inside:avoid}",
         ".ck{width:7mm;height:7mm;border:0.5mm solid #333;border-radius:1mm;margin-right:3mm;flex:none}",
         ".ph{width:25mm;height:25mm;flex:none;display:flex;align-items:center;justify-content:center;background:#fafafa;border:0.2mm solid #e3e3e3;margin-right:4mm;overflow:hidden}",
         ".ph img{max-width:100%;max-height:100%}.ph svg{width:100%;height:100%}",
         ".nofoto{color:#aaa;font-size:8pt}",
         ".tx{flex:1}.nm{font-size:12pt;font-weight:bold;margin-bottom:1mm}.sp{font-size:9.5pt;color:#333;line-height:1.3}",
         ".q{flex:none;width:24mm;text-align:center;font-size:13pt;font-weight:bold}.q small{display:block;font-size:7pt;color:#777;font-weight:normal}",
         ".top{font-size:9pt;color:#555;margin-bottom:4mm}",
         "</style></head><body>"]
    for i, (store, col, items) in enumerate(G):
        np = " np" if store.split()[0] in ("BULONERÍA", "PROVEEDOR", "FERRETERÍA") or store.startswith("CASA DE SANITARIOS") else ""
        h.append(f"<div class='sec{np}'>")
        if i == 0:
            h.append("<div class='top'><b style='font-size:14pt;color:#111'>LISTA DE COMPRAS – Módulo de recuperación rev. F</b><br>"
                     "1 módulo, 1 cartucho, llave esférica manual. Sin chapa ni los caños que ya hay (Ø89 x 3,5 del pulmón y Ø195 x 1,5 de la salida). Las hojas P-xx son de Modulo_Recuperacion_Planos_por_pieza.pdf. Los dibujos son ilustrativos: lo que vale es la medida escrita.</div>")
        h.append(f"<div class='band' style='background:{col}'>{html.escape(store)}<small>{len(items)} producto{"s" if len(items) > 1 else ""}</small></div>")
        for key, name, spec, qty, _q in items:
            h.append(f"<div class='it'><div class='ck'></div><div class='ph'>{img_html(key)}</div>"
                     f"<div class='tx'><div class='nm'>{html.escape(name)}</div><div class='sp'>{html.escape(spec)}</div></div>"
                     f"<div class='q'><small>CANTIDAD</small>{html.escape(qty)}</div></div>")
        h.append("</div>")
    h.append("</body></html>")
    hp = os.path.join(HERE, "lista.html")
    open(hp, "w", encoding="utf-8").write("\n".join(h))
    subprocess.run(["node", os.path.join(HERE, "render_a4.js"), hp, out], check=True)
    print("ok", out)


if __name__ == "__main__":
    build(os.path.abspath(sys.argv[1]))
