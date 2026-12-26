# Planos por pieza del módulo de recuperación rev. F – una hoja A3 por pieza.
# Medidas tomadas de mod_geo.py / kit_geo.py (las mismas de los DXF y del PDF de 11 hojas).
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
import mod_geo_f as G
from draw import Page, View, fmt, RED, BLUE, LW_THIN, LW_VIS, LW_AX

PZ = {}
for _p in G.piezas():
    _p.normalize()
    PZ[_p.cod] = _p

NX = 300            # caja de notas: de x=300 a 410
SHEETS = []
GRIS, GRIS2, AMAR = "#e6ebf0", "#c9d3dc", "#e0c068"


def sheet(fn):
    SHEETS.append(fn)
    return fn


def f1(v):
    return fmt(v, 1)


def f2(v):
    return fmt(v, 2)


def bend_line(pg, a, b, label=None, at=None, anchor="middle"):
    pg.line(a, b, 0.35, RED, "5 1.5 1 1.5")
    if label:
        m = at or ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 2.5)
        pg.text(m, label, 3.0, anchor, color=RED, bold=True)


def table(pg, x, y, cols, rows, widths, size=3.0, head_fill="#e8eef7"):
    rh = size * 1.95
    W = sum(widths)
    pg.rect(x, y, W, rh, 0.3, fill=head_fill)
    cx = x
    for c, w in zip(cols, widths):
        pg.text((cx + 1.5, y + rh / 2), c, size, "start", bold=True)
        cx += w
    for i, r in enumerate(rows):
        yy = y + rh * (i + 1)
        pg.rect(x, yy, W, rh, 0.2, fill="#fff")
        cx = x
        for c, w in zip(r, widths):
            pg.text((cx + 1.5, yy + rh / 2), c, size, "start")
            cx += w
    cx = x
    for w in widths[:-1]:
        cx += w
        pg.line((cx, y), (cx, y + rh * (len(rows) + 1)), 0.2)
    return y + rh * (len(rows) + 1)


def heading(pg, x, y, s, size=3.6):
    pg.text((x, y), s, size, "start", bold=True, base="hanging")


# =====================================================================================================  P-00 ÍNDICE
@sheet
def indice():
    pg = Page("P-00", None, "ÍNDICE DE PLANOS POR PIEZA", "–", "–", "1 módulo", "–", nota_cant="")
    heading(pg, 20, 18, "PLANOS POR PIEZA – MÓDULO DE RECUPERACIÓN rev. F (1 cartucho Ø325 x 600, un solo caño de salida)", 4.6)
    pg.text((20, 27), "Una hoja por pieza. Las cantidades son POR MÓDULO. Para 2 módulos, multiplicar por 2.", 3.4, "start", base="hanging")
    rows = [
        ["P-01", "M1", "Lateral (desarrollo y plegado)", "BWG18 (1,25)", "2", "láser + plegar"],
        ["P-02", "M2", "Fondo (desarrollo, agujeros y plegado)", "BWG18 (1,25)", "1", "láser + plegar"],
        ["P-03", "M3", "Rampa", "BWG18 (1,25)", "1", "láser"],
        ["P-04", "M4", "Placa del cartucho = techo de la caja", "Chapa 1/8\" (3,2)", "1", "láser"],
        ["P-05", "M7", "Caño de salida Ø195 x 160 (y corte del caño de 250)", "Caño Ø195 x 1,5 (ya está)", "1", "sierra + agujerear"],
        ["P-06", "15–26", "Pulmón – conjunto soldado y prueba", "varios", "1", "soldar + probar"],
        ["P-07", "15", "Pulmón – caño Ø89 x 3,5 (corte, bisel, agujeros)", "Caño Ø89 x 3,5 (ya está)", "1", "sierra + agujerear"],
        ["P-08", "M9 M10 17", "Pulmón – tapas y planchuela", "1/4\" + planchuela 2\"x1/4\"", "2 + 1", "láser / sierra"],
        ["P-09", "13 14", "Boquilla 1\" en el caño de salida", "Caño hierro negro 1\"", "1", "comprar roscado"],
        ["P-10", "M12 M13 9", "Araña: brazos y tuerca ciega", "Chapa 1/4\" + tuerca 1/2\" W", "4 + 1", "láser + soldar"],
        ["P-11", "10 11 12", "Varilla 1/2\" W y cuelgue del cartucho", "Varilla roscada 1/2\" W", "1", "sierra"],
        ["P-12", "27 28 M11", "Pata 40x40 y pie regulable", "Caño 40x40x1,6 + 1/4\"", "4 + 4", "sierra + soldar"],
        ["P-13", "T1", "Caño de la turbina (sobre su tapa Ø340)", "Caño Ø195 x 1,5 (resto)", "1", "soldar"],
    ]
    table(pg, 20, 38, ["Hoja", "Pieza N°", "Qué es", "Material", "Cant.", "Proceso"], rows, [16, 24, 92, 52, 16, 36], 3.3)
    y = 38 + 3.3 * 1.95 * 14 + 10
    heading(pg, 20, y, "Qué cambió de la rev. E a la F", 3.6)
    pg.mtext((24, y + 7), ["Sale la cámara de arriba: ya no van el frente superior M5, el techo M6, la base de la turbina M8 ni el bastidor.",
                           "La placa M4 pasa a ser el techo de la caja y lleva soldado UN caño Ø195 x 1,5 x 160 (M7, del caño que hay) que va directo a la manguera Ø200 de la turbina.",
                           "La boquilla de 1\" va soldada atravesando ese caño; la araña queda ADENTRO del caño (brazos de 83,75 y 81,75). El resto del caño (≈ 88) va soldado sobre la tapa de la turbina (P-13).",
                           "Los planos de conjunto Modulo_Recuperacion_Planos.pdf son de la rev. E: para la parte de arriba NO usarlos."], 3.1)
    notas = [
        "## Cómo leer estos planos",
        "Medidas en mm. Tolerancia general ISO 2768-mK si no se indica otra.",
        "Las piezas de chapa (M1, M2, M3, M4, M9 a M13) se cortan de los DXF de la carpeta DXF_modulo_revF: estos planos son para CONTROLAR el corte y para PLEGAR.",
        "En rojo a trazos: líneas de pliegue (no se cortan).",
        "En rojo con bandera: soldaduras (código S..).",
        "## Supuestos a verificar antes de fabricar",
        "Plegado: K 0,45 y radio interior = espesor. Plegar una probeta antes de cortar todo.",
        "Cartucho: boca Ø215. Medir el real antes de cortar la placa M4.",
        "Caño de salida: Ø195 x 1,5. Si se usa otro caño, cambian M7, la boquilla y los brazos.",
        "## La turbina",
        "Va aparte, donde quede cómoda (piso o ménsula), unida con la manguera Ø200. Boca de chupar Ø150 en una tapa Ø340: lleva soldado el caño T1 (P-13).",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  P-01 M1 LATERAL
@sheet
def m1():
    p = PZ["M1"]
    pg = Page("P-01", None, "M1 – LATERAL", "M1 Lateral", "BWG18 (1,25) SAE 1010", "2 (1 izq. + 1 der.)", "1:5")
    s = 1 / 5
    V = View(pg, 32, 48, s, rot=-90)          # largo en horizontal; la profundidad crece hacia abajo
    pg.poly(V.pts(p.loops[0]), LW_VIS, fill=GRIS)
    X = lambda y: V.t(0, y)[0]
    Y = lambda x: V.t(x, 0)[1]
    bl = [("1 – RAMPA", V.t(250, 330)), ("2 – FONDO", (X(770), Y(448.92) - 3)), ("3 – TECHO", (X(1080.78) - 3, Y(220)))]
    for (a, b), (lab, at) in zip(p.bends, bl):
        bend_line(pg, V.t(*a), V.t(*b), lab, at, "end" if "TECHO" in lab else ("start" if "RAMPA" in lab else "middle"))
    pg.view_title((32 + 1099.7 * s / 2, 14), "DESARROLLO (visto desde la cara de AFUERA del lateral IZQUIERDO)", "1:5")
    pg.text(V.t(230, 760), "M1", 10, color="#9aa7b4", bold=True)
    pg.text(V.t(290, 760), "cara de AFUERA", 3.4, color="#6b7a88")
    pg.text((X(560), Y(0) + 4.5), "canto de la BOCA (sin pestaña)", 3.0)
    top, bot = Y(0), Y(467.85)
    pg.hdim(X(0), X(1099.71), top, top, top - 13, "1099,7  largo total")
    pg.vdim(top, bot, X(0), X(0), X(0) - 8, "467,8")
    pg.hdim(X(13.38), X(1099.71), top, top, top - 6, "1086,3  canto de la boca", size=3.0)
    pg.hdim(X(464.8), X(1078.28), bot, bot, bot + 8, "613,5  pestaña 2", size=3.0, above=False)
    pg.vdim(top, Y(446.42), X(1099.71), X(1099.71), X(1099.71) + 8, "446,4  pestaña 3", size=3.0, above=False)
    pg.vdim(top, Y(448.92), X(930), X(930), X(930), "448,9 boca – pliegue 2", size=3.0)
    a, b = p.bends[0]
    pg.dim(V.t(*a), V.t(*b), 8, "632,4  pestaña 1 (a 45°)", size=3.0)
    y = 172
    heading(pg, 20, y, "PLIEGUES – todos a 90° y para el MISMO lado (hacia adentro del cajón)")
    rows = [["1", "Rampa (diagonal)", "632,4", "18,9", "20"], ["2", "Fondo", "613,5", "18,9", "20"],
            ["3", "Techo (apoya la placa M4)", "446,4", "18,9", "20"]]
    yb = table(pg, 20, y + 7, ["N°", "Pestaña", "Largo del pliegue", "Ala en el plano", "Ala terminada (por fuera)"],
               rows, [10, 46, 34, 32, 46], 3.2)
    pg.text((20, yb + 5), "ORDEN: 1 → 2 → 3.   Radio interior 1,25 (= espesor).   Alivio 2,5 x 2,5 en las esquinas de adentro.", 3.2, "start", base="hanging")
    dx, dy, k = 222, 186, 2.0
    heading(pg, 200, 172, "PESTAÑA TERMINADA (2:1)")
    t = 1.25 * k * 2.2
    pg.poly([(dx, dy + 40), (dx + 60, dy + 40), (dx + 60, dy), (dx + 60 - t, dy), (dx + 60 - t, dy + 40 - t), (dx, dy + 40 - t)],
            0.4, fill=GRIS2)
    pg.vdim(dy, dy + 40, dx + 60, dx + 60, dx + 68, "20 por fuera", size=3.0, above=False)
    pg.text((dx + 26, dy + 46), "panel del lateral", 3.0)
    pg.text((dx + 36, dy + 16), "ADENTRO", 3.2, color=BLUE, bold=True)
    pg.text((dx + 20, dy + 54), "AFUERA (marcar con fibra)", 3.2, color=BLUE, bold=True)
    notas = [
        "## Antes de cortar los 2",
        "Plegar un recorte de prueba de 100 mm con un pliegue: el ala tiene que dar 20 por fuera. Si no da, corregir el DXF antes de cortar todo (K 0,45 es SUPUESTO).",
        "## Izquierdo y derecho",
        "Se cortan 2 IGUALES del mismo DXF.",
        "El IZQUIERDO se pliega con la cara 'AFUERA' (este dibujo) para afuera. El DERECHO se pliega al revés.",
        "En los dos las pestañas quedan HACIA ADENTRO del cajón. Marcar 'AFUERA' con fibra ANTES de plegar.",
        "## Plegado",
        "La pestaña 1 está en la diagonal y es la más larga: plegarla primero.",
        "La pestaña 3 (techo) llega hasta el canto de la boca: ahí apoya la placa M4.",
        "El canto de la BOCA queda sin pestaña.",
        "## Unión",
        "Fondo y rampa apoyan SOBRE las pestañas 1 y 2; la placa M4 apoya ARRIBA de la pestaña 3. Puntos MIG Ø6 cada 80 + sellador PU en el rincón por adentro. Sin cordones (1,25 se deforma).",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  P-02 M2 FONDO
@sheet
def m2():
    p = PZ["M2"]
    pg = Page("P-02", None, "M2 – FONDO", "M2 Fondo", "BWG18 (1,25) SAE 1010", "1", "1:4")
    s = 1 / 4
    ox, oy = 40, 222
    V = View(pg, ox, oy, s)
    pg.poly(V.pts(p.loops[0]), LW_VIS, fill=GRIS)
    (a1, b1), (a2, b2) = p.bends
    bend_line(pg, V.t(*a1), V.t(*b1), "pliegue 1 – 45°", (V.t(226, 29.68)[0], V.t(0, 29.68)[1] - 3))
    bend_line(pg, V.t(*a2), V.t(*b2), "pliegue 2 – 90°", (V.t(226, 648.79)[0], V.t(0, 648.79)[1] + 4.5))
    for cx, cy, r in p.circles:
        c = V.t(cx, cy)
        pg.circle(c, r * s, LW_VIS, fill="#fff"); pg.center(c, r * s, 3)
    pg.view_title((ox + 452.5 * s / 2, 16), "DESARROLLO visto desde AFUERA (atrás)", "1:4")
    X = lambda x: V.t(x, 0)[0]
    Y = lambda y: V.t(0, y)[1]
    pg.text((X(200), Y(430)), "M2", 9, color="#9aa7b4", bold=True)
    pg.text((X(200), Y(380)), "cara de AFUERA", 3.2, color="#6b7a88")
    pg.text((X(226), Y(0) + 4), "ABAJO (va por debajo de la rampa)", 2.9)
    pg.hdim(X(0), X(452.5), Y(0), Y(0), Y(0) + 13, "452,5", above=False)
    pg.vdim(Y(0), Y(667.72), X(0), X(0), X(0) - 18, "667,7")
    pg.vdim(Y(0), Y(29.68), X(0), X(0), X(0) - 8, "29,7", size=2.8)
    pg.vdim(Y(0), Y(648.79), X(452.5), X(452.5), X(452.5) + 8, "648,8", above=False)
    pg.hdim(X(0), X(24.75), Y(648.79), Y(648.79), Y(667.72) - 6, "", size=2.6)
    pg.text((X(12), Y(667.72) - 9), "24,75", 2.8)
    pg.vdim(Y(648.79), Y(667.72), X(452.5), X(427.75), X(452.5) + 8, "18,9", size=2.8, above=False)
    c9a = V.t(352.3, 204.87)
    pg.diam(c9a, 4.5 * s, -150, "2 x Ø9 – bulones del pulmón", 12)
    pg.vdim(Y(0), Y(204.87), X(352.3), X(352.3), X(400), "204,9", size=3.0, above=False)
    pg.vdim(Y(204.87), Y(624.87), X(352.3), X(352.3), X(400), "420", size=3.0, above=False)
    pg.hdim(X(0), X(352.3), Y(624.87), Y(624.87), Y(660), "352,3", size=3.0)
    px, py, k = 205, 210, 1 / 4
    heading(pg, 186, 16, "PERFIL PLEGADO (de costado, 1:4)")
    H = 620.52 * k
    u = 30 / math.sqrt(2) * k
    pg.poly([(px - 20 * k, py - H), (px, py - H), (px, py), (px - u, py - u)], 0.6, closed=False)
    pg.text((px + 4, py - H / 2), "panel del fondo", 3.0, "start", rot=-90)
    pg.text((px + 9, py - H / 2), "620,5 por fuera", 3.0, "start", rot=-90)
    pg.leader((px - 20 * k, py - H), (px + 12, py - H - 8), "20 a 90° (abajo de la placa M4)", 3.0)
    pg.leader((px - u, py - u), (px + 12, py + 6), "30 a 45° (por debajo de la rampa)", 3.0)
    pg.text((px - 8, py - H / 2), "ADENTRO", 3.4, color=BLUE, bold=True, rot=-90)
    pg.text((px + 6, py - H / 5), "AFUERA", 3.4, color=BLUE, bold=True, rot=-90)
    notas = [
        "## Plegado",
        "Las 2 pestañas van HACIA ADENTRO del cajón (para el lado contrario a esta vista).",
        "Primero el pliegue 1 (abajo, 45°), después el 2 (arriba, 90°).",
        "Las puntas de la pestaña de arriba van recortadas 24,75: pasan entre las pestañas de los laterales.",
        "## Agujeros",
        "Solo los 2 Ø9 para colgar el pulmón: bulones M8 con la cabeza ADENTRO. (En la rev. F ya no lleva el Ø34: la boquilla va en el caño de salida.)",
        "## Ubicación",
        "Este dibujo es mirando el módulo desde ATRÁS (afuera). Por eso el pulmón queda corrido a la derecha.",
        "## Unión",
        "Apoya SOBRE las pestañas de fondo de los 2 laterales: puntos MIG Ø6 cada 80 desde afuera + sellador PU por adentro (S1). La placa M4 apoya arriba de la pestaña de 90°.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  P-03 M3 RAMPA
@sheet
def m3():
    pg = Page("P-03", None, "M3 – RAMPA", "M3 Rampa", "BWG18 (1,25) SAE 1010", "1", "1:3")
    s = 1 / 3
    ox, oy = 60, 250
    V = View(pg, ox, oy, s)
    pg.poly(V.pts(PZ["M3"].loops[0]), LW_VIS, fill=GRIS)
    pg.view_title((ox + 452.5 * s / 2, 16), "PLANA (sin pliegues) – vista de la cara de ARRIBA", "1:3")
    X = lambda x: V.t(x, 0)[0]
    Y = lambda y: V.t(0, y)[1]
    pg.text((X(226), Y(330)), "M3", 10, color="#9aa7b4", bold=True)
    pg.text((X(226), Y(280)), "cara de ARRIBA – LISA", 3.4, color="#6b7a88")
    pg.text((X(226), Y(0) + 5), "canto de la BOCA (abajo, contra el túnel)", 3.2)
    pg.text((X(226), Y(636.4) - 4), "canto de ATRÁS (contra la cara de adentro del fondo)", 3.2)
    pg.hdim(X(0), X(452.5), Y(0), Y(0), Y(0) + 14, "452,5 (= 450 + 2 x 1,25)", above=False)
    pg.vdim(Y(0), Y(636.4), X(0), X(0), X(0) - 12, "636,4 (= 450 x √2)")
    # esquema de ubicación
    bx0, by0 = 240, 190
    heading(pg, 228, 100, "DÓNDE VA (corte, s/e)")
    pg.poly([(bx0, by0), (bx0 + 50, by0 - 50)], 1.2, closed=False, color="#333")
    pg.line((bx0 + 50, by0 - 50), (bx0 + 50, by0 - 75), 0.6)
    pg.line((bx0, by0), (bx0, by0 - 75), 0.3, dash="2 1")
    pg.text((bx0 + 2, by0 - 70), "boca", 3.0, "start")
    pg.text((bx0 + 48, by0 - 70), "fondo M2", 3.0, "end")
    pg.text((bx0 + 30, by0 - 18), "M3 a 45°", 3.4, "start", color=RED, bold=True)
    pg.text((bx0 - 2, by0 + 6), "el polvo resbala al túnel", 3.0, "start")
    notas = [
        "## Es una chapa plana",
        "No lleva pliegues. Se corta del DXF y se desbarba.",
        "## Cara de arriba LISA",
        "El polvo que cae del cartucho tiene que resbalar solo hasta el túnel: sin rebabas, sin puntos de soldadura asomando y sin escalones.",
        "El sellador PU de los rincones se alisa con el dedo.",
        "## Cómo apoya",
        "Tapa los cantos de los 2 laterales (por eso mide 452,5).",
        "Las pestañas de 45° de los laterales apoyan ARRIBA de la rampa y la pestaña de 30 del fondo la toma POR DEBAJO.",
        "## Unión",
        "Puntos MIG Ø6 cada 80 desde abajo sobre las pestañas + sellador PU arriba (S3).",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  P-04 M4 PLACA = TECHO
@sheet
def m4():
    p = PZ["M4"]
    pg = Page("P-04", None, "M4 – PLACA DEL CARTUCHO (TECHO)", "M4 Placa techo", "Chapa 1/8\" (3,2) SAE 1010", "1", "1:2,5")
    s = 1 / 2.5
    ox, oy = 45, 222
    V = View(pg, ox, oy, s)
    c = V.t(226.25, 225)
    pg.poly(V.pts(p.loops[0]), LW_VIS, fill=GRIS)
    pg.circle(c, 325 / 2 * s, 0.3, BLUE, "#dbe7fb", "3 1.2")
    pg.circle(c, 215 / 2 * s, 0.3, BLUE, GRIS, "3 1.2")
    pg.circle(c, 88 * s, LW_VIS, fill="#fff")
    pg.circle(c, 97.5 * s, 0.35, "#555", dash="2 1")
    pg.center(c, 162.5 * s, 4)
    for a in range(4):            # brazos de la araña (adentro del caño)
        ang = math.radians(a * 90)
        rr0 = HEX_AF / 2 if a % 2 == 0 else HEX_AC / 2
        A = (c[0] + rr0 * s * math.cos(ang), c[1] - rr0 * s * math.sin(ang))
        B = (c[0] + 89.5 * s * math.cos(ang), c[1] - 89.5 * s * math.sin(ang))
        w = 3.175 * s
        nx_, ny_ = -math.sin(ang) * w, -math.cos(ang) * w
        pg.poly([(A[0] + nx_, A[1] + ny_), (B[0] + nx_, B[1] + ny_), (B[0] - nx_, B[1] - ny_), (A[0] - nx_, A[1] - ny_)], 0.25, "#555", dash="1.5 0.8")
    hexagono(pg, c, HEX_AF, s, fill="none", w=0.25)
    pg.view_title((ox + 452.5 * s / 2, 16), "VISTA DE ARRIBA", "1:2,5")
    X = lambda x: V.t(x, 0)[0]
    Y = lambda y: V.t(0, y)[1]
    pg.text((X(330), Y(0) + 4), "canto de la BOCA (lado del túnel)", 3.2)
    pg.text((X(226), Y(451.25) - 4), "atrás (arriba del fondo M2)", 3.2)
    pg.hdim(X(0), X(452.5), Y(0), Y(0), Y(0) + 17, "452,5", above=False)
    pg.vdim(Y(0), Y(451.25), X(0), X(0), X(0) - 14, "451,25")
    pg.hdim(X(0), X(226.25), Y(225), Y(225), Y(0) + 9, "226,25", above=False, size=3.0)
    pg.vdim(Y(0), Y(225), X(452.5), X(452.5), X(452.5) + 8, "225", above=False, size=3.0)
    pg.diam(c, 88 * s, 135, "Ø176 pasante", 14)
    pg.leader((c[0] + 140 * s, c[1] - 30 * s), (X(452.5) + 12, Y(400)), "corona Ø215–Ø325: sella el cartucho (ABAJO)", 2.9)
    pg.leader((c[0] + 64 * s, c[1] - 64 * s), (X(452.5) + 12, Y(340)), "caño M7 Ø195 soldado ARRIBA (P-05)", 2.9)
    pg.leader((c[0] + 50 * s, c[1] - 1.5), (X(452.5) + 12, Y(290)), "araña adentro del caño (P-10)", 2.9)
    pg.rect(X(0), 247.5, 452.5 * s, 3.2 * s * 3, 0.4, fill=GRIS2)
    pg.text((X(226), 255.5), "espesor 3,2 (1/8\") – vista de costado ampliada x3 en el espesor", 2.8)
    notas = [
        "## ANTES de cortar esta pieza",
        "Medir la boca REAL del cartucho. El Ø176 tiene que quedar ADENTRO de la boca del cartucho (dibujado para boca Ø215).",
        "Si la boca es distinta: avisar, se corrige el DXF.",
        "## Para qué es (rev. F)",
        "Es el TECHO de la caja: abajo cuelga el cartucho y arriba va soldado el caño de salida M7. Ya no hay cámara limpia: el aire limpio sale directo por el caño.",
        "Tapa los cantos de los laterales y del fondo (por eso mide 452,5 x 451,25). Queda a 1800 del piso por abajo.",
        "## Cara de ABAJO",
        "La corona azul (Ø215 a Ø325) tiene que quedar PLANA y limpia: sin cordones, puntos ni salpicaduras. Ahí aprieta la junta del cartucho.",
        "## Orden",
        "1. En el banco: soldar el caño M7 (con la araña y la boquilla ya puestas) centrado sobre el Ø176 (S7, P-05).",
        "2. Apoyar la placa sobre las pestañas de techo de los laterales y del fondo.",
        "3. S4: puntos MIG Ø6 cada 60 por arriba + sellador PU en todo el borde. Que no queden luces: por ahí entra aire sin pasar por el filtro.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  P-05 M7 CAÑO DE SALIDA
@sheet
def m7():
    pg = Page("P-05", None, "M7 – CAÑO DE SALIDA Ø195 x 160", "M7 Caño de salida", "Caño Ø195 x 1,5 (ya está)", "1", "1:3 / 1:2")
    # ---- corte del caño de 250 (1:3), visto de costado
    s = 1 / 3
    x0, y0 = 30, 40
    D = 195 * s
    pg.view_title((x0 + 125 * s, 16), "CORTAR EL CAÑO DE 250 EN 2 PEDAZOS", "1:3")
    pg.rect(x0, y0, 160 * s, D, LW_VIS, fill=GRIS)
    pg.rect(x0 + 162 * s, y0, 88 * s, D, LW_VIS, fill="#d7dde3")
    pg.line((x0 + 161 * s, y0 - 5), (x0 + 161 * s, y0 + D + 5), 0.5, RED, dash="2 1")
    pg.text((x0 + 80 * s, y0 + D / 2 - 3), "M7", 4.2, bold=True)
    pg.text((x0 + 80 * s, y0 + D / 2 + 3), "módulo", 2.9)
    pg.text((x0 + 206 * s, y0 + D / 2 - 3), "T1", 4.2, bold=True)
    pg.text((x0 + 206 * s, y0 + D / 2 + 3), "turbina", 2.9)
    pg.hdim(x0, x0 + 160 * s, y0 + D, y0 + D, y0 + D + 9, "160", above=False)
    pg.hdim(x0 + 162 * s, x0 + 250 * s, y0 + D, y0 + D, y0 + D + 9, "≈ 88 (lo que queda)", size=2.9, above=False)
    pg.hdim(x0, x0 + 250 * s, y0, y0, y0 - 7, "250 (el caño que hay)", size=3.0)
    pg.vdim(y0, y0 + D, x0, x0, x0 - 7, "Ø195")
    pg.text((x0 + 161 * s, y0 + D + 20), "corte con disco ≈ 2, a escuadra (marcar con una tira de papel alrededor)", 2.8, color=RED)
    # ---- M7 de costado (1:2): agujero de la boquilla
    k = 1 / 2
    cx, yb = 205, 128                      # yb = punta de abajo
    W = 195 * k; H = 160 * k
    pg.view_title((cx, 16), "M7 – visto desde el FONDO (lado del pulmón)", "1:2")
    pg.rect(cx - W / 2, yb - H, W, H, LW_VIS, fill=GRIS)
    pg.axis((cx, yb - H - 5), (cx, yb + 5))
    hc = (cx, yb - 75 * k)
    pg.circle(hc, 17 * k, LW_VIS, fill="#fff"); pg.center(hc, 17 * k, 3)
    pg.diam(hc, 17 * k, 35, "Ø34 – boquilla 1\"", 14)
    pg.vdim(hc[1], yb, cx + W / 2, cx + W / 2, cx + W / 2 + 8, "75", above=False)
    pg.vdim(yb - H, yb, cx - W / 2, cx - W / 2, cx - W / 2 - 8, "160")
    pg.hdim(cx - W / 2, cx + W / 2, yb, yb, yb + 9, "Ø195 x 1,5", above=False)
    pg.text((cx, yb - H + 5), "ARRIBA: entra la manguera Ø200 (60)", 2.8)
    pg.text((cx, yb - 3), "ABAJO (va contra la placa)", 2.8)
    # ---- corte sobre la placa (1:3)
    k2 = 1 / 3
    bx, by = 110, 250
    def Yc(y): return by - (y - 1803.2) * k2
    heading(pg, 25, 160, "CÓMO QUEDA – corte por el eje (1:3)")
    pg.rect(bx - 150 * k2, by, 300 * k2, 3.2 * k2 + 0.4, 0.3, fill="#888")
    pg.text((bx - 150 * k2 - 2, by + 1), "placa M4", 2.8, "end")
    for sg in (-1, 1):
        x_ = bx + sg * 96.75 * k2
        pg.rect(x_ - 0.4, Yc(1963.2), 0.8, 160 * k2, 0.2, fill="#555")
        pg.rect(x_ + sg * 2.4 - 1, Yc(2023.2), 2.0, 120 * k2, 0.2, fill="#222")
    pg.rect(bx - 95.75 * k2, Yc(1828.6), 191.5 * k2, 25.4 * k2, 0.3, fill=GRIS2)
    pg.rect(bx + 21 * k2, Yc(1878.2) - 16.7 * k2, 105 * k2, 33.4 * k2, 0.3, fill="#b7c3cf")
    pg.rect(bx - 20 * k2, Yc(1898.2), 40 * k2, 58 * k2, 0.3, fill="#b7c3cf")
    pg.arrow((bx, Yc(1836)), (0, 1), 2, BLUE)
    pg.vdim(Yc(1878.2), by, bx + 135 * k2, bx + 135 * k2, bx + 135 * k2 + 6, "75", size=2.8, above=False)
    pg.vdim(Yc(1963.2), by, bx + 135 * k2, bx + 135 * k2, bx + 135 * k2 + 18, "160", size=2.8, above=False)
    pg.vdim(Yc(1963.2), Yc(1903.2), bx + 112 * k2, bx + 112 * k2, bx + 112 * k2 + 4, "60", size=2.6)
    pg.leader((bx + 100 * k2, Yc(1990)), (bx + 45, Yc(2020)), "manguera Ø200 + abrazadera (agarra 60)", 2.7)
    pg.leader((bx - 60 * k2, Yc(1818)), (bx - 62, Yc(1850)), "araña (P-10)", 2.7)
    pg.leader((bx - 20 * k2, Yc(1880)), (bx - 62, Yc(1910)), "codo: 8 arriba de la tapita", 2.7)
    pg.weld((bx + 97.5 * k2, by - 0.3), (bx + 45, by + 7), "S7", "a1,5 a la vuelta, continuo")
    notas = [
        "## Cortar",
        "Del caño Ø195 x 1,5 de 250: un pedazo de 160 (M7, este) y lo que queda, ≈ 88, para la turbina (T1, hoja P-13).",
        "Puntas a escuadra y sin rebaba. Amolar por afuera los 60 de arriba: si queda rebaba la manguera no entra.",
        "## Agujero",
        "Ø34 a 75 de la punta de ABAJO, del lado que mira al FONDO (pulmón). Mecha copa Ø34 o escalonada.",
        "## Antes de soldarlo a la placa (en el banco)",
        "1. Araña adentro, al ras de la punta de ABAJO (P-10): se suelda desde abajo, que está a mano.",
        "2. Boquilla por el Ø34 con el codo de adentro mirando abajo (P-09), soldada S10 por afuera.",
        "3. Caño centrado sobre el Ø176 de la placa M4: S7 a la vuelta por afuera, continuo. Poco amperaje: la pared es de 1,5.",
        "## Manguera",
        "Flexible Ø200 interior: calza por afuera del Ø195 y se aprieta con abrazadera. Si queda floja, una vuelta de cinta de aluminio debajo.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  PULMÓN
PU_L, PU_OD, PU_E, TT = 360.0, 88.9, 3.5, 6.35
PL_L, PL_W, PL_T = 470.0, 50.8, 6.35


@sheet
def pulmon_conj():
    pg = Page("P-06", None, "PULMÓN – CONJUNTO SOLDADO Y PRUEBA", "Pulmón completo", "Caño Ø89 + chapa 1/4\" + cuplas", "1", "1:2,5 / 3:1")
    s = 1 / 2.5
    Ltot = PU_L + 2 * TT
    y0 = 40                                   # arriba de la planchuela
    yt = y0 + 55 * s - TT * s                 # arriba de la tapa M9 (la planchuela sobra 55 sobre el caño)
    def Yv(d): return yt + d * s              # d desde la cara de arriba de M9
    r = PU_OD / 2 * s
    # ------------------------------------------------ VISTA A: de afuera (se ve la cupla 1/2" de frente)
    cx = 55
    pg.view_title((cx, 18), "VISTA A – desde AFUERA", "1:2,5")
    yp0, yp1 = Yv(TT - 55), Yv(TT - 55 + PL_L)
    pg.rect(cx - PL_W / 2 * s, yp0, PL_W * s, yp1 - yp0, 0.3, "#555", dash="2 1")
    pg.rect(cx - r, Yv(TT), 2 * r, PU_L * s, LW_VIS, fill=GRIS)
    pg.rect(cx - 44.5 * s, Yv(0), 89 * s, TT * s, LW_VIS, fill=GRIS2)
    pg.rect(cx - 44.5 * s, Yv(TT + PU_L), 89 * s, TT * s, LW_VIS, fill=GRIS2)
    pg.axis((cx, yp0 - 4), (cx, yp1 + 4))
    yc1, yc2 = Yv(TT + 145), Yv(TT + 325)
    pg.rect(cx - r - 22 * s, yc1 - 20 * s, 22 * s, 40 * s, LW_VIS, fill="#b7c3cf")
    pg.circle((cx, yc2), 13 * s, LW_VIS, fill="#b7c3cf"); pg.circle((cx, yc2), 7.5 * s, 0.3, fill="#fff")
    yb = Yv(Ltot)
    pg.rect(cx - 9 * s, yb, 18 * s, 17 * s, LW_VIS, fill="#b7c3cf")
    pg.rect(cx - 11 * s, yb + 17 * s, 22 * s, 40 * s, LW_VIS, fill=AMAR)
    pg.rect(cx + 11 * s, yb + 32 * s, 49 * s, 6 * s, 0.3, fill="#c33")
    pg.vdim(Yv(TT), yc1, cx + r, cx + r, cx + r + 8, "145", size=3.0, above=False)
    pg.vdim(Yv(TT), yc2, cx + r, cx + r, cx + r + 17, "325", size=3.0, above=False)
    pg.vdim(Yv(0), Yv(Ltot), cx - 44.5 * s, cx - 44.5 * s, cx - 44.5 * s - 10, "372,7", size=3.0)
    pg.text((cx, Yv(0) - 3), "ARRIBA – M9", 2.9, base="auto")
    pg.text((cx + 5, yb + 70 * s), "purga ABAJO", 2.9, "start")
    pg.text((cx - r - 13 * s, yc1 - 12), "1\" (de costado)", 3.0)
    pg.text((cx + 11, yc2 - 1), "1/2\" (de frente)", 3.0, "start")
    # ------------------------------------------------ VISTA B: de costado (se ve la planchuela y la cupla 1")
    bx = 140
    pg.view_title((bx, 18), "VISTA B – de costado", "1:2,5")
    pg.rect(bx + r, yp0, PL_T * s, yp1 - yp0, LW_VIS, fill=GRIS2)          # planchuela a la derecha (270° = contra el fondo)
    pg.rect(bx - r, Yv(TT), 2 * r, PU_L * s, LW_VIS, fill=GRIS)
    pg.rect(bx - 44.5 * s, Yv(0), 89 * s, TT * s, LW_VIS, fill=GRIS2)
    pg.rect(bx - 44.5 * s, Yv(TT + PU_L), 89 * s, TT * s, LW_VIS, fill=GRIS2)
    pg.axis((bx, yp0 - 4), (bx, yp1 + 4))
    pg.circle((bx, yc1), 20 * s, LW_VIS, fill="#b7c3cf"); pg.circle((bx, yc1), 13 * s, 0.3, fill="#fff")
    pg.rect(bx - r - 22 * s, yc2 - 13 * s, 22 * s, 26 * s, LW_VIS, fill="#b7c3cf")
    pg.rect(bx - 9 * s, yb, 18 * s, 17 * s, LW_VIS, fill="#b7c3cf")
    pg.rect(bx - 11 * s, yb + 17 * s, 22 * s, 40 * s, LW_VIS, fill=AMAR)
    for d in (25, PL_L - 25):
        yy = yp0 + d * s
        pg.line((bx + r - 2, yy), (bx + r + PL_T * s + 2, yy), LW_THIN, dash="3 1 1 1")
    pg.vdim(yp0, yp1, bx + r + PL_T * s, bx + r + PL_T * s, bx + r + PL_T * s + 16, "470 planchuela", size=3.0, above=False)
    pg.vdim(yp0, Yv(TT), bx + r + PL_T * s, bx + r, bx + r + PL_T * s + 7, "55", size=2.8, above=False)
    pg.vdim(Yv(TT + PU_L), yp1, bx + r, bx + r + PL_T * s, bx + r + PL_T * s + 7, "55", size=2.8, above=False)
    pg.text((bx + r + 12, yp0 - 3), "FONDO del módulo →", 2.8, "start", base="auto")
    pg.weld((bx + r, Yv(TT + 110)), (bx + r + 30, Yv(TT + 95)), "S11")
    pg.weld((bx - 4, Yv(TT + 145) + 6), (bx - r - 8, Yv(TT + 205)), "S13")
    pg.text((bx, yc1 - 20 * s - 2.5), "1\" (de frente)", 2.9, base="auto")
    pg.text((bx - r - 11 * s, yc2 + 13 * s + 4.5), "1/2\" (de costado)", 2.9, base="auto")
    pg.weld((bx - r - 22 * s, yc2 - 13 * s), (bx - r - 14, yc2 - 26), "S13")
    pg.weld((bx - r, Yv(TT) + 0.3), (bx - r - 20, Yv(TT) - 8), "S12")
    pg.weld((bx - r, Yv(TT + PU_L) - 0.3), (bx - r - 20, Yv(TT + PU_L) + 8), "S12")
    # ------------------------------------------------ DETALLE F
    fx, fy, k = 222, 150, 3.0
    heading(pg, 200, 128, "DETALLE F – TAPA / CAÑO (3:1)")
    pg.text((200, 134), "igual arriba y abajo", 2.9, "start", base="hanging")
    wall = PU_E * k; tap = TT * k
    yb_ = fy + tap
    pg.hatch_poly([(fx, yb_ + 2 * k), (fx + 2 * k, yb_), (fx + wall, yb_), (fx + wall, yb_ + 48), (fx, yb_ + 48)])
    pg.hatch_poly([(fx - 10, fy), (fx + 55, fy), (fx + 55, yb_), (fx - 10, yb_)], ang=-45)
    pg.poly([(fx, yb_), (fx + 2 * k, yb_), (fx, yb_ + 2 * k)], 0.3, RED, "#f3b3b3")
    pg.vdim(fy, yb_, fx + 55, fx + 55, fx + 61, "6,35", size=2.8, above=False)
    pg.hdim(fx, fx + wall, yb_ + 48, yb_ + 48, yb_ + 54, "pared 3,5", size=2.8, above=False)
    pg.vdim(yb_, yb_ + 2 * k, fx, fx, fx - 6, "2", size=2.8)
    pg.text((fx + 32, yb_ + 25), "caño Ø89x3,5", 2.9)
    pg.text((fx + 22, fy - 4), "tapa Ø89", 2.9)
    pg.weld((fx + 1.2 * k, yb_ + 1.2 * k), (fx - 14, yb_ + 22), "S12")
    # tabla de soldaduras
    rows = [["S11", "Planchuela al caño", "filete a3, 4 tramos de 50 por lado"],
            ["S12", "Tapas M9 y M10 al caño", "1/2 V a3, raíz + peinado, a la vuelta"],
            ["S13", "Medias cuplas 1\", 1/2\", 1/4\"", "filete a3, a la vuelta, continuo"]]
    table(pg, 20, 252, ["Sold.", "Qué une", "Cómo"], rows, [14, 54, 70], 3.0)
    notas = [
        "## Orden de armado",
        "1. Caño cortado, biselado y agujereado (hoja P-07). Sacar la rebaba de ADENTRO y soplar.",
        "2. Medias cuplas 1\" y 1/2\" al caño (S13), a escuadra.",
        "3. Media cupla 1/4\" sobre el Ø11 de la tapa M10, por afuera (S13).",
        "4. Tapa M9 arriba y M10 abajo (S12).",
        "5. Planchuela centrada en la generatriz 270°, sobra 55 en cada punta (S11).",
        "## Prueba (obligatoria)",
        "Lleno de AGUA a 9 bar, 15 minutos: cero pérdidas. Nunca probar con aire. Secar soplando por dentro.",
        "## Montaje en el módulo",
        "PARADO, con la purga ABAJO: el agua y el aceite del compresor se juntan en M10.",
        "2 bulones M8 x 25 por los Ø9 de la planchuela y del fondo M2: cabeza ADENTRO, arandela Ø24 y sellador contra la chapa.",
        "Teflón en todas las roscas. Abrir la purga al final de cada día.",
        "## Qué va en la cupla de 1\"",
        "Niple 1\" x 50 → llave esférica 1\" manual → espiga 1\" → manguera 1\" hasta la espiga de la boquilla, que está soldada en el caño de salida (P-09).",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


@sheet
def pulmon_cano():
    pg = Page("P-07", None, "PULMÓN – CAÑO Ø89 x 3,5", "Cuerpo del pulmón", "Caño Ø89 x 3,5 (ya está)", "1", "1:2 / 1:1,2 / 4:1")
    s = 1 / 2
    x0, yc = 45, 70
    r = PU_OD / 2 * s; L = PU_L * s; ri = (PU_OD / 2 - PU_E) * s
    pg.rect(x0, yc - r, L, 2 * r, LW_VIS, fill=GRIS)
    pg.line((x0, yc - ri), (x0 + L, yc - ri), 0.25, dash="2 1"); pg.line((x0, yc + ri), (x0 + L, yc + ri), 0.25, dash="2 1")
    pg.axis((x0 - 8, yc), (x0 + L + 8, yc))
    for xe, sg in ((x0, 1), (x0 + L, -1)):
        for yy, sy in ((yc - r, 1), (yc + r, -1)):
            pg.line((xe, yy + sy * 3 * s), (xe + sg * 3 * s, yy), 0.4)
    xa, xb = x0 + 145 * s, x0 + 325 * s
    pg.circle((xa, yc), 15 * s, LW_VIS, fill="#fff"); pg.center((xa, yc), 15 * s, 3)
    pg.line((xb - 9 * s, yc - r), (xb - 9 * s, yc - r + 5), 0.3, dash="1 0.6")
    pg.line((xb + 9 * s, yc - r), (xb + 9 * s, yc - r + 5), 0.3, dash="1 0.6")
    pg.line((xb, yc - r - 4), (xb, yc - r + 7), LW_THIN, dash="4 1 1 1")
    pg.view_title((x0 + L / 2, 16), "VISTA DE COSTADO – mirando la generatriz 0°", "1:2")
    pg.hdim(x0, x0 + L, yc + r, yc + r, yc + r + 16, "360 ± 1  (puntas a escuadra)", above=False)
    pg.hdim(x0, xa, yc + r, yc, yc + r + 7, "145", above=False)
    pg.hdim(x0, xb, yc - r, yc - r, yc - r - 9, "325")
    pg.vdim(yc - r, yc + r, x0 + L, x0 + L, x0 + L + 9, "Ø88,9", above=False)
    pg.diam((xa, yc), 15 * s, -60, "Ø30 pasante en 0°", 14)
    pg.leader((xb, yc - r), (xb + 14, yc - r - 18), "Ø18 pasante en 90° (arriba en esta vista)", 2.9)
    pg.text((x0 + 2, yc - r - 6), "punta de ARRIBA", 3.0, "start", bold=True)
    pg.text((x0 + L + 20, yc + 2), "punta de ABAJO", 3.0, "start", bold=True)
    # corte con generatrices
    cx, cy = 100, 190
    s3 = 1 / 1.2
    R = PU_OD / 2 * s3; Ri = (PU_OD / 2 - PU_E) * s3
    pg.circle((cx, cy), R, LW_VIS, fill=GRIS); pg.circle((cx, cy), Ri, LW_VIS, fill="#fff")
    pg.center((cx, cy), R, 8)
    for ang, lab, anc in ((180, "0° – Ø30 (cupla 1\")", "end"), (90, "90° – Ø18 (cupla 1/2\")", "middle"), (270, "270° – planchuela", "middle")):
        a = math.radians(ang)
        A = (cx + (R + 1.5) * math.cos(a), cy - (R + 1.5) * math.sin(a)); B = (cx + (R + 10) * math.cos(a), cy - (R + 10) * math.sin(a))
        pg.line(A, B, 0.45, RED)
        tp = (cx + (R + 13) * math.cos(a), cy - (R + 14) * math.sin(a))
        pg.text(tp, lab, 3.1, anc, color=RED, bold=True)
    heading(pg, 40, 125, "CORTE – MARCAR 3 GENERATRICES (1:1,2)")
    pg.text((cx + R + 4, cy + 12), "Ø89 x 3,5", 2.9, "start")
    # detalle bisel
    dx, dy, k = 225, 160, 4.0
    heading(pg, 196, 128, "DETALLE – BISEL (4:1)")
    pg.text((196, 134), "en las 2 puntas", 2.9, "start", base="hanging")
    wall = PU_E * k
    pg.hatch_poly([(dx, dy + 2 * k), (dx + 2 * k, dy), (dx + wall, dy), (dx + wall, dy + 40), (dx, dy + 40)])
    pg.hdim(dx, dx + 2 * k, dy, dy, dy - 7, "2", size=2.8)
    pg.vdim(dy, dy + 2 * k, dx, dx, dx - 7, "2", size=2.8)
    pg.text((dx + 15, dy + 6), "45°", 3.0, "start")
    pg.hdim(dx, dx + wall, dy + 40, dy + 40, dy + 46, "3,5", size=2.8, above=False)
    pg.text((dx + wall + 3, dy + 22), "talón 1,5", 2.9, "start")
    pg.text((dx + 10, dy + 58), "por AFUERA", 3.0)
    rows = [["Ø30", "0°", "145 de la punta de ARRIBA", "media cupla 1\""],
            ["Ø18", "90°", "325 de la punta de ARRIBA", "media cupla 1/2\""]]
    table(pg, 20, 254, ["Agujero", "Generatriz", "Al centro, desde", "Para"], rows, [18, 22, 52, 34], 3.0)
    notas = [
        "## 1. Cortar",
        "Caño Ø89 x 3,5 (el que ya tenés). Cortarlo a 360 ± 1, puntas a escuadra.",
        "Aguanta de sobra: a 9 bar la pared trabaja a ≈ 12 MPa (el acero aguanta 20 veces más). Volumen ≈ 1,9 litros.",
        "## 2. Marcar",
        "3 generatrices a lo largo: 0°, 90° y 270° (90° entre cada una; la de 180° no se usa).",
        "Marcar con fibra cuál es la punta de ARRIBA: 145 y 325 se miden desde esa punta.",
        "## 3. Agujerear",
        "Ø30 en 0° y Ø18 en 90°, con mecha copa, perpendicular al eje.",
        "Sacar TODA la rebaba de ADENTRO y soplar: una viruta suelta tapa la boquilla o raya la llave.",
        "## 4. Preparar las cuplas",
        "Desbastar la base de cada media cupla en montura (1\" ≈ 4,8 de flecha; 1/2\" ≈ 2,1) para que apoye pareja.",
        "## 5. Biselar",
        "45° x 2 por afuera en las 2 puntas (queda talón de 1,5): ahí va el cordón S12 de las tapas.",
        "Soldar con poco amperaje y en tramos alternados: con 3,5 de pared se perfora fácil si te quedás quieto.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


@sheet
def pulmon_tapas():
    pg = Page("P-08", None, "PULMÓN – TAPAS M9 / M10 Y PLANCHUELA", "M9, M10, planchuela", "Chapa 1/4\" + planch. 2\"x1/4\"", "2 tapas + 1 planch.", "1:1 / 1:2")
    # tapas 1:1
    for i, (cx, tit) in enumerate(((70, "M9 – TAPA CIEGA (va ARRIBA)"), (190, "M10 – TAPA CON PURGA (va ABAJO)"))):
        cy = 85
        heading(pg, cx - 50, 18, tit)
        pg.text((cx - 50, 24), "1:1 – chapa 1/4\" (6,35), láser", 2.9, "start", base="hanging")
        pg.circle((cx, cy), 44.5, LW_VIS, fill=GRIS); pg.center((cx, cy), 44.5, 5)
        pg.diam((cx, cy), 44.5, 40, "Ø89", 10)
        if i == 1:
            pg.circle((cx, cy), 5.5, LW_VIS, fill="#fff")
            pg.diam((cx, cy), 5.5, -40, "Ø11 al centro", 46)
            pg.circle((cx, cy), 9, 0.3, "#555", dash="1.5 0.8")
            pg.text((cx, cy + 64), "media cupla 1/4\" a trazos: se suelda POR AFUERA (abajo)", 2.8)
            pg.text((cx, cy + 68.5), "sobre el Ø11, sin taparlo, ANTES de soldar la tapa al caño", 2.8)
        # perfil
        pg.rect(cx - 44.5, cy + 47, 89, 6.35, LW_VIS, fill=GRIS2)
        pg.vdim(cy + 47, cy + 53.35, cx + 44.5, cx + 44.5, cx + 52, "6,35", size=2.8, above=False)
    # planchuela 1:2
    s = 1 / 2
    px, py = 30, 200
    heading(pg, 30, 150, "PLANCHUELA 2\" x 1/4\" x 470 (1:2)")
    pg.rect(px, py - PL_W * s, PL_L * s, PL_W * s, LW_VIS, fill=GRIS)
    for d in (25, PL_L - 25):
        c = (px + d * s, py - PL_W / 2 * s)
        pg.circle(c, 4.5 * s * 1.0, LW_VIS, fill="#fff"); pg.center(c, 4.5 * s, 3)
    # zona del caño y tramos de soldadura
    pg.rect(px + 55 * s, py - PL_W * s - 4, PU_L * s, 3, 0.25, "#555", dash="2 1")
    pg.text((px + (55 + 180) * s, py - PL_W * s - 7), "contacto con el caño (360)", 2.8)
    for k_ in range(4):
        x_ = px + (55 + 25 + k_ * 103.3) * s
        pg.rect(x_, py + 1.2, 50 * s, 2.2, 0.2, RED, "#f3b3b3")
    pg.text((px + 235 * s, py + 9), "S11: 4 tramos de 50 de cada lado del caño (en rojo)", 2.9, color=RED)
    pg.hdim(px, px + PL_L * s, py, py, py + 18, "470", above=False)
    pg.hdim(px, px + 25 * s, py - PL_W * s, py - PL_W * s, py - PL_W * s - 12, "25", size=2.8)
    pg.hdim(px + (PL_L - 25) * s, px + PL_L * s, py - PL_W * s, py - PL_W * s, py - PL_W * s - 12, "25", size=2.8)
    pg.hdim(px, px + 55 * s, py, py, py + 9, "55", size=2.8, above=False)
    pg.vdim(py - PL_W * s, py, px, px, px - 8, "50,8")
    pg.diam((px + 25 * s, py - PL_W / 2 * s), 4.5 * s, -45, "2 x Ø9 centrados (25,4)", 14)
    notas = [
        "## Tapas M9 y M10",
        "Salen del láser (DXF M9 y M10). Desbarbar.",
        "M9 va ARRIBA (ciega). M10 va ABAJO (con Ø11 para la purga).",
        "En M10: soldar primero la media cupla 1/4\" por afuera sobre el Ø11, sin taparlo.",
        "Las 2 se apoyan PLANAS sobre la punta biselada del caño y se sueldan con S12 (hoja P-06).",
        "## Planchuela",
        "Planchuela 2\" x 1/4\" a 470, puntas a escuadra.",
        "2 agujeros Ø9 a 25 de cada punta, centrados en el ancho.",
        "Se suelda en la generatriz 270° del caño, centrada: sobra 55 en cada punta (los agujeros quedan afuera del caño).",
        "S11: filete a3, 4 tramos de 50 de cada lado, alternando para no torcer.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  P-09 BOQUILLA
@sheet
def boquilla():
    pg = Page("P-09", None, "BOQUILLA 1\" EN EL CAÑO DE SALIDA", "13 Boquilla + 14 codo", "Caño hierro negro 1\" roscado", "1 + codo + cupla", "1:1")
    x0, yc = 40, 52
    r = 33.4 / 2; ri = 26.6 / 2
    L = 105
    pg.rect(x0, yc - r, L, 2 * r, LW_VIS, fill=GRIS)
    pg.line((x0, yc - ri), (x0 + L, yc - ri), 0.25, dash="2 1"); pg.line((x0, yc + ri), (x0 + L, yc + ri), 0.25, dash="2 1")
    pg.axis((x0 - 6, yc), (x0 + L + 6, yc))
    for xe, sg in ((x0, 1), (x0 + L, -1)):
        for k_ in range(9):
            xx = xe + sg * (1 + k_ * 1.85)
            pg.line((xx, yc - r), (xx + sg * 0.9, yc - r + 1.6), 0.2); pg.line((xx, yc + r), (xx + sg * 0.9, yc + r - 1.6), 0.2)
    pg.view_title((x0 + L / 2, 16), "BOQUILLA – caño de hierro negro 1\"", "1:1")
    pg.hdim(x0, x0 + L, yc + r, yc + r, yc + r + 12, "105 ± 1", above=False)
    pg.hdim(x0, x0 + 17, yc - r, yc - r, yc - r - 7, "17", size=2.8)
    pg.hdim(x0 + L - 17, x0 + L, yc - r, yc - r, yc - r - 7, "17", size=2.8)
    pg.vdim(yc - r, yc + r, x0 + L, x0 + L, x0 + L + 9, "Ø33,4", above=False)
    pg.text((x0 + L + 22, yc - 4), "rosca R1\" en las 2 puntas", 3.0, "start")
    pg.text((x0 + L + 22, yc + 1), "(el caño es simétrico)", 2.9, "start")
    # montaje 1:1, corte horizontal por el eje
    ax, by = 64, 175                       # ax = eje del caño de salida
    heading(pg, 25, 96, "CÓMO QUEDA – corte por el eje de la boquilla (1:1)")
    for xw in (96,):
        pg.hatch_poly([(ax + xw, by - 55), (ax + 97.5, by - 55), (ax + 97.5, by + 55), (ax + xw, by + 55)])
    pg.line((ax - 96, by - 55), (ax - 96, by + 55), 0.25, dash="3 1.5")
    pg.axis((ax, by - 60), (ax, by + 62))
    pg.rect(ax + 21, by - r, L, 2 * r, LW_VIS, fill=GRIS)
    h = 21
    pg.poly([(ax + 38, by - h), (ax - h, by - h), (ax - h, by + 38), (ax + h, by + 38), (ax + h, by + h), (ax + 38, by + h)], LW_VIS, fill="#b7c3cf")
    xc0 = ax + 126 - 17
    pg.rect(xc0, by - 20, 40, 40, LW_VIS, fill="#b7c3cf")
    xe0 = xc0 + 23
    pg.rect(xe0 + 17, by - 19, 12, 38, LW_VIS, fill="#d9b25b")
    pg.rect(xe0 + 29, by - 15, 43, 30, LW_VIS, fill="#d9b25b")
    pg.rect(xe0 + 35, by - 19, 48, 38, 0.3, "#222", dash="2 1")
    pg.arrow((ax, by + 52), (0, 1), 3, BLUE)
    pg.line((ax, by + 39), (ax, by + 49), 0.5, BLUE)
    pg.text((ax, by + 60), "sopla abajo, a la boca del cartucho", 2.9, color=BLUE)
    pg.text((ax + 97.5 + 2, by - 58), "pared del caño M7", 2.9, "start")
    pg.text((ax - 30, by - 30), "ADENTRO del caño", 3.0, bold=True)
    pg.text((ax + 140, by - 30), "AFUERA", 3.0, bold=True)
    pg.hdim(ax, ax + 21, by - h, by - h, by - h - 8, "21", size=2.8)
    pg.hdim(ax + 21, ax + 96, by - r, by - r, by - h - 8, "75 adentro", size=2.8)
    pg.hdim(ax + 97.5, ax + 126, by + r, by + r, by + 30, "28,5 afuera", size=2.8, above=False)
    pg.weld((ax + 98, by - r - 0.3), (ax + 114, by - 44), "S10", "a1,5 a la vuelta, por AFUERA")
    pg.leader((xc0 + 20, by + 20), (xc0 + 10, by + 40), "cupla 1\"", 2.9)
    pg.leader((xe0 + 50, by + 15), (xe0 + 40, by + 44), "espiga 1\" + manguera 1\" al pulmón", 2.9)
    pg.text((ax - 25, by - 46), "codo de ADENTRO centrado en el eje,", 2.8, "start")
    pg.text((ax - 25, by - 42), "arriba de la tuerca de la araña", 2.8, "start")
    notas = [
        "## Pedirlo hecho",
        "Caño de hierro negro de 1\" (el común de gas/agua). Pedirlo en la casa de sanitarios CORTADO a 105 y ROSCADO en las 2 puntas: no hay que roscar nada.",
        "Rosca R1\" (la común de los accesorios), unos 17 mm en cada punta.",
        "## Armar (en el banco, caño M7 todavía suelto)",
        "1. Enroscar el codo de 1\" en una punta, con teflón y bien apretado. Esa es la punta de ADENTRO.",
        "2. Pasar la boquilla por el Ø34 del caño M7 desde ADENTRO (entra por la punta de abajo del caño): quedan 28,5 afuera.",
        "3. Girarla hasta que el codo mire A PLOMO hacia abajo y quede centrado en el eje del caño.",
        "4. Puntear y soldar S10 por AFUERA a la vuelta, continuo.",
        "## Afuera",
        "Cupla 1\" + espiga 1\" con teflón. De ahí, manguera 1\" con 2 abrazaderas hasta la espiga de la llave esférica del pulmón.",
        "## Altura",
        "El eje queda a 75 de la placa: la salida del codo queda 8 arriba de la tapita de la tuerca de la araña.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  P-10 ARAÑA
HEX_AF, HEX_L, CAP = 19.05, 38.0, 30.0        # tuerca de unión 1/2" W: 3/4" entre caras x 38
HEX_AC = HEX_AF * 2 / math.sqrt(3)            # 22 entre puntas
NUT_BAJO = HEX_L - 25.4 - 3.2                 # 9,4 asoma por debajo de la placa
BR_A, BR_B, R_TIP = 85.0, 83.5, 95.75          # brazos contra caras / contra puntas; punta a 95,75 del eje


def hexagono(pg, c, af, s, fill=GRIS2, w=0.4):
    R = af / math.sqrt(3) * s                 # radio a las puntas
    pts = [(c[0] + R * math.cos(math.radians(30 + 60 * i)), c[1] - R * math.sin(math.radians(30 + 60 * i))) for i in range(6)]
    pg.poly(pts, w, fill=fill)


@sheet
def arania():
    pg = Page("P-10", None, "ARAÑA: BRAZOS Y TUERCA CIEGA", "M12 M13 Brazos + 9 Tuerca ciega", "Chapa 1/4\" (láser) + tuerca 1/2\" W", "4 brazos + 1 tuerca", "1:1 / 1,6:1 / 1:2")
    bx, by = 30, 50
    heading(pg, 30, 18, "M12 / M13 – BRAZOS (1:1), LÁSER: 2 de 85 y 2 de 83,5")
    pg.rect(bx, by, BR_A, 25.4, LW_VIS, fill=GRIS)
    pg.hdim(bx, bx + BR_A, by + 25.4, by + 25.4, by + 34, "M12: 85 (x2) / M13: 83,5 (x2)", above=False)
    pg.vdim(by, by + 25.4, bx, bx, bx - 7, "25,4")
    pg.rect(bx + 90, by, 6.35, 25.4, LW_VIS, fill=GRIS2)
    pg.hdim(bx + 90, bx + 96.35, by + 25.4, by + 25.4, by + 34, "6,35", size=2.8, above=False)
    pg.text((bx + 38.75, by + 12.7), "chapa 1/4\" – va DE CANTO", 2.9)
    k = 1.6
    cx, ytop = 210, 44
    heading(pg, 168, 18, "9 – TUERCA DE UNIÓN 1/2\" W + TAPA (1,6:1)")
    pg.text((168, 24), "se compra en la bulonería: no se tornea", 2.9, "start", base="hanging")
    ra, rs, H = HEX_AC / 2 * k, HEX_AC / 4 * k, HEX_L * k
    pg.rect(cx - CAP / 2 * k, ytop - 3.2 * k, CAP * k, 3.2 * k, LW_VIS, fill=GRIS)
    pg.rect(cx - ra, ytop, 2 * ra, H, LW_VIS, fill=GRIS2)
    pg.line((cx - rs, ytop), (cx - rs, ytop + H), 0.3); pg.line((cx + rs, ytop), (cx + rs, ytop + H), 0.3)
    pg.line((cx - 6.35 * k, ytop), (cx - 6.35 * k, ytop + H), 0.25, dash="1.5 0.8")
    pg.line((cx + 6.35 * k, ytop), (cx + 6.35 * k, ytop + H), 0.25, dash="1.5 0.8")
    pg.axis((cx, ytop - 10), (cx, ytop + H + 5))
    for sg in (-1, 1):
        x_ = cx + sg * ra
        pg.poly([(x_, ytop), (x_ + sg * 2.4, ytop), (x_, ytop + 2.4)], 0.2, RED, "#f3b3b3")
    pg.vdim(ytop, ytop + H, cx - ra, cx - ra, cx - ra - 8, "38")
    pg.vdim(ytop - 3.2 * k, ytop, cx - CAP / 2 * k, cx - CAP / 2 * k, cx - ra - 18, "3,2", size=2.8)
    pg.hdim(cx - ra, cx + ra, ytop + H, ytop + H, ytop + H + 7, "3/4\" = 19 entre caras (22 entre puntas)", size=2.8, above=False)
    pg.leader((cx + CAP / 2 * k - 2, ytop - 3.2 * k), (cx + 32, ytop - 14), "TAPA: chapa 1/8\" de 30 x 30", 2.9)
    pg.leader((cx + 6.35 * k, ytop + H * 0.55), (cx + 32, ytop + H * 0.55 + 6), "rosca 1/2\" W pasante (de fábrica)", 2.9)
    pg.weld((cx + ra + 0.5, ytop + 1), (cx + 30, ytop + 14), "S17", "cordón continuo")
    pg.text((cx, ytop + H + 15), "ARRIBA = lado de la tapa (adentro del caño)", 2.9, bold=True)
    # araña adentro del caño, vista de abajo 1:2
    k = 0.5
    ax, ay = 85, 200
    heading(pg, 25, 132, "ARMADO ADENTRO DEL CAÑO M7 – vista de abajo (1:2)")
    pg.circle((ax, ay), 97.5 * k, 0.4, fill=GRIS)
    pg.circle((ax, ay), 96 * k, 0.4, fill="#fff")
    pg.circle((ax, ay), 88 * k, 0.25, "#555", dash="2 1")
    for a in range(4):
        ang = math.radians(a * 90)
        r0 = HEX_AF / 2 if a % 2 == 0 else HEX_AC / 2
        w = 3.175 * k
        A = (ax + r0 * k * math.cos(ang), ay - r0 * k * math.sin(ang)); B = (ax + R_TIP * k * math.cos(ang), ay - R_TIP * k * math.sin(ang))
        nx_, ny_ = -math.sin(ang) * w, -math.cos(ang) * w
        pg.poly([(A[0] + nx_, A[1] + ny_), (B[0] + nx_, B[1] + ny_), (B[0] - nx_, B[1] - ny_), (A[0] - nx_, A[1] - ny_)], 0.4, fill=GRIS2)
    hexagono(pg, (ax, ay), HEX_AF, k)
    pg.center((ax, ay), 95 * k, 4)
    lx = ax + 62
    pg.leader((ax + 30 * k, ay - 1), (lx, ay - 30), "M12 de 85: contra las CARAS de la tuerca", 2.9)
    pg.leader((ax + 1, ay - 40 * k), (lx, ay - 40), "M13 de 83,5: contra las PUNTAS", 2.9)
    pg.leader((ax + 64 * k, ay + 64 * k), (lx, ay + 34), "caño M7 Ø195 x 1,5", 2.9)
    pg.leader((ax - 62 * k, ay + 62 * k), (lx, ay + 44), "Ø176 de la placa (abajo, a trazos)", 2.9)
    pg.hdim(ax, ax + R_TIP * k, ay + 2, ay + 2, ay + 56, "95,75 punta al eje (0,25 de luz con el caño)", size=2.8, above=False)
    pg.weld((ax + 89.5 * k, ay - 1.6), (lx, ay - 16), "S9", "brazo–caño: a3, por adentro")
    pg.weld((ax + 6, ay + 1.6), (lx, ay + 14), "S8", "brazo–tuerca: a3")
    notas = [
        "## Brazos",
        "Salen del láser en chapa 1/4\" (DXF M12 y M13): 2 de 85 x 25,4 y 2 de 83,5 x 25,4. Ya no hace falta planchuela.",
        "Por qué 2 medidas: la tuerca es hexagonal. Los de 85 (M12) van contra 2 CARAS y los de 83,5 (M13) contra 2 PUNTAS. Las 4 puntas tocan la pared del caño y contra la tuerca queda ≈ 1,25 de luz, que llena la soldadura S8.",
        "## Tuerca ciega (sin torno)",
        "Tuerca de unión (acople) 1/2\" Whitworth: hexagonal, 3/4\" entre caras, unos 38 de largo, rosca de punta a punta. Sirve una de 19 a 21 entre caras y de 35 a 50 de largo. Tapa de chapa 1/8\" de 30 x 30 soldada arriba, cordón CONTINUO (S17).",
        "Antes de soldar la tapa, enroscar un bulón 1/2\" W hasta la mitad: protege la rosca de las salpicaduras.",
        "## Armado (en el banco, caño M7 parado sobre una chapa plana)",
        f"1. Calzar la tuerca centrada con la varilla puesta, con la tapa al ras de arriba de los brazos: asoma {fmt(HEX_L - 25.4, 1)} por ABAJO de la punta del caño ({fmt(NUT_BAJO, 1)} por abajo de la placa: pasa por el Ø176).",
        "2. Los 4 brazos de canto, en cruz, con su canto de abajo al ras de la punta de abajo del caño: así apoyan sobre la placa.",
        "3. Escuadrar la varilla a 90° en 2 direcciones. Puntear, sacar la varilla y soldar S8 y S9 alternando, desde abajo.",
        "4. Probar la varilla a mano: tiene que entrar hasta la tapa sin forzar.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg
# =====================================================================================================  P-11 VARILLA Y CUELGUE
@sheet
def varilla():
    pg = Page("P-11", None, "VARILLA 1/2\" W Y CUELGUE DEL CARTUCHO", "Varilla + cuelgue", "Varilla roscada 1/2\" W", "1", "1:3 / 1:5")
    s = 1 / 3
    x0, yc = 30, 45
    pg.rect(x0, yc - 6.35 * s, 660 * s, 12.7 * s, LW_VIS, fill=GRIS)
    for k_ in range(0, 660, 12):
        pg.line((x0 + k_ * s, yc - 6.35 * s), (x0 + (k_ + 6) * s, yc + 6.35 * s), 0.12)
    pg.rect(x0, yc - 6.35 * s - 0.6, 32 * s, 12.7 * s + 1.2, 0.5, RED)
    pg.view_title((x0 + 110, 16), "10 – VARILLA ROSCADA 1/2\" WHITWORTH (1:3)", None)
    pg.hdim(x0, x0 + 660 * s, yc + 6.35 * s, yc + 6.35 * s, yc + 14, "660 ± 1", above=False)
    pg.hdim(x0, x0 + 32 * s, yc - 8 * s, yc - 8 * s, yc - 10, "32", size=2.8)
    pg.leader((x0 + 32 * s, yc - 3), (x0 + 30, yc - 14), "marca de pintura: hasta acá entra en la tuerca ciega", 2.9)
    pg.text((x0 + 660 * s + 3, yc), "puntas repasadas 1 x 45°", 2.9, "start")
    # cuelgue 1:5
    s2 = 1 / 5
    cx, yp = 95, 95                                  # yp = cara de abajo de la placa (y=1800)
    def Y(y): return yp + (1800 - y) * s2
    heading(pg, 25, 66, "CÓMO CUELGA EL CARTUCHO – corte (1:5)")
    pg.rect(cx - 225 * s2, Y(1803.2), 450 * s2, 3.2 * s2 + 0.3, 0.4, fill="#888")        # placa
    pg.text((cx - 225 * s2 - 2, Y(1801)), "placa M4", 2.9, "end")
    pg.rect(cx - HEX_AC / 2 * s2, Y(1828.6), HEX_AC * s2, HEX_L * s2, 0.4, fill=GRIS2)   # tuerca ciega
    pg.rect(cx - CAP / 2 * s2, Y(1831.8), CAP * s2, 3.2 * s2 + 0.2, 0.3, fill=GRIS)
    pg.rect(cx - 162.5 * s2, Y(1800), 325 * s2, 600 * s2, 0.5, fill="#f3efe0")          # cartucho
    pg.rect(cx - 107.5 * s2, Y(1800), 215 * s2, 600 * s2 - 3, 0.3, fill="#fff")
    for k_ in range(19):
        xx = cx - 162.5 * s2 + 1.5 + k_ * 3.5
        if abs(xx - cx) > 107.5 * s2:
            pg.line((xx, Y(1798)), (xx, Y(1202)), 0.15, "#b59b5a")
    pg.rect(cx - 162.5 * s2, Y(1203), 325 * s2, 3 * s2 + 0.4, 0.4, fill="#888")
    pg.rect(cx - 8 * s2, Y(1812.6), 16 * s2, 660 * s2, 0.4, fill=GRIS)                 # varilla
    pg.rect(cx - 30 * s2, Y(1200), 60 * s2, 5 * s2 + 0.3, 0.3, fill="#333")             # goma
    pg.rect(cx - 15 * s2, Y(1195), 30 * s2, 3 * s2 + 0.3, 0.3, fill="#999")             # arandela
    pg.rect(cx - 10 * s2, Y(1192), 20 * s2, 14 * s2, 0.4, fill="#999")                   # mariposa
    pg.poly([(cx - 10 * s2, Y(1190)), (cx - 34 * s2, Y(1176)), (cx - 30 * s2, Y(1170)), (cx - 10 * s2, Y(1180))], 0.4, fill="#999")
    pg.poly([(cx + 10 * s2, Y(1190)), (cx + 34 * s2, Y(1176)), (cx + 30 * s2, Y(1170)), (cx + 10 * s2, Y(1180))], 0.4, fill="#999")
    pg.mtext((cx + 4, Y(1560)), ["cartucho", "Ø325 x 600", "boca Ø215", "ARRIBA"], 2.9)
    pg.hdim(cx - 162.5 * s2, cx + 162.5 * s2, Y(1200), Y(1200), Y(1150), "Ø325", above=False, size=3.0)
    pg.vdim(Y(1800), Y(1200), cx + 162.5 * s2, cx + 162.5 * s2, cx + 162.5 * s2 + 8, "600", size=3.0, above=False)
    pg.leader((cx + 30 * s2, Y(1180)), (cx + 55, Y(1130)), "mariposa 1/2\" W + arandela + goma Ø60x5: A MANO", 2.9)
    pg.leader((cx + 16 * s2, Y(1810)), (cx + 55, Y(1880)), "tuerca ciega (P-10)", 2.9)
    pg.leader((cx + 107.5 * s2, Y(1799)), (cx + 55, Y(1840)), "junta del cartucho contra la placa: baja ≈ 2", 2.9)
    pg.text((cx - 4, Y(1400)), "varilla 1/2\" W", 2.8, "end", rot=-90)
    # cartucho: cómo pedirlo
    rows = [["Medidas", "Ø325 x 600, boca Ø215 interior"], ["Boca (arriba)", "abierta, junta de goma o PU"],
            ["Fondo (abajo)", "cerrado, agujero central Ø14 (medido)"], ["Medio filtrante", "poliéster para polvo (mejor PTFE)"]]
    heading(pg, 175, 112, "11 – CARTUCHO: CÓMO PEDIRLO")
    table(pg, 175, 120, ["Dato", "Pedir así"], rows, [32, 80], 3.0)
    rows2 = [["Mariposa", "tuerca mariposa 1/2\" W de acero"], ["Goma", "arandela Ø60 x 5, agujero Ø13"],
             ["Arandela", "plana 1/2\""]]
    heading(pg, 175, 168, "12 – MARIPOSA, GOMA Y ARANDELA")
    table(pg, 175, 176, ["Pieza", "Pedir así"], rows2, [32, 80], 3.0)
    notas = [
        "## Varilla",
        "Varilla roscada 1/2\" Whitworth (12 hilos por pulgada), zincada, a 660 ± 1. Pasa por el agujero Ø14 del fondo del cartucho. Repasar las 2 puntas 1 x 45° para que entre bien en la tuerca.",
        "Marcar con pintura a 32 de una punta: es lo que entra en la tuerca ciega.",
        "## Poner el cartucho (desde el túnel)",
        "1. Cartucho apoyado en la rampa con la varilla adentro.",
        "2. Enroscar la varilla en la tuerca ciega hasta la marca.",
        "3. Subir el cartucho centrado, poner goma, arandela y mariposa.",
        "4. Apretar A MANO hasta que la junta baje ≈ 2 mm. Sin herramientas.",
        "## Sacarlo",
        "Turbina apagada, aire cortado, purga abierta. Sostener el cartucho, sacar la mariposa: baja ≈ 80 y queda en la rampa.",
        "Meter la mano por arriba del cartucho, desenroscar la varilla (15 vueltas) y sacar todo por la boca, inclinado.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  P-12 PATA Y PIE
@sheet
def pata():
    pg = Page("P-12", None, "PATA 40x40 Y PIE REGULABLE", "27 Pata + 28 pie (M11)", "Caño 40x40x1,6 + chapa 1/4\"", "4 patas + 4 pies", "1:8 / 1:1")
    s = 1 / 8
    x0, y0 = 28, 50
    L = 1766.85 * s
    pg.rect(x0, y0, L, 40 * s, LW_VIS, fill=GRIS)
    pg.view_title((x0 + L / 2, 16), "27 – PATA (las 2 de ADELANTE, con agujeros)", "1:8")
    for d in (863.65, 1663.65):
        c = (x0 + d * s, y0 + 20 * s)
        pg.circle(c, 4.5 * s * 2, 0.4, fill="#fff"); pg.center(c, 3, 2)
    pg.hdim(x0, x0 + L, y0 + 40 * s, y0 + 40 * s, y0 + 19, "1766,85  (corte a escuadra las 2 puntas)", above=False)
    pg.hdim(x0, x0 + 863.65 * s, y0, y0, y0 - 6, "863,65", size=3.0)
    pg.hdim(x0, x0 + 1663.65 * s, y0, y0, y0 - 13, "1663,65", size=3.0)
    pg.text((x0, y0 + 9), "ABAJO (pie)", 2.9, "start")
    pg.text((x0 + L, y0 + 9), "ARRIBA", 2.9, "end")
    pg.text((x0 + L / 2, y0 + 28), "2 x Ø9 PASANTES (las 2 caras) centrados en la cara que mira al TÚNEL – las 2 patas de atrás SIN agujeros", 3.0)
    pg.text((x0 + L / 2, y0 + 33), "quedan a 900 y 1700 del piso con el pie regulado en 30", 2.9)
    # pie 1:1
    px, py = 50, 120
    heading(pg, 30, 98, "M11 – PIE (1:1) – chapa 1/4\", láser – x4")
    pg.rect(px, py, 60, 50, LW_VIS, fill=GRIS)
    pg.rect(px + 10, py, 40, 40, 0.3, "#555", dash="2 1")
    pg.circle((px + 30, py + 20), 6.5, LW_VIS, fill="#fff"); pg.center((px + 30, py + 20), 6.5, 3)
    pg.hdim(px, px + 60, py + 50, py + 50, py + 58, "60", above=False)
    pg.vdim(py, py + 50, px, px, px - 7, "50")
    pg.vdim(py, py + 20, px + 60, px + 60, px + 68, "20", above=False, size=3.0)
    pg.diam((px + 30, py + 20), 6.5, -35, "Ø13", 22)
    pg.text((px + 30, py - 5), "este canto AL RAS de la cara de afuera de la pata", 2.9, color=RED)
    pg.text((px + 30, py + 30), "pata (a trazos)", 2.6, color="#555")
    # pie armado, corte 1:1
    ax, ay = 210, 200
    heading(pg, 160, 98, "PIE ARMADO – corte (1:1)")
    pg.hatch_poly([(ax - 20, ay - 60), (ax - 18.4, ay - 60), (ax - 18.4, ay), (ax - 20, ay)])
    pg.hatch_poly([(ax + 18.4, ay - 60), (ax + 20, ay - 60), (ax + 20, ay), (ax + 18.4, ay)])
    pg.hatch_poly([(ax - 20, ay), (ax + 30, ay), (ax + 30, ay + 6.35), (ax - 20, ay + 6.35)], ang=-45)
    pg.rect(ax - 9.5, ay - 10, 19, 10, 0.4, fill="#b7c3cf")                 # tuerca soldada
    pg.rect(ax - 6, ay - 22, 12, 60 + 6.35 - 10, 0.4, fill=GRIS)            # bulón
    pg.rect(ax - 9.5, ay + 6.35, 19, 10, 0.4, fill="#b7c3cf")               # contratuerca
    pg.rect(ax - 9.5, ay + 30, 19, 8, 0.4, fill="#777")                     # cabeza
    pg.rect(ax - 15, ay + 38, 30, 6, 0.4, fill="#333")                      # taco
    pg.line((ax - 40, ay + 44), (ax + 50, ay + 44), 0.5)
    pg.text((ax + 52, ay + 45), "piso", 2.8, "start")
    pg.leader((ax + 9.5, ay - 5), (ax + 40, ay - 22), "tuerca M12 soldada al pie (3 puntos)", 2.8)
    pg.leader((ax + 9.5, ay + 11), (ax + 46, ay + 14), "contratuerca M12", 2.8)
    pg.leader((ax + 9.5, ay + 34), (ax + 46, ay + 30), "bulón M12 x 60, cabeza abajo", 2.8)
    pg.leader((ax + 15, ay + 41), (ax + 46, ay + 40), "taco de goma Ø30 x 6", 2.8)
    pg.vdim(ay + 6.35, ay + 44, ax - 20, ax - 20, ax - 28, "≈ 30 regulación", size=2.8)
    pg.weld((ax - 20, ay - 1), (ax - 45, ay - 16), "S16", "a3, 3 lados")
    pg.text((ax + 30, ay - 40), "pata 40x40x1,6", 2.8, "start")
    notas = [
        "## Patas (x4)",
        "Caño 40x40x1,6 a 1766,85, las 2 puntas a escuadra (3 patas por barra de 6 m).",
        "Las 2 de ADELANTE (las del túnel) llevan 2 agujeros Ø9 pasantes. Las 2 de atrás, sin agujeros.",
        "En el marco del túnel NO se agujerea antes: se agujerea EN OBRA pasando la mecha por la pata, con el módulo arrimado y nivelado.",
        "## Pies (x4)",
        "1. Soldar la tuerca M12 sobre el M11, centrada en el Ø13 (3 puntos).",
        "2. Soldar el M11 a la punta de ABAJO de la pata (S16), con el canto de 60 AL RAS de la cara de afuera. Si sobresale, choca con el marco del túnel.",
        "3. Bulón M12 x 60 desde abajo con la contratuerca y el taco de goma.",
        "## Arriba",
        "La punta de arriba queda al ras de ARRIBA de la placa M4: 1803,2 del piso con los pies en 30.",
        "Patas a los laterales: S14, filete a1,5, tramos de 30 cada 200.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


# =====================================================================================================  P-13 TURBINA
@sheet
def turbina():
    pg = Page("P-13", None, "T1 – CAÑO DE LA TURBINA (sobre su tapa)", "T1 Caño turbina", "Caño Ø195 x 1,5 (resto del M7)", "1", "1:4 / 1:2")
    k = 1 / 4
    cx, cy = 70, 95
    pg.view_title((cx, 16), "TAPA DE LA TURBINA vista de ARRIBA", "1:4")
    pg.circle((cx, cy), 170 * k, LW_VIS, fill="#d7dde3")
    pg.circle((cx, cy), 97.5 * k, LW_VIS, fill=GRIS)
    pg.circle((cx, cy), 96 * k, 0.3, fill="#d7dde3")
    pg.circle((cx, cy), 75 * k, LW_VIS, fill="#fff")
    pg.center((cx, cy), 175 * k, 3)
    pg.diam((cx, cy), 170 * k, 40, "Ø340 tapa de la turbina (ya está)", 14)
    pg.diam((cx, cy), 97.5 * k, -25, "caño T1 Ø195 x 1,5", 40)
    pg.diam((cx, cy), 75 * k, 5, "Ø150 boca de chupar (ya está)", 50)
    pg.weld((cx + 97.5 * k * 0.7071, cy + 97.5 * k * 0.7071), (cx + 62, cy + 52), "S18", "a1,5 a la vuelta, por afuera")
    # corte 1:2
    s = 1 / 2
    bx, by = 110, 248
    heading(pg, 25, 152, "CORTE POR EL EJE (1:2)")
    pg.rect(bx - 120 * s, by, 240 * s, 3, 0.3, fill="#888")
    pg.rect(bx - 75 * s, by - 0.2, 150 * s, 3.4, 0.2, "#fff", fill="#fff")
    pg.text((bx - 120 * s - 2, by + 1.5), "tapa", 2.8, "end")
    for sg in (-1, 1):
        x_ = bx + sg * 96.75 * s
        pg.rect(x_ - 0.5, by - 88 * s, 1.0, 88 * s, 0.2, fill="#555")
        pg.rect(x_ + sg * 3 - 1.2, by - 88 * s - 30 * s, 2.4, 90 * s, 0.2, fill="#222")
    pg.arrow((bx, by - 40 * s), (0, -1), 2.4, BLUE)
    pg.text((bx, by + 10), "chupa por el Ø150", 2.8, color=BLUE)
    pg.vdim(by - 88 * s, by, bx + 115 * s, bx + 115 * s, bx + 115 * s + 6, "≈ 88", size=2.8, above=False)
    pg.vdim(by - 88 * s, by - 28 * s, bx - 115 * s, bx - 115 * s, bx - 115 * s - 6, "60", size=2.8)
    pg.hdim(bx - 97.5 * s, bx + 97.5 * s, by - 88 * s, by - 88 * s, by - 88 * s - 22, "Ø195", size=2.8)
    pg.leader((bx + 100 * s, by - 70 * s), (bx + 35, by - 75), "manguera Ø200 + abrazadera", 2.7)
    pg.weld((bx + 97.5 * s, by - 0.3), (bx + 40, by + 18), "S18", "a1,5 a la vuelta")
    notas = [
        "## Qué es",
        "El pedazo que sobra del caño Ø195 (≈ 88, hoja P-05) va PARADO sobre la tapa de la turbina, centrado sobre la boca Ø150.",
        "La manguera Ø200 agarra 60 con abrazadera; quedan ≈ 28 libres arriba de la soldadura.",
        "## Antes de soldar",
        "Fijarse que la tapa sea de CHAPA DE ACERO (el imán se pega). Si es de fundición o aluminio NO se suelda: cortar una tapa nueva igual en el láser (Ø340, Ø150 y los mismos agujeros de bulones; pasame la posición de los agujeros).",
        "Sacar la tapa de la turbina para soldar: el calor no tiene que llegar al rotor ni al motor.",
        "## Soldar",
        "Marcar el centro, presentar el caño a escuadra y puntear en 4 lugares. S18: cordón continuo por afuera, poco amperaje (1,5 de pared), alternando lados.",
        "Que no quede cordón adentro del Ø150: el aire entra por ahí.",
        "## Por qué Ø150 no molesta",
        "Es la boca original de la turbina: el caño y la manguera más grandes solo bajan la pérdida.",
    ]
    pg.frame(notas, notas_x=NX)
    return pg


def all_pages():
    return [f() for f in SHEETS]
