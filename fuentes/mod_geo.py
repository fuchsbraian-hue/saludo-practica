# GEOMETRÍA DEL MÓDULO DE RECUPERACIÓN CON CARTUCHO PARADO (uno por boca del túnel, turbina arriba) – rev. E (11/12/2026)
# rev. E: caja JUSTA para 1 cartucho Ø325: 450 de ancho (antes 800). Boca 450 x 1070 = 0,48 m2: con ≈ 900 m3/h que deja
# pasar un cartucho Ø325x600 (≈ 10 m2, SUPUESTO) entra a ≈ 0,5 m/s (cabinas de polvo: 0,3–0,6 m/s). Cuello centrado
# sobre el cartucho; la base de la turbina sale en voladizo a la derecha sobre el bastidor.
# rev. D: el cajón va PLEGADO (laterales con pestañas hacia adentro, fondo y frente con pestañas) y se une con puntos MIG
# sobre las pestañas + sellador, en vez de cordones en esquina. Fondo, rampa y frente tapan los cantos de los laterales (802,5).
# rev. C (07/12/2026)
# Reemplaza a los 2 kits acostados por boca. El pulso (boquilla, pulmón, EV, manguera 1") es el del kit rev. B
# girado 90° (mismas piezas y medidas); la araña va soldada ARRIBA de la placa y el buje es ciego.
# Marco del módulo (mm):
#   x = profundidad: x=0 plano del frente (contra la chapa del túnel), fondo: cara interior x=450, de afuera 451,25
#   y = altura desde el piso del galpón (boca del túnel de 730 a 1800)
#   z = ancho: z=0 cara interior del lateral IZQUIERDO (mirando desde el túnel), z=800 la del derecho
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit_geo as K
from desarrollos import Pieza, write_dxf, rect
from kit_geo import (T, TP, HOLE, DUC_OD, DUC_ID, DUC_FLAT, BAR_W, BAR_T, HUB_D, HUB_L, ROD_L, ROD_IN, CART_D, CART_DI, CART_L,
                     P1_OD, P1_ID, CODO_A, ROSCA, XP, X_NOZ0, X_NOZ1, NOZ_L, PU_OD, PU_E, PU_L, TAPA_T, PL_W, PL_T, PL_L,
                     T_CUP1, T_ENT, KG_ACERO, _box, _cyl, _poly)

# ----------------------------------------------------------------- caja
DEP, XI = 451.25, 450.0          # profundidad por fuera / cara interior del fondo
W, ZC, XC = 450.0, 225.0, 225.0  # ancho interior (= boca), eje del cartucho (62,5 libres a cada lado del Ø325)
YB0, YB1 = 730.0, 1800.0         # boca (450 x 1070)
YP0 = 1800.0                     # placa del cartucho: cara de abajo (lado sucio) = borde de arriba de la boca
YPT = YP0 + TP                   # 1803,2 cara de arriba (cámara limpia)
YR = 2000.0                      # techo: cara de abajo
YRT = YR + T                     # 2001,25
ANG = 45.0                       # rampa a 45° hacia la boca
TR = T * math.sqrt(2)            # 1,77 corrimiento vertical de la cara de abajo de la rampa
L_RAMPA = round(XI * math.sqrt(2), 1)    # 636,4: de la boca hasta la cara de adentro del fondo
YF0 = YB0 + XI                   # 1180: la rampa llega al fondo (cara de arriba)
YFM = YB0 - TR + DEP             # 1179,48: esquina de afuera rampa/fondo (línea de molde)
H_FONDO = YR - YFM               # 820,52 fondo por fuera, hasta abajo del techo
H_FRENTE = YR - YPT              # 196,8
LAT = [(0, YB0), (XI, YF0), (XI, YR), (0, YR)]   # lateral (x, y): apoya en la rampa, adentro del fondo y abajo del techo
RAMPA = [(0, YB0), (XI, YF0), (XI, YF0 - TR), (0, YB0 - TR)]

# ----------------------------------------------------------------- rev. D: plegados (SUPUESTO K 0,45 y r interior = t)
FL = 20.0                        # pestañas (medidas por fuera)
FLF = 30.0                       # pestaña de abajo del fondo: va por DEBAJO de la rampa
GAP_FL = 3.5                     # luz de las pestañas de fondo y frente contra las de los laterales
WX = W + 2 * T                   # 802,5: fondo, rampa, frente y techo tapan los cantos de los laterales
NOTCH = T + FL + GAP_FL          # 24,75: recorte de las pestañas de fondo y frente en cada punta
K_PL, R_PL = 0.45, T
def dpl(ang, t=T, r=R_PL):
    """Del molde (por fuera) a la línea de pliegue en el plano, para un pliegue de 'ang' grados."""
    a = math.radians(ang)
    return math.tan(a / 2) * (r + t) - a * (r + K_PL * t) / 2
D90, D45 = dpl(90), dpl(45)      # 1,077 y 0,324

# ----------------------------------------------------------------- salida a la turbina
ZS = ZC                          # cuello de salida en el techo: centrado sobre el cartucho
CUE_H = 100.0                    # alto del cuello Ø182
CUE_FLAT = DUC_FLAT              # 567,84 (igual que el ducto del kit)

# ----------------------------------------------------------------- araña (arriba de la placa) y varilla
BAR_R1 = HOLE / 2 + 25.0         # 113: cada brazo apoya 25 sobre la placa
BAR_L = BAR_R1 - HUB_D / 2       # 97
Y_BAR = (YPT, YPT + BAR_W)       # 1803,2 a 1828,6
Y_HUB = (Y_BAR[1] - HUB_L, Y_BAR[1])     # 1783,6 a 1828,6 (asoma 16,4 abajo de la placa)
HUB_FONDO = 13.0                 # buje CIEGO: rosca útil 32 (macho de fondo) + 13 (mecha Ø14 x 36 + punta, piso ≥ 4,8)
Y_ROD = (Y_HUB[1] - HUB_FONDO - ROD_L, Y_HUB[1] - HUB_FONDO)   # 1155,6 a 1815,6
Y_CART = (YP0 - CART_L, YP0)     # 1200 a 1800

# ----------------------------------------------------------------- pulso (piezas del kit rev. B giradas)
YC_K = K.YC                      # 256,05: eje de la boquilla en el kit
def MY(z): return YP0 - z        # z del kit -> y del módulo
def MZ(y): return ZC + (y - YC_K)   # y del kit -> z del módulo
Y_NOZ = MY(K.Z_NOZ)              # 1918,2 eje de la boquilla
ZP = MZ(K.YP)                    # 273,95 eje del pulmón
Y_PU = (MY(K.ZPU[1]), MY(K.ZPU[0]))     # 1385 a 1745
Y_TB = Y_PU[0] - TAPA_T          # 1378,65 cara de abajo de la tapa de abajo
Y_BOLT = tuple(MY(z) for z in K.Z_BOLT)  # 1775 y 1355
Y_CUP1 = MY(K.Z_CUP1)            # 1600
Y_ENT = MY(K.Z_ENT)              # 1420
X_FON0 = DEP - T                 # 450

# ----------------------------------------------------------------- estructura
TU = 40.0                        # caño 40x40x1,6
Z_PL = (-T - TU, -T)             # patas del lado izquierdo
Z_PR = (W + T, W + T + TU)       # patas del lado derecho
X_PF, X_PB = (0.0, TU), (DEP - TU, DEP)
Y_PIE = (30.0, 36.35)            # planchuela del pie (1/4") – 30 de regulación
PIE, PIE_X = 60.0, 50.0           # pie 50 (prof.) x 60: canto al ras de AFUERA de la pata; con 60 x 60 chocaba con el marco del túnel
Y_PATA = (Y_PIE[1], YRT)         # 36,35 a 2001,25
PATA_L = round(Y_PATA[1] - Y_PATA[0], 1)    # 1964,9
Y_BAST = (YRT, YRT + TU)         # bastidor de la turbina arriba del techo
ZB0 = 340.0                      # base de la turbina de z 340 a 791,25 (cuadrada 451,25): voladizo de 300 a la derecha
ZB1 = ZB0 + DEP
BASE_T = TP
Y_BASE = (Y_BAST[1], Y_BAST[1] + BASE_T)
BAST_L1 = round(DEP + ZB0 - Z_PL[0], 2)    # 832,5 largueros (a lo ancho, con el voladizo)
BAST_L2 = round(DEP - 2 * TU, 2)            # 371,25 travesaños
Y_FIJ = (900.0, 1700.0)          # agujeros Ø9 de las patas de adelante para atornillar al túnel

KG_TUBO40 = 1.86                 # kg/m caño 40x40x1,6


# ----------------------------------------------------------------- piezas del kit giradas
NMAP = {8: 10, 10: 11, 11: 12, 12: 13, 13: 14, 14: 15, 15: 16, 16: 17, 17: 18, 18: 19, 19: 20, 20: 21, 21: 22, 24: 25, 25: 26}

def _rot(it):
    """Gira un ítem del kit rev. B al marco del módulo: x igual, y = 1800 - z, z = 400 + (y - 256,05)."""
    n = NMAP[it["n"]]
    ax = it["axis"]
    if it["shape"] == "box":
        x0, x1, y0, y1, z0, z1 = it["bbox"]
        nax = {"x": "x", "y": "z", "z": "y"}[ax]
        holes = []
        for hp, hq, hr in it["holes"]:
            if ax == "x": holes.append((MZ(hq), MY(hp), hr))      # (z, y) -> (z', y')
            elif ax == "z": holes.append((hp, MZ(hq), hr))        # (x, y) -> (x, z')
            else: holes.append((hp, MY(hq), hr))                  # (x, z) -> (x, y')
        b = _box(it["name"], it["grupo"], x0, x1, MY(z1), MY(z0), MZ(y0), MZ(y1), nax, holes=holes)
    else:
        a, bb_ = it["ab"]; cp, cq = it["c"]
        if ax == "z": b = _cyl(it["name"], it["grupo"], "y", MY(bb_), MY(a), cp, MZ(cq), it["r"], it.get("ri"))
        elif ax == "x": b = _cyl(it["name"], it["grupo"], "x", a, bb_, MZ(cq), MY(cp), it["r"], it.get("ri"))
        else: b = _cyl(it["name"], it["grupo"], "z", MZ(a), MZ(bb_), cp, MY(cq), it["r"], it.get("ri"))
    b["n"] = n
    return b


def items(con_manguera=True):
    I = []
    def add(n, it): it["n"] = n; I.append(it); return it
    # chapa
    add(1, _poly("M1 lateral izq", "chapa", -T, 0, LAT)); I[-1]["axis"] = "z"
    add(1, _poly("M1 lateral der", "chapa", W, W + T, LAT)); I[-1]["axis"] = "z"
    for z0, z1, lado in ((0, FL - T, "izq"), (W - FL + T, W, "der")):     # pestañas de los laterales (hacia adentro)
        add(1, _poly(f"M1 pestaña rampa {lado}", "chapa", z0, z1,
                     [(0, YB0), (XI - T, YF0 - T), (XI - T, YF0 - T + TR), (0, YB0 + TR)])); I[-1]["axis"] = "z"
        add(1, _box(f"M1 pestaña fondo {lado}", "chapa", XI - T, XI, YF0 - T, YR - T, z0, z1, "x"))
        add(1, _box(f"M1 pestaña techo {lado}", "chapa", T, XI, YR - T, YR, z0, z1, "y"))
        add(1, _box(f"M1 pestaña frente {lado}", "chapa", T, 2 * T, YPT, YR - T, z0, z1, "x"))
    add(2, _box("M2 fondo", "chapa", XI, DEP, YFM, YR, -T, W + T, "x",
                holes=[(ZC, Y_NOZ, 17.0)] + [(ZP, y, 4.5) for y in Y_BOLT]))
    add(2, _box("M2 pestaña de arriba", "chapa", DEP - FL, XI, YR - T, YR, -T + NOTCH, W + T - NOTCH, "y"))
    u = FLF / math.sqrt(2)
    add(2, _poly("M2 pestaña de abajo", "chapa", -T, W + T,
                 [(DEP - u, YFM - u), (DEP, YFM), (DEP, YFM - TR), (DEP - u, YFM - u - TR)])); I[-1]["axis"] = "z"
    add(3, _poly("M3 rampa", "chapa", -T, W + T, RAMPA)); I[-1]["axis"] = "z"
    add(4, _box("M4 placa", "placa", 0, XI, YP0, YPT, 0, W, "y", holes=[(XC, ZC, HOLE / 2)]))
    add(5, _box("M5 frente superior", "chapa", 0, T, YPT, YR, -T, W + T, "x"))
    for y0 in (YPT, YR - T):
        add(5, _box("M5 pestaña", "chapa", T, FL, y0, y0 + T, -T + NOTCH, W + T - NOTCH, "y"))
    add(6, _box("M6 techo", "chapa", 0, DEP, YR, YRT, -T, W + T, "y", holes=[(XC, ZS, HOLE / 2)]))
    add(7, _cyl("M7 cuello", "ducto", "y", YRT, YRT + CUE_H, XC, ZS, DUC_OD / 2, DUC_ID / 2))
    # araña arriba de la placa
    r0, r1 = HUB_D / 2, BAR_R1
    for s in (-1, 1):
        add(8, _box("Brazo araña x", "araña", *sorted((XC + s * r0, XC + s * r1)), *Y_BAR, ZC - BAR_T / 2, ZC + BAR_T / 2, "x"))
        add(8, _box("Brazo araña z", "araña", XC - BAR_T / 2, XC + BAR_T / 2, *Y_BAR, *sorted((ZC + s * r0, ZC + s * r1)), "z"))
    add(9, _cyl("Buje araña", "araña", "y", *Y_HUB, XC, ZC, HUB_D / 2))
    # piezas del kit giradas
    for it in K.items(turbina_manguera=False):
        if it["n"] in NMAP:
            I.append(_rot(it))
    for it in I:                       # la varilla del módulo es la del buje ciego (Y_ROD)
        if it["n"] == 10: it["ab"] = Y_ROD
    # purga en la tapa de ABAJO (el pulmón ahora está parado)
    add(23, _cyl("Media cupla 1/4\"", "fitting", "y", Y_TB - 17, Y_TB + 0.5, XP, ZP, 9))
    add(24, _box("Llave purga", "bronce", XP - 11, XP + 11, Y_TB - 57, Y_TB - 17, ZP - 11, ZP + 11, "y"))
    add(24, _box("Palanca purga", "palanca", XP + 11, XP + 60, Y_TB - 42, Y_TB - 36, ZP - 4, ZP + 4, "x"))
    # estructura
    for xs in (X_PF, X_PB):
        for zs in (Z_PL, Z_PR):
            add(27, _box("Pata 40x40", "pata", *xs, *Y_PATA, *zs, "y"))
            xm, zm = sum(xs) / 2, sum(zs) / 2
            px = (0.0, PIE_X) if xs is X_PF else (DEP - PIE_X, DEP)
            add(28, _box("Pie 50x60", "pata", *px, *Y_PIE, zm - PIE / 2, zm + PIE / 2, "y", holes=[(xm, zm, 6.5)]))
            add(28, _cyl("Nivelador M12", "bulon", "y", 0, Y_PIE[0], xm, zm, 6))
            add(28, _cyl("Taco nivelador", "goma", "y", 0, 6, xm, zm, 15))
    for xs in (X_PF, X_PB):
        add(29, _box("Larguero bastidor", "pata", *xs, *Y_BAST, Z_PL[0], ZB1, "z"))
    for zs in ((ZB0, ZB0 + TU), Z_PR, (ZB1 - TU, ZB1)):
        add(29, _box("Travesaño bastidor", "pata", X_PF[1], X_PB[0], *Y_BAST, *zs, "x"))
    add(30, _box("M8 base turbina", "placa", 0, DEP, *Y_BASE, ZB0, ZB1, "y"))
    if con_manguera:
        add(31, _cyl("Manguera Ø180", "manguera", "y", YRT + CUE_H - 60, YRT + CUE_H + 180, XC, ZS, 97, 90))
        add(32, _cyl("Abrazadera Ø180", "abraz", "y", YRT + CUE_H - 40, YRT + CUE_H - 26, XC, ZS, 99.5))
    return I


def move(it, dx=0, dy=0, dz=0):
    """Copia desplazada (para la explosionada). Polígonos en eje z: pts = (x, y)."""
    if it["shape"] == "poly" and it["axis"] == "z":
        d = dict(it); a, b = it["ab"]
        d["ab"] = (a + dz, b + dz); d["pts"] = [(p + dx, q + dy) for p, q in it["pts"]]
        return d
    return K.move(it, dx, dy, dz)


# ----------------------------------------------------------------- piezas planas (DXF)
def piezas():
    P = []
    # M1 LATERAL: líneas de pliegue (molde corrido D90 hacia adentro) + 4 pestañas de FL; alivios de r+t en las esquinas
    d, w, rl = D90, FL - D90, R_PL + T
    s2 = math.sqrt(2)
    P0 = (0, YB0 + d * s2); P1 = (XI - d, YF0 + d * s2 - d); P2 = (XI - d, YR - d); P3 = (T + d, YR - d)
    P4 = (T + d, YPT); P5 = (0, YPT)
    def along(A, B, k):                              # punto a k mm de A hacia B
        L = math.dist(A, B); return (A[0] + (B[0] - A[0]) * k / L, A[1] + (B[1] - A[1]) * k / L)
    def tira(A, B, n):                               # pestaña rectangular sobre la línea A-B, hacia la normal n
        return [A, (A[0] + n[0] * w, A[1] + n[1] * w), (B[0] + n[0] * w, B[1] + n[1] * w), B]
    T01 = (P0, along(P1, P0, rl)); T12 = (along(P1, P2, rl), along(P2, P1, rl))
    T23 = (along(P2, P3, rl), along(P3, P2, rl)); T34 = (along(P3, P4, rl), along(P4, P3, rl))
    lat = (tira(*T01, (1 / s2, -1 / s2)) + [P1] + tira(*T12, (1, 0)) + [P2] + tira(*T23, (0, 1)) + [P3]
           + tira(*T34, (-1, 0)) + [P4, P5])
    p = Pieza("M1", "Lateral", "BWG18 1.25mm", T, 2, "4 pestañas de 20 a 90° HACIA ADENTRO: 1 izq. + 1 der. (plegar al revés)")
    p.loops.append(lat)
    p.bends += [T01, T12, T23, T34]
    p.dims = dict(panel=(XI, YR - YB0), pestaña=FL)
    P.append(p)
    # M2 FONDO: pestaña de abajo 30 a 45° (por debajo de la rampa) + panel + pestaña de arriba 20 a 90° hacia adentro
    v1 = FLF - D45; v2 = v1 + H_FONDO - D45 - D90; v3 = v2 + FL - D90
    p = Pieza("M2", "Fondo", "BWG18 1.25mm", T, 1, "Visto desde AFUERA. Abajo 45° y arriba 90°, las dos HACIA ADENTRO")
    p.loops.append([(0, 0), (WX, 0), (WX, v2), (WX - NOTCH, v2), (WX - NOTCH, v3), (NOTCH, v3), (NOTCH, v2), (0, v2)])
    p.bends += [((0, v1), (WX, v1)), ((NOTCH, v2), (WX - NOTCH, v2))]
    # visto desde afuera (desde atrás): u = W + T - z ; v = v1 + (y - YFM) - D45
    p.circles += [(W + T - ZC, v1 + Y_NOZ - YFM - D45, 17.0)] + [(W + T - ZP, v1 + y - YFM - D45, 4.5) for y in Y_BOLT]
    p.dims = dict(v1=v1, v2=v2, v3=v3)
    P.append(p)
    p = Pieza("M3", "Rampa", "BWG18 1.25mm", T, 1, "Plana, va a 45° (tapa los cantos de los laterales)")
    p.loops.append(rect(WX, L_RAMPA)); P.append(p)
    p = Pieza("M4", "Placa del cartucho", 'Chapa 3.2mm (1-8 pulg)', TP, 1, "Agujero Ø176")
    n = FL + 1.0                                     # muescas atrás: pasan las pestañas del fondo de los laterales
    p.loops.append([(0, 0), (W, 0), (W, XI - 2.5), (W - n, XI - 2.5), (W - n, XI), (n, XI), (n, XI - 2.5), (0, XI - 2.5)])
    p.circles.append((ZC, XC, HOLE / 2)); P.append(p)
    # M5 FRENTE: pestaña de abajo (apoya en la placa) + panel + pestaña de arriba (abajo del techo), 90° hacia adentro
    v1 = FL - D90; v2 = v1 + H_FRENTE - 2 * D90; v3 = v2 + FL - D90
    p = Pieza("M5", "Frente superior", "BWG18 1.25mm", T, 1, "2 pestañas de 20 a 90° hacia adentro")
    p.loops.append([(NOTCH, 0), (WX - NOTCH, 0), (WX - NOTCH, v1), (WX, v1), (WX, v2), (WX - NOTCH, v2), (WX - NOTCH, v3),
                    (NOTCH, v3), (NOTCH, v2), (0, v2), (0, v1), (NOTCH, v1)])
    p.bends += [((NOTCH, v1), (WX - NOTCH, v1)), ((NOTCH, v2), (WX - NOTCH, v2))]
    p.dims = dict(v1=v1, v2=v2, v3=v3)
    P.append(p)
    p = Pieza("M6", "Techo", "BWG18 1.25mm", T, 1, "Agujero Ø176 de la salida")
    p.loops.append(rect(W + 2 * T, DEP)); p.circles.append((ZS + T, XC, HOLE / 2)); P.append(p)
    p = Pieza("M7", "Cuello de salida", "BWG18 1.25mm", T, 1, "Rolar a Ø182 ext.")
    p.loops.append(rect(round(CUE_FLAT, 1), CUE_H)); P.append(p)
    p = Pieza("M8", "Base de la turbina", 'Chapa 3.2mm (1-8 pulg)', TP, 1, "Agujerear a medida de la turbina")
    p.loops.append(rect(DEP, round(ZB1 - ZB0, 2))); P.append(p)
    p = Pieza("M9", "Tapa pulmon ciega", 'Chapa 6.35mm (1-4 pulg)', 6.35, 1, "Disco Ø89")
    p.circles.append((44.5, 44.5, 44.5)); P.append(p)
    p = Pieza("M10", "Tapa pulmon con purga", 'Chapa 6.35mm (1-4 pulg)', 6.35, 1, "Disco Ø89 con Ø11 al centro")
    p.circles += [(44.5, 44.5, 44.5), (44.5, 44.5, 5.5)]; P.append(p)
    p = Pieza("M11", "Pie", 'Chapa 6.35mm (1-4 pulg)', 6.35, 4, "50x60, Ø13 a 20 de un canto de 60 (ese canto va al ras de afuera de la pata)")
    p.loops.append(rect(PIE_X, PIE)); p.circles.append((TU / 2, PIE / 2, 6.5)); P.append(p)
    return P


def pesos():
    ar = lambda l: abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(l, l[1:] + l[:1]))) / 2
    pz = {q.cod: q for q in piezas()}
    return {
        "M1": ar(pz["M1"].loops[0]) * T * KG_ACERO,
        "M2": ar(pz["M2"].loops[0]) * T * KG_ACERO,
        "M3": WX * L_RAMPA * T * KG_ACERO,
        "M4": (W * XI - math.pi * (HOLE / 2) ** 2) * TP * KG_ACERO,
        "M5": ar(pz["M5"].loops[0]) * T * KG_ACERO,
        "M6": ((W + 2 * T) * DEP - math.pi * (HOLE / 2) ** 2) * T * KG_ACERO,
        "M7": CUE_FLAT * CUE_H * T * KG_ACERO,
        "M8": DEP * (ZB1 - ZB0) * BASE_T * KG_ACERO,
        "tapa": math.pi * 44.5 ** 2 * 6.35 * KG_ACERO,
        "pie": PIE * PIE_X * 6.35 * KG_ACERO,
        "brazo": BAR_L * BAR_W * BAR_T * KG_ACERO,
        "buje": math.pi * 16 ** 2 * HUB_L * KG_ACERO,
        "pata": KG_TUBO40 * PATA_L / 1000,
        "bastidor": KG_TUBO40 * (2 * BAST_L1 + 2 * BAST_L2) / 1000,
        "boquilla": 2.50 * NOZ_L / 1000,
        "caño3": 11.29 * PU_L / 1000,
        "planchuela": 2.53 * PL_L / 1000,
    }


def write_dxfs(folder):
    os.makedirs(folder, exist_ok=True)
    out = []
    for p in piezas():
        p.normalize()
        fn = p.fname()
        write_dxf(p, os.path.join(folder, fn))
        x0, y0, x1, y1 = p.size()
        out.append((fn, x1 - x0, y1 - y0))
    return out


if __name__ == "__main__":
    print(f"rampa {L_RAMPA}  fondo {H_FONDO}  frente {H_FRENTE:.2f}  boquilla y {Y_NOZ:.2f}  pulmón z {ZP:.2f} y {Y_PU}")
    print(f"buje {Y_HUB}  varilla {Y_ROD}  cartucho {Y_CART}  brazo {BAR_L}  pata {PATA_L}  bastidor {BAST_L1}/{BAST_L2}")
    tot = 0
    for k, v in pesos().items(): print(f"{k:10s} {v:6.2f} kg")
    its = items()
    print("ítems", len(its), sorted({i['n'] for i in its}))
    if len(sys.argv) > 1:
        for r in write_dxfs(sys.argv[1]): print(r)
