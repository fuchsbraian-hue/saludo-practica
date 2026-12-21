# Dibujos simples de cada producto (SVG 100x100), en lugar de fotos.
S = 'stroke="#222" stroke-width="1.2" stroke-linejoin="round"'
ST = 'stroke="#222" stroke-width="0.6"'
M, M2, M3 = "#c9d1d9", "#9aa6b2", "#e8edf2"     # metal claro / oscuro / brillo
BR, BR2 = "#d9b25a", "#b8902f"                   # bronce
GO = "#3a3a3a"                                   # goma


def svg(body, label=None):
    t = f'<text x="50" y="97" font-size="8" text-anchor="middle" font-family="Arial" fill="#333">{label}</text>' if label else ""
    return f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">{body}{t}</svg>'


def tubo_cuadrado(lbl="40x40"):
    return svg(f'<polygon points="10,55 70,25 90,35 30,65" fill="{M3}" {S}/>'
               f'<polygon points="10,55 30,65 30,85 10,75" fill="{M2}" {S}/>'
               f'<polygon points="30,65 90,35 90,55 30,85" fill="{M}" {S}/>'
               f'<polygon points="14,59 26,65 26,81 14,75" fill="#fff" {ST}/>', lbl)


def tubo_redondo(lbl, rosca=False, cort=False):
    r = ""
    if rosca:
        r = "".join(f'<line x1="{x}" y1="38" x2="{x+2}" y2="62" {ST}/>' for x in range(64, 82, 3))
        r += "".join(f'<line x1="{x}" y1="38" x2="{x+2}" y2="62" {ST}/>' for x in range(14, 30, 3))
    return svg(f'<rect x="12" y="38" width="72" height="24" fill="{M}" {S}/>'
               f'<rect x="12" y="41" width="72" height="5" fill="{M3}" stroke="none"/>'
               f'<ellipse cx="84" cy="50" rx="6" ry="12" fill="{M2}" {S}/><ellipse cx="84" cy="50" rx="3.5" ry="8" fill="#fff" {ST}/>{r}', lbl)


def planchuela(lbl):
    return svg(f'<polygon points="8,60 70,30 92,38 30,68" fill="{M3}" {S}/>'
               f'<polygon points="8,60 30,68 30,74 8,66" fill="{M2}" {S}/>'
               f'<polygon points="30,68 92,38 92,44 30,74" fill="{M}" {S}/>', lbl)


def redondo(lbl):
    return svg(f'<rect x="20" y="36" width="56" height="28" fill="{M}" {S}/>'
               f'<rect x="20" y="40" width="56" height="6" fill="{M3}" stroke="none"/>'
               f'<ellipse cx="76" cy="50" rx="7" ry="14" fill="{M2}" {S}/>', lbl)


def varilla(lbl="M16"):
    th = "".join(f'<line x1="{x}" y1="43" x2="{x+3}" y2="57" {ST}/>' for x in range(10, 88, 3))
    return svg(f'<rect x="8" y="43" width="82" height="14" fill="{M}" {S}/>{th}', lbl)


def media_cupla(lbl):
    return svg(f'<path d="M30 35 H70 V72 H30 Z" fill="{M}" {S}/>'
               f'<ellipse cx="50" cy="35" rx="20" ry="7" fill="{M3}" {S}/><ellipse cx="50" cy="35" rx="12" ry="4" fill="#fff" {ST}/>'
               + "".join(f'<line x1="38" y1="{y}" x2="62" y2="{y}" stroke="#888" stroke-width="0.5"/>' for y in range(44, 66, 4)), lbl)


def niple(lbl, col=M):
    th = "".join(f'<line x1="{x}" y1="38" x2="{x+2}" y2="62" {ST}/>' for x in list(range(22, 38, 3)) + list(range(62, 78, 3)))
    return svg(f'<rect x="20" y="38" width="60" height="24" fill="{col}" {S}/>{th}'
               f'<polygon points="40,36 60,36 62,40 62,60 60,64 40,64 38,60 38,40" fill="{M2 if col == M else BR2}" {S}/>', lbl)


def llave_esferica(lbl):
    return svg(f'<rect x="12" y="44" width="16" height="22" fill="{BR}" {S}/><rect x="72" y="44" width="16" height="22" fill="{BR}" {S}/>'
               f'<rect x="26" y="40" width="48" height="30" rx="6" fill="{BR}" {S}/>'
               f'<rect x="46" y="30" width="8" height="10" fill="{BR2}" {S}/>'
               f'<rect x="20" y="22" width="62" height="9" rx="3" fill="#d0312d" {S}/>', lbl)


def codo(lbl):
    return svg(f'<path d="M14 36 H58 Q70 36 70 48 V88 H46 V60 H14 Z" fill="{M}" {S}/>'
               f'<rect x="12" y="34" width="10" height="28" fill="{M2}" {S}/><rect x="44" y="80" width="28" height="10" fill="{M2}" {S}/>', lbl)


def espiga(lbl):
    barb = "".join(f'<polygon points="{x},40 {x+10},44 {x+10},56 {x},60" fill="{BR}" {S}/>' for x in (54, 66, 78))
    return svg(f'<rect x="10" y="40" width="24" height="20" fill="{BR}" {S}/>'
               + "".join(f'<line x1="{x}" y1="40" x2="{x+2}" y2="60" {ST}/>' for x in range(12, 32, 3)) +
               f'<polygon points="34,36 50,36 52,40 52,60 50,64 34,64 32,60 32,40" fill="{BR2}" {S}/>{barb}', lbl)


def manguera(lbl):
    return svg(f'<path d="M15 70 C15 20, 85 20, 85 55" fill="none" stroke="#222" stroke-width="16" stroke-linecap="round"/>'
               f'<path d="M15 70 C15 20, 85 20, 85 55" fill="none" stroke="#2c2c2c" stroke-width="13" stroke-linecap="round"/>'
               f'<ellipse cx="85" cy="58" rx="7.5" ry="3.5" fill="#666" {S}/><ellipse cx="85" cy="58" rx="4" ry="1.8" fill="#fff"/>', lbl)


def abrazadera(lbl, grande=False):
    r = 30 if grande else 24
    return svg(f'<circle cx="50" cy="50" r="{r}" fill="none" stroke="#222" stroke-width="9"/>'
               f'<circle cx="50" cy="50" r="{r}" fill="none" stroke="{M}" stroke-width="7"/>'
               + "".join(f'<line x1="{50-r+1}" y1="{y}" x2="{50-r+5}" y2="{y}" {ST}/>' for y in range(40, 62, 3)) +
               f'<rect x="{50+r-6}" y="38" width="14" height="24" rx="2" fill="{M2}" {S}/>'
               f'<circle cx="{50+r+1}" cy="50" r="4" fill="{M3}" {S}/><line x1="{50+r-2}" y1="50" x2="{50+r+4}" y2="50" {S}/>', lbl)


def filtro_regulador(lbl):
    return svg(f'<rect x="18" y="12" width="64" height="20" rx="3" fill="{M2}" {S}/>'
               f'<circle cx="50" cy="8" r="7" fill="#fff" {S}/><line x1="50" y1="8" x2="54" y2="4" {S}/>'
               f'<rect x="8" y="17" width="10" height="10" fill="{M}" {S}/><rect x="82" y="17" width="10" height="10" fill="{M}" {S}/>'
               f'<path d="M30 32 H70 L66 76 Q50 84 34 76 Z" fill="#cfe3f3" {S}/>'
               f'<rect x="38" y="44" width="24" height="24" fill="#e9f2fa" {ST}/>'
               f'<rect x="46" y="80" width="8" height="8" fill="{M2}" {S}/>', lbl)


def acople(lbl):
    return svg(f'<rect x="10" y="40" width="20" height="20" fill="{M}" {S}/>'
               + "".join(f'<line x1="{x}" y1="40" x2="{x+2}" y2="60" {ST}/>' for x in range(12, 30, 3)) +
               f'<rect x="30" y="34" width="34" height="32" rx="4" fill="{BR}" {S}/>'
               f'<rect x="38" y="30" width="18" height="40" rx="2" fill="{BR2}" {S}/>'
               f'<rect x="64" y="42" width="24" height="16" fill="{M}" {S}/>', lbl)


def teflon(lbl):
    return svg(f'<ellipse cx="50" cy="55" rx="32" ry="11" fill="#e9e9e9" {S}/>'
               f'<rect x="18" y="40" width="64" height="15" fill="#f6f6f6" stroke="none"/>'
               f'<line x1="18" y1="40" x2="18" y2="55" {S}/><line x1="82" y1="40" x2="82" y2="55" {S}/>'
               f'<ellipse cx="50" cy="40" rx="32" ry="11" fill="#fff" {S}/><ellipse cx="50" cy="40" rx="14" ry="5" fill="#ddd" {ST}/>', lbl)


def pomo(lbl, col="#d63b3b"):
    return svg(f'<path d="M38 30 H62 V82 Q50 88 38 82 Z" fill="{col}" {S}/>'
               f'<polygon points="44,30 56,30 52,12 48,12" fill="#eee" {S}/>'
               f'<rect x="41" y="48" width="18" height="18" fill="#fff" {ST}/>', lbl)


def bulon(lbl, tuerca=True):
    th = "".join(f'<line x1="{x}" y1="44" x2="{x+3}" y2="56" {ST}/>' for x in range(36, 84, 3))
    b = (f'<polygon points="12,34 24,34 28,40 28,60 24,66 12,66 8,60 8,40" fill="{M2}" {S}/>'
         f'<rect x="28" y="44" width="58" height="12" fill="{M}" {S}/>{th}')
    if tuerca:
        b += f'<polygon points="62,36 74,36 78,42 78,58 74,64 62,64 58,58 58,42" fill="{M2}" {S}/>'
        b += f'<rect x="52" y="32" width="5" height="36" fill="{M3}" {S}/>'
    return svg(b, lbl)


def tuerca(lbl):
    return svg(f'<polygon points="30,22 70,22 90,50 70,78 30,78 10,50" fill="{M2}" {S}/>'
               f'<circle cx="50" cy="50" r="16" fill="#fff" {S}/>'
               f'<circle cx="50" cy="50" r="13" fill="none" stroke="#888" stroke-width="0.6" stroke-dasharray="2 1.5"/>', lbl)


def arandela(lbl, col=M, dentro=14):
    return svg(f'<circle cx="50" cy="50" r="34" fill="{col}" {S}/><circle cx="50" cy="50" r="{dentro}" fill="#fff" {S}/>', lbl)


def taco(lbl):
    return svg(f'<ellipse cx="50" cy="62" rx="30" ry="10" fill="#222" {S}/>'
               f'<rect x="20" y="46" width="60" height="16" fill="{GO}" stroke="none"/>'
               f'<line x1="20" y1="46" x2="20" y2="62" {S}/><line x1="80" y1="46" x2="80" y2="62" {S}/>'
               f'<ellipse cx="50" cy="46" rx="30" ry="10" fill="#555" {S}/>', lbl)


def burlete(lbl):
    return svg(f'<circle cx="50" cy="48" r="32" fill="{GO}" {S}/><circle cx="50" cy="48" r="16" fill="#fff" {S}/>'
               f'<circle cx="50" cy="48" r="24" fill="none" stroke="#777" stroke-width="0.6"/>'
               f'<path d="M50 80 H90 V72 H50" fill="{GO}" {S}/><rect x="50" y="80" width="40" height="2.5" fill="#e8e0b8" {ST}/>', lbl)


def ducto(lbl):
    rings = "".join(f'<ellipse cx="{x}" cy="50" rx="7" ry="26" fill="none" stroke="#888" stroke-width="1"/>' for x in range(22, 80, 6))
    return svg(f'<rect x="16" y="24" width="64" height="52" fill="#d8dde2" stroke="none"/>{rings}'
               f'<line x1="16" y1="24" x2="80" y2="24" {S}/><line x1="16" y1="76" x2="80" y2="76" {S}/>'
               f'<ellipse cx="80" cy="50" rx="9" ry="26" fill="#b5bcc3" {S}/><ellipse cx="80" cy="50" rx="6" ry="21" fill="#fff" {ST}/>', lbl)


def rollo_alambre(lbl):
    return svg(f'<circle cx="50" cy="48" r="36" fill="#555" {S}/><circle cx="50" cy="48" r="30" fill="#b87333" {ST}/>'
               + "".join(f'<circle cx="50" cy="48" r="{r}" fill="none" stroke="#8f5a28" stroke-width="0.5"/>' for r in range(15, 30, 3)) +
               f'<circle cx="50" cy="48" r="13" fill="#555" {S}/><circle cx="50" cy="48" r="6" fill="#fff" {S}/>', lbl)


def cartucho_pistola(lbl):
    return svg(f'<rect x="14" y="38" width="60" height="24" rx="3" fill="#f2f2f2" {S}/>'
               f'<rect x="28" y="38" width="30" height="24" fill="#d8262d" stroke="none"/>'
               f'<text x="43" y="53" font-size="7" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="bold">PU</text>'
               f'<polygon points="74,44 92,48 92,52 74,56" fill="#eee" {S}/><rect x="10" y="40" width="4" height="20" fill="#ccc" {S}/>', lbl)


def mecha_copa(lbl):
    teeth = "".join(f'<polygon points="{x},72 {x+3},78 {x+6},72" fill="{M2}" {ST}/>' for x in range(26, 72, 6))
    return svg(f'<rect x="47" y="8" width="6" height="22" fill="{M2}" {S}/>'
               f'<rect x="26" y="30" width="48" height="42" fill="{M}" {S}/>'
               f'<rect x="26" y="30" width="48" height="5" fill="{M2}" {S}/><rect x="34" y="44" width="14" height="10" rx="2" fill="#fff" {ST}/>{teeth}', lbl)


def disco(lbl):
    return svg(f'<circle cx="50" cy="48" r="36" fill="#3b3b3b" {S}/><circle cx="50" cy="48" r="30" fill="none" stroke="#666" stroke-width="0.6"/>'
               f'<circle cx="50" cy="48" r="16" fill="#1f4fa0" {ST}/><circle cx="50" cy="48" r="6" fill="#fff" {S}/>', lbl)


def fibra(lbl):
    return svg(f'<polygon points="10,60 66,28 74,40 18,72" fill="#222" {S}/>'
               f'<polygon points="66,28 80,20 88,32 74,40" fill="#444" {S}/>'
               f'<polygon points="10,60 18,72 8,74" fill="#111" {S}/><rect x="30" y="44" width="22" height="6" transform="rotate(-30 41 47)" fill="#fff"/>', lbl)


def lata(lbl):
    return svg(f'<rect x="26" y="26" width="48" height="56" fill="#b23a2a" {S}/>'
               f'<ellipse cx="50" cy="26" rx="24" ry="6" fill="{M}" {S}/><ellipse cx="50" cy="82" rx="24" ry="6" fill="#8e2e21" {S}/>'
               f'<rect x="30" y="44" width="40" height="18" fill="#fff" {ST}/>', lbl)


def guardamotor(lbl):
    return svg(f'<rect x="28" y="12" width="44" height="76" rx="3" fill="#e8e8e8" {S}/>'
               f'<rect x="36" y="34" width="28" height="22" rx="2" fill="#2a2a2a" {S}/>'
               f'<circle cx="50" cy="45" r="7" fill="#d0312d" {S}/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{M2}" {ST}/>' for x in (38, 50, 62) for y in (20, 80)), lbl)


def tuerca_larga(lbl):
    return svg(f'<rect x="38" y="20" width="24" height="64" fill="{M2}" {S}/>'
               f'<line x1="44" y1="20" x2="44" y2="84" {ST}/><line x1="56" y1="20" x2="56" y2="84" {ST}/>'
               f'<rect x="33" y="14" width="34" height="6" fill="{M}" {S}/>', lbl)


def mariposa(lbl):
    return svg(f'<path d="M40 56 L14 26 Q8 20 16 18 L42 44 Z" fill="{M}" {S}/>'
               f'<path d="M60 56 L86 26 Q92 20 84 18 L58 44 Z" fill="{M}" {S}/>'
               f'<rect x="38" y="42" width="24" height="30" rx="4" fill="{M2}" {S}/>'
               f'<ellipse cx="50" cy="72" rx="12" ry="4" fill="#fff" {S}/>', lbl)


ICON = {
    "tu16": lambda: tuerca_larga("1/2\" W + tapa"),
    "ma16": lambda: mariposa("1/2\" W"),
    "c4040": lambda: tubo_cuadrado("40 x 40 x 1,6"),
    "c3": lambda: tubo_redondo("3\" – pared 4+"),
    "c1": lambda: tubo_redondo("1\" roscado", rosca=True),
    "pl2": lambda: planchuela("2\" x 1/4\""),
    "pl1": lambda: planchuela("1\" x 1/4\""),
    "red32": lambda: redondo("Ø32"),
    "m16": lambda: varilla("1/2\" W"),
    "mc1": lambda: media_cupla("1\""),
    "mc12": lambda: media_cupla("1/2\""),
    "mc14": lambda: media_cupla("1/4\""),
    "n1": lambda: niple("1\" x 50"),
    "ll1": lambda: llave_esferica("1\" bronce"),
    "co1": lambda: codo("1\" H-H"),
    "cu1": lambda: media_cupla("cupla 1\""),
    "es1": lambda: espiga("1\" bronce"),
    "man1": lambda: manguera("1\" – 10 bar"),
    "ab1": lambda: abrazadera("sinfín 1\""),
    "n14": lambda: niple("1/4\"", BR),
    "ll14": lambda: llave_esferica("1/4\" bronce"),
    "fr": lambda: filtro_regulador("1/2\""),
    "n12": lambda: niple("1/2\""),
    "ar12": lambda: acople("1/2\""),
    "tef": lambda: teflon("teflón"),
    "sr": lambda: pomo("sellador"),
    "b825": lambda: bulon("M8 x 25"),
    "b870": lambda: bulon("M8 x 70"),
    "t12": lambda: tuerca("M12"),
    "b1260": lambda: bulon("M12 x 60", tuerca=False),
    "a16": lambda: arandela("1/2\""),
    "bt": lambda: bulon("M8 / M10"),
    "ag60": lambda: arandela("Ø60 x 5", GO, 10),
    "tg30": lambda: taco("Ø30 x 6"),
    "bur": lambda: burlete("autoadhesivo"),
    "duc": lambda: ducto("Ø180"),
    "ab180": lambda: abrazadera("Ø180–200", grande=True),
    "mig": lambda: rollo_alambre("0,8 – 1 kg"),
    "sika": lambda: cartucho_pistola("Sikaflex 221"),
    "copa": lambda: mecha_copa("Ø30 / Ø18"),
    "disc": lambda: disco("115 mm"),
    "fib": lambda: fibra("indeleble"),
    "anti": lambda: lata("antióxido"),
    "gm": lambda: guardamotor("guardamotor"),
}
