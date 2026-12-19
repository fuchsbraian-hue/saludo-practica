# GEOMETRÍA EXACTA DEL KIT DE ASPIRACIÓN Y RECUPERACIÓN (tipo JF, como la foto) – revisión B (06/12/2026)
# Marco de la pieza (mm):
#   x = profundidad desde la BOCA (x=0) hacia el fondo (+)      -> fondo: cara de afuera x = 451,25
#   y = altura desde el piso (y=0)                               -> techo: cara de afuera y = 512,1
#   z = a lo largo de la boca, desde la cara interior de la PLACA (z=0) hacia la punta del embudo (z=1000)
#       la placa va de z=-3,2 a 0 y el ducto sale hacia z negativo (-3,2 a -203,2)
# Plegado: K = 0,45 y r interior = t (SUPUESTO, ver taller.md) -> verificar con un recorte.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import linea_data as _L          # solo para que queden en el path cabina_data / desarrollos
from desarrollos import Pieza, write_dxf, rect

# ----------------------------------------------------------------- materiales
T = 1.25            # chapa BWG 18 (1,25)  SAE 1010 laminada en frío
TP = 3.2            # chapa 1/8" (3,2)     placa del cartucho
KF, RI = 0.45, 1.25
BA = math.pi / 2 * (RI + KF * T)          # 2,847  arco desarrollado de un pliegue a 90°
OSSB = RI + T                             # 2,5    retroceso exterior
BD = 2 * OSSB - BA                        # 2,153  descuento por pliegue (medidas por fuera)

# ----------------------------------------------------------------- cajón
DEP = 451.25        # profundidad por fuera (boca -> cara de afuera del fondo)
H = 512.1           # alto total por fuera (piso + techo)
HF = H - T          # 510,85: alto de la L (piso+fondo) por fuera; el techo apoya arriba del fondo
LB = 1000.0         # largo de la boca
LF = 650.0          # largo del fondo (lado recto -> cara de afuera de la diagonal)
XC, YC = 225.0, H / 2      # eje del cartucho / ducto: a 225 de la boca, 256,05 del piso
DIAG = math.hypot(DEP, LB - LF)          # 571,07 largo de la tapa diagonal
ANG_BOCA = math.degrees(math.atan2(DEP, LB - LF))   # 52,2° entre la diagonal y el plano de la boca
NX, NZ = (LB - LF) / DIAG, DEP / DIAG    # normal hacia afuera de la diagonal (en x,z)

# K1 en L: piso + fondo, un pliegue
K1_A = DEP - OSSB                        # 448,75 tramo recto del piso
K1_B = HF - OSSB                         # 508,35 tramo recto del fondo
K1_L = K1_A + BA + K1_B                  # 959,95 largo desarrollado
K1_P = K1_A + BA / 2                     # 450,17 línea de pliegue desde el borde de la boca

# ----------------------------------------------------------------- placa, ducto, araña, varilla
HOLE = 176.0        # agujero de la placa (el ducto apoya en la corona Ø176–Ø182)
DUC_OD, DUC_L = 182.0, 200.0
DUC_ID = DUC_OD - 2 * T                  # 179,5
DUC_FLAT = math.pi * (DUC_OD - T)        # 567,84 desarrollo (fibra media)
ZD0, ZD1 = -TP, -TP - DUC_L              # ducto: -3,2 a -203,2
Z_NOZ = -TP - 115.0                      # eje de la boquilla: a 115 de la cara de afuera de la placa (-118,2)
BAR_W, BAR_T = 25.4, 6.35                # brazos de la araña: planchuela 1"x1/4" DE CANTO
HUB_D, HUB_L = 32.0, 45.0                # buje: redondo Ø32 x 45 roscado M16 pasante
BAR_L = 73.5                             # (179,5/2 - 16) = 73,75 -> 73,5
Z_BAR = (ZD0 - BAR_W, ZD0)               # -28,6 a -3,2
Z_HUB = (ZD0 - BAR_W, ZD0 - BAR_W + HUB_L)   # -28,6 a 16,4 (asoma 16,4 hacia el cartucho)
ROD_L, ROD_IN = 660.0, 40.0              # varilla M16 x 660, entra 40 en el buje
Z_ROD = (Z_HUB[1] - ROD_IN, Z_HUB[1] - ROD_IN + ROD_L)  # -23,6 a 636,4
CART_D, CART_DI, CART_L = 325.0, 215.0, 600.0

# ----------------------------------------------------------------- boquilla (caño 1" sch40) y codos
P1_OD, P1_ID = 33.4, 26.6
CODO_A, ROSCA = 38.0, 17.0               # codo 1" maleable: centro a cara 38, rosca que entra 17
XP = DEP + 6.35 + 88.9 / 2               # 502,05 eje del pulmón (planchuela 1/4" + radio del caño)
X_NOZ0 = XC + CODO_A - ROSCA             # 246  punta de adentro del caño
X_NOZ1 = XP - CODO_A + ROSCA             # 481,05 punta de afuera
NOZ_L = X_NOZ1 - X_NOZ0                  # 235

# ----------------------------------------------------------------- pulmón
PU_OD, PU_E = 88.9, 5.49                 # caño 3" sch40
PU_L = 360.0
YP = 130.0                               # eje del pulmón (para que la salida de la EV quede a la altura de la boquilla)
ZPU = (55.0, 55.0 + PU_L)                # 55 a 415
TAPA_T = 6.35
PL_W, PL_T, PL_L = 50.8, 6.35, 470.0     # planchuela 2"x1/4" x 470
ZPL = (0.0, PL_L)
Z_BOLT = (25.0, PL_L - 25.0)             # agujeros Ø9 / M8 a 25 de cada punta (fuera del caño)
T_CUP1 = 145.0                           # cupla 1" (EV): a 145 de la punta del lado de la placa
T_PURGA = PU_L / 2                       # purga 1/4" abajo al centro
T_ENT = PU_L - 35.0                      # entrada 1/2" de costado (hacia afuera) a 35 de la otra punta
Z_CUP1, Z_PURGA, Z_ENT = ZPU[0] + T_CUP1, ZPU[0] + T_PURGA, ZPU[0] + T_ENT

KG_ACERO = 7.85e-6   # kg/mm³


def _box(name, grupo, x0, x1, y0, y1, z0, z1, axis, holes=None, perfil=""):
    if axis == "z": ab, p, q = (z0, z1), (x0, x1), (y0, y1)
    elif axis == "y": ab, p, q = (y0, y1), (x0, x1), (z0, z1)
    else: ab, p, q = (x0, x1), (z0, z1), (y0, y1)
    return dict(name=name, perfil=perfil, shape="box", axis=axis, ab=ab, p=p, q=q, holes=holes or [], grupo=grupo,
                bbox=(x0, x1, y0, y1, z0, z1))
def _cyl(name, grupo, axis, a, b, cp, cq, r, ri=None, perfil=""):
    return dict(name=name, perfil=perfil, shape="cyl", axis=axis, ab=(a, b), c=(cp, cq), r=r, ri=ri, grupo=grupo)
def _poly(name, grupo, a, b, pts, perfil=""):
    return dict(name=name, perfil=perfil, shape="poly", axis="y", ab=(a, b), pts=pts, holes=[], grupo=grupo)

TRAP = [(0, 0), (DEP, 0), (DEP, LF), (0, LB)]                  # planta del piso / techo (x, z)
DIAG_PTS = [(0, LB), (DEP, LF), (DEP + T * NX, LF + T * NZ), (T * NX, LB + T * NZ)]


def items(turbina_manguera=True):
    """Ítems 3D (para isométricas y vistas). Cada uno con 'n' = número de la lista de piezas."""
    I = []
    def add(n, it): it["n"] = n; I.append(it); return it
    add(1, _poly("K1 piso", "chapa", 0, T, TRAP))
    add(1, _box("K1 fondo", "chapa", DEP - T, DEP, T, HF, 0, LF, "x"))
    add(2, _poly("K2 techo", "chapa", HF, H, TRAP))
    add(3, _poly("K3 diagonal", "chapa", 0, H, DIAG_PTS))
    add(4, _box("K4 placa", "placa", 0, DEP, 0, H, -TP, 0, "z", holes=[(XC, YC, HOLE / 2)]))
    add(5, _cyl("K5 ducto", "ducto", "z", ZD1, ZD0, XC, YC, DUC_OD / 2, DUC_ID / 2))
    r0, r1 = HUB_D / 2, DUC_ID / 2
    for s in (-1, 1):
        add(6, _box("Brazo araña h", "araña", *sorted((XC + s * r0, XC + s * r1)), YC - BAR_T / 2, YC + BAR_T / 2, *Z_BAR, "x"))
        add(6, _box("Brazo araña v", "araña", XC - BAR_T / 2, XC + BAR_T / 2, *sorted((YC + s * r0, YC + s * r1)), *Z_BAR, "y"))
    add(7, _cyl("Buje araña", "araña", "z", *Z_HUB, XC, YC, HUB_D / 2))
    add(8, _cyl("Varilla M16", "varilla", "z", *Z_ROD, XC, YC, 8))
    add(9, _cyl("Contratuerca M16", "varilla", "z", Z_HUB[1], Z_HUB[1] + 13, XC, YC, 13.5))
    add(10, _cyl("Cartucho", "cartucho", "z", 0, CART_L, XC, YC, CART_D / 2, CART_DI / 2))
    add(11, _cyl("Arandela goma", "goma", "z", CART_L, CART_L + 5, XC, YC, 30))
    add(11, _cyl("Perilla M16", "perilla", "z", CART_L + 5, CART_L + 38, XC, YC, 30))
    add(12, _cyl("Boquilla 1\"", "aire", "x", X_NOZ0, X_NOZ1, Z_NOZ, YC, P1_OD / 2, P1_ID / 2))
    for x in (XC, XP):     # codos 1" (interior y exterior), salida hacia +z
        sx = 1 if x == XC else -1
        add(13, _cyl("Codo 1\" a", "fitting", "x", *sorted((x - sx * 20, x + sx * CODO_A)), Z_NOZ, YC, 20))
        add(13, _cyl("Codo 1\" b", "fitting", "z", Z_NOZ - 20, Z_NOZ + CODO_A, x, YC, 20))
    # pulmón
    add(14, _cyl("Pulmón caño 3\"", "pulmon", "z", *ZPU, XP, YP, PU_OD / 2, PU_OD / 2 - PU_E))
    add(15, _cyl("Tapa K6 a", "pulmon", "z", ZPU[0] - TAPA_T, ZPU[0], XP, YP, 44.5))
    add(15, _cyl("Tapa K6 b", "pulmon", "z", ZPU[1], ZPU[1] + TAPA_T, XP, YP, 44.5))
    add(16, _box("Planchuela pulmón", "pulmon", DEP, DEP + PL_T, YP - PL_W / 2, YP + PL_W / 2, *ZPL, "x",
                 holes=[(z, YP, 4.5) for z in Z_BOLT]))
    ytop = YP + PU_OD / 2
    add(17, _cyl("Media cupla 1\"", "fitting", "y", ytop - 2.5, ytop + 25, XP, Z_CUP1, 20))
    add(18, _cyl("Niple 1\"", "fitting", "y", ytop + 25 - ROSCA, ytop + 25 + 16 + ROSCA, XP, Z_CUP1, P1_OD / 2))
    y_ev = ytop + 25 + 16                                  # cara de entrada de la EV: 215,5
    add(19, _box("Electroválvula", "ev", XP - 42, XP + 42, y_ev, y_ev + 80, Z_CUP1 - 55, Z_CUP1 + 40, "y"))
    add(19, _box("Bobina EV", "bobina", XP - 22, XP + 22, y_ev + 80, y_ev + 130, Z_CUP1 - 25, Z_CUP1 + 20, "y"))
    add(20, _cyl("Espiga EV", "bronce", "z", Z_CUP1 - 100, Z_CUP1 - 55, XP, YC, 15))
    add(20, _cyl("Espiga codo", "bronce", "z", Z_NOZ + CODO_A, Z_NOZ + CODO_A + 43, XP, YC, 15))
    add(21, _cyl("Manguera 1\"", "manguera1", "z", Z_NOZ + CODO_A + 8, Z_CUP1 - 63, XP, YC, 19, 12.7))
    add(22, _cyl("Media cupla 1/4\"", "fitting", "y", YP - PU_OD / 2 - 15, YP - PU_OD / 2 + 2, XP, Z_PURGA, 9))
    add(23, _box("Llave purga", "bronce", XP - 11, XP + 11, YP - PU_OD / 2 - 55, YP - PU_OD / 2 - 15, Z_PURGA - 11, Z_PURGA + 11, "y"))
    add(23, _box("Palanca purga", "palanca", XP + 11, XP + 60, YP - PU_OD / 2 - 40, YP - PU_OD / 2 - 34, Z_PURGA - 4, Z_PURGA + 4, "x"))
    xs = XP + PU_OD / 2
    add(24, _cyl("Media cupla 1/2\"", "fitting", "x", xs - 2, xs + 20, Z_ENT, YP, 13.5))
    add(24, _cyl("Espiga 1/2\"", "bronce", "x", xs + 20, xs + 55, Z_ENT, YP, 9))
    add(25, _cyl("Bulón M8 a", "bulon", "x", DEP - T - 5.5, DEP + PL_T + 9, Z_BOLT[0], YP, 6.5))
    add(25, _cyl("Bulón M8 b", "bulon", "x", DEP - T - 5.5, DEP + PL_T + 9, Z_BOLT[1], YP, 6.5))
    if turbina_manguera:
        add(26, _cyl("Manguera Ø180", "manguera", "z", ZD1 - 260, ZD1 + 60, XC, YC, 97, 90))
        add(27, _cyl("Abrazadera Ø180", "abraz", "z", ZD1 + 22, ZD1 + 36, XC, YC, 99.5))
    return I


def move(it, dx=0, dy=0, dz=0):
    """Copia desplazada de un ítem (para la explosionada)."""
    d = dict(it); ax = it["axis"]
    D = {"x": dx, "y": dy, "z": dz}
    if it["shape"] == "box":
        x0, x1, y0, y1, z0, z1 = it["bbox"]
        nb = _box(it["name"], it["grupo"], x0 + dx, x1 + dx, y0 + dy, y1 + dy, z0 + dz, z1 + dz, ax, holes=it["holes"])
        d.update({k: nb[k] for k in ("ab", "p", "q", "bbox")})
        return d
    a, b = it["ab"]; d["ab"] = (a + D[ax], b + D[ax])
    if it["shape"] == "cyl":
        cp, cq = it["c"]
        d["c"] = {"z": (cp + dx, cq + dy), "x": (cp + dz, cq + dy), "y": (cp + dx, cq + dz)}[ax]
    else:   # poly en eje y: pts = (x, z)
        d["pts"] = [(p + dx, q + dz) for p, q in it["pts"]]
    return d


# ----------------------------------------------------------------- piezas planas (DXF)
def piezas():
    P = []
    p = Pieza("K1", "Cuerpo piso-fondo en L", "BWG18 1,25", T, 1,
              "Plegar 90° (r int 1,25). Ala del piso 451,25 por fuera, fondo 510,85 por fuera")
    p.loops.append([(0, 0), (K1_L, 0), (K1_L, LF), (K1_P + BA / 2, LF), (0, LB)])
    p.bends.append(((K1_P, 0), (K1_P, LF)))
    u_h = K1_A + BA + (YP - OSSB)
    p.circles += [(u_h, z, 4.5) for z in Z_BOLT]
    P.append(p)
    p = Pieza("K2", "Techo", "BWG18 1,25", T, 1, "Plana. Apoya arriba del borde del fondo")
    p.loops.append(list(TRAP)); P.append(p)
    p = Pieza("K3", "Tapa diagonal embudo", "BWG18 1,25", T, 1, "Plana")
    p.loops.append(rect(round(DIAG, 1), H)); P.append(p)
    p = Pieza("K4", "Placa del cartucho", 'Chapa 1-8in 3,2', TP, 1, "Agujero Ø176 para el ducto")
    p.loops.append(rect(DEP, H)); p.circles.append((XC, YC, HOLE / 2)); P.append(p)
    p = Pieza("K5", "Ducto", "BWG18 1,25", T, 1, "Rolar a Ø182 ext.")
    p.loops.append(rect(round(DUC_FLAT, 1), DUC_L)); p.circles.append((round(DUC_FLAT / 2, 2), 115.0, 17.0)); P.append(p)
    p = Pieza("K6", "Tapa pulmon", 'Chapa 1-4in 6,35', 6.35, 2, "Disco Ø89")
    p.circles.append((44.5, 44.5, 44.5))
    P.append(p)
    return P


def pesos():
    """kg aproximados de lo que se fabrica (para la lista)."""
    a_trap = DEP * (LB + LF) / 2
    return {
        "K1": (a_trap + LF * HF) * T * KG_ACERO,
        "K2": a_trap * T * KG_ACERO,
        "K3": DIAG * H * T * KG_ACERO,
        "K4": (DEP * H - math.pi * (HOLE / 2) ** 2) * TP * KG_ACERO,
        "K5": DUC_FLAT * DUC_L * T * KG_ACERO,
        "K6": math.pi * 44.5 ** 2 * 6.35 * KG_ACERO,
        "brazo": BAR_L * BAR_W * BAR_T * KG_ACERO,
        "buje": math.pi * 16 ** 2 * HUB_L * KG_ACERO,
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
    print(f"BA {BA:.3f}  BD {BD:.3f}  K1 desarrollo {K1_L:.2f}  pliegue a {K1_P:.2f}")
    print(f"diag {DIAG:.2f}  ang boca {ANG_BOCA:.1f}  ducto flat {DUC_FLAT:.2f}  boquilla {NOZ_L:.2f}  XP {XP:.2f}")
    print(f"varilla z {Z_ROD}  buje {Z_HUB}  EV entrada y {YP + PU_OD / 2 + 41:.1f}")
    for k, v in pesos().items(): print(f"{k:10s} {v:6.2f} kg")
    if len(sys.argv) > 1:
        for r in write_dxfs(sys.argv[1]): print(r)
