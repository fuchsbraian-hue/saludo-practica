# 3D del módulo rev. E + cambios del 19/12/2026 -> STEP (cadquery)
import sys, math, re
sys.path.insert(0, "/tmp/claude-0/s/729806773540/scratchpad/src")
import cadquery as cq
from cadquery import Vector as V
import mod_geo as M
# rev. F: la placa M4 es el techo de la caja; sale cámara limpia, techo, frente superior, cuello, base y bastidor de turbina
M.YR = M.YP0                                    # 1800: los laterales y el fondo terminan abajo de la placa
M.LAT = [(0, M.YB0), (M.XI, M.YF0), (M.XI, M.YR), (0, M.YR)]
M.Y_PATA = (M.Y_PIE[1], M.YPT)                  # patas hasta arriba de la placa (1803,2)
DUC_Y0 = M.YPT; DUC_L = 300.0; DUC_Y1 = DUC_Y0 + DUC_L   # caño de salida 1803,2 a 2103,2
R_DO, R_DI = 91.0, 89.75
Y_NZ = 1918.0                                   # boquilla: mismo alto que antes (sopla 80 arriba de la boca)

XC, ZC = M.XC, M.ZC
TUBO = ("Pata 40x40", "Larguero bastidor", "Travesaño bastidor")
COL = {"chapa": (0.78, 0.80, 0.82), "placa": (0.55, 0.58, 0.62), "ducto": (0.70, 0.72, 0.74), "araña": (0.45, 0.47, 0.50),
       "pata": (0.25, 0.27, 0.30), "bulon": (0.70, 0.70, 0.72), "goma": (0.08, 0.08, 0.08), "manguera": (0.10, 0.10, 0.12),
       "abraz": (0.75, 0.75, 0.78), "bronce": (0.80, 0.60, 0.25), "palanca": (0.85, 0.10, 0.10), "fitting": (0.60, 0.62, 0.65),
       "cartucho": (0.93, 0.78, 0.30), "varilla": (0.62, 0.64, 0.66), "pulmon": (0.20, 0.35, 0.65), "aire": (0.50, 0.52, 0.55),
       "llave": (0.80, 0.60, 0.25), "tuerca": (0.70, 0.70, 0.72)}
DIR = {"x": V(1, 0, 0), "y": V(0, 1, 0), "z": V(0, 0, 1)}

def cyl_at(ax, a, b, cp, cq_, r):
    base = {"z": V(cp, cq_, a), "y": V(cp, a, cq_), "x": V(a, cq_, cp)}[ax]
    return cq.Solid.makeCylinder(r, b - a, base, DIR[ax])

def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))

def hexprism(ax, a, b, cp, cq_, af, corner_dir):
    """Prisma hexagonal; corner_dir: eje global hacia donde apuntan 2 de las puntas."""
    rc = af / math.sqrt(3)
    if ax == "y":
        pts = []
        for k in range(6):
            t = math.radians(60 * k)
            u, w = rc * math.cos(t), rc * math.sin(t)          # u sobre corner_dir
            x, z = (u, w) if corner_dir == "x" else (w, u)
            pts.append(V(cp + x, a, cq_ + z))
        f = cq.Face.makeFromWires(cq.Wire.makePolygon(pts, close=True))
        return cq.Solid.extrudeLinear(f, V(0, b - a, 0))
    if ax == "z":
        pts = [V(cp + rc * math.cos(math.radians(60 * k + 30)), cq_ + rc * math.sin(math.radians(60 * k + 30)), a) for k in range(6)]
        f = cq.Face.makeFromWires(cq.Wire.makePolygon(pts, close=True))
        return cq.Solid.extrudeLinear(f, V(0, 0, b - a))
    raise ValueError

def solid(it):
    ax, (a0, a1) = it["axis"], it["ab"]
    if it["shape"] == "box":
        x0, x1, y0, y1, z0, z1 = it["bbox"]
        s = box(x0, x1, y0, y1, z0, z1)
        if it["name"].startswith(TUBO):
            e = 1.6
            inner = {"x": box(x0 - 1, x1 + 1, y0 + e, y1 - e, z0 + e, z1 - e),
                     "y": box(x0 + e, x1 - e, y0 - 1, y1 + 1, z0 + e, z1 - e),
                     "z": box(x0 + e, x1 - e, y0 + e, y1 - e, z0 - 1, z1 + 1)}[ax]
            s = s.cut(inner)
        for p, q, r in it["holes"]:
            s = s.cut(cyl_at(ax, a0 - 1, a1 + 1, p, q, r))
        if it["name"].startswith("Pata 40x40") and abs(x0) < 1:        # Ø9 para atornillar al túnel
            for y in M.Y_FIJ:
                s = s.cut(cyl_at("x", x0 - 1, x1 + 1, (z0 + z1) / 2, y, 4.5))
        return s
    if it["shape"] == "cyl":
        cp, cq_ = it["c"]
        s = cyl_at(ax, a0, a1, cp, cq_, it["r"])
        if it.get("ri"):
            s = s.cut(cyl_at(ax, a0 - 1, a1 + 1, cp, cq_, it["ri"]))
        return s
    pts = [V(p, q, a0) for p, q in it["pts"]]
    f = cq.Face.makeFromWires(cq.Wire.makePolygon(pts, close=True))
    return cq.Solid.extrudeLinear(f, V(0, 0, a1 - a0))

# ------------------------------------------------------------------ cambios de hoy
FUERA = {"M5 frente superior", "M5 pestaña", "M6 techo", "M7 cuello", "M8 base turbina", "Larguero bastidor", "Travesaño bastidor", "M4 placa", "Boquilla 1\"", "Codo 1\" a", "Codo 1\" b", "Espiga codo", "Manguera Ø180", "Abrazadera Ø180", "M1 pestaña frente izq", "M1 pestaña frente der", "Buje araña", "Brazo araña x", "Brazo araña z", "Perilla M16", "Electroválvula", "Bobina EV", "Espiga EV", "Manguera 1\""}
HEX_AF, HEX_L, CAP = 24.0, 48.0, 30.0
HEX_AC = HEX_AF * 2 / math.sqrt(3)
Y_TOP = M.Y_BAR[1]                       # 1828,6 arriba de los brazos = arriba de la tuerca
Y_NUT = (Y_TOP - HEX_L, Y_TOP)           # 1780,6 a 1828,6 (asoma 19,4 abajo de la placa)
Y_ROD = (Y_NUT[0] + 32 - 660, Y_NUT[0] + 32)   # 1152,6 a 1812,6
YV = 1600.0; XV = M.K.XP                 # eje de la cupla 1" del pulmón
Z_N1 = 201.4                             # punta del niple 1" x 50

def nuevos():
    P = []
    # araña: brazos de 101 contra las caras (eje x) y de 99 contra las puntas (eje z)
    yb = M.Y_BAR
    for s in (-1, 1):
        x0, x1 = sorted((XC + s * HEX_AF / 2, XC + s * (R_DI - 0.25)))
        P.append(("Brazo araña 77,5", "araña", box(x0, x1, *yb, ZC - 3.175, ZC + 3.175)))
        z0, z1 = sorted((ZC + s * HEX_AC / 2, ZC + s * (R_DI - 0.25)))
        P.append(("Brazo araña 75,5", "araña", box(XC - 3.175, XC + 3.175, *yb, z0, z1)))
    nut = hexprism("y", *Y_NUT, XC, ZC, HEX_AF, "z").cut(cyl_at("y", Y_NUT[0] - 1, Y_NUT[1] + 1, XC, ZC, 7.0))
    P.append(("Tuerca union M16 x 48", "tuerca", nut))
    P.append(("Tapa tuerca 30x30 1-8", "araña", box(XC - CAP / 2, XC + CAP / 2, Y_TOP, Y_TOP + 3.2, ZC - CAP / 2, ZC + CAP / 2)))
    P.append(("Varilla M16 x 660", "varilla", cyl_at("y", *Y_ROD, XC, ZC, 8)))
    # abajo del cartucho: goma (ya está, 1195-1200), arandela y mariposa
    P.append(("Arandela M16 grande", "bulon", cyl_at("y", 1192, 1195, XC, ZC, 15).cut(cyl_at("y", 1190, 1197, XC, ZC, 8.5))))
    mar = cyl_at("y", 1176, 1192, XC, ZC, 12).cut(cyl_at("y", 1170, 1200, XC, ZC, 8))
    for s in (-1, 1):
        w = cq.Wire.makePolygon([V(XC + s * 10, 1190, ZC), V(XC + s * 36, 1184, ZC), V(XC + s * 34, 1170, ZC),
                                 V(XC + s * 10, 1178, ZC)], close=True)
        wing = cq.Solid.extrudeLinear(cq.Face.makeFromWires(w), V(0, 0, 3)).translate(V(0, 0, -1.5))
        mar = mar.fuse(wing)
    P.append(("Tuerca mariposa M16", "bulon", mar.clean()))
    # llave esférica 1" (abierta, palanca paralela al caño)
    zv0, zv1 = Z_N1 - 17, Z_N1 - 17 + 85
    zm = (zv0 + zv1) / 2
    ll = hexprism("z", zv0, zv0 + 22, XV, YV, 41, None).fuse(hexprism("z", zv1 - 22, zv1, XV, YV, 41, None))
    ll = ll.fuse(cyl_at("z", zv0 + 20, zv1 - 20, XV, YV, 25)).fuse(cyl_at("y", YV, YV + 38, XV, zm, 7))
    ll = ll.cut(cyl_at("z", zv0 - 1, zv1 + 1, XV, YV, 12.5))
    P.append(("Llave esferica 1 pulg", "llave", ll.clean()))
    P.append(("Palanca llave", "palanca", box(XV - 10, XV + 10, YV + 34, YV + 38, zm - 12, zm + 125)))
    ze = zv1 - 17
    esp = cyl_at("z", ze, zv1 + 12, XV, YV, 16.7).fuse(hexprism("z", zv1, zv1 + 12, XV, YV, 36, None))
    esp = esp.fuse(cyl_at("z", zv1 + 12, zv1 + 55, XV, YV, 15)).cut(cyl_at("z", ze - 1, zv1 + 56, XV, YV, 11))
    P.append(("Espiga 1 pulg (llave)", "bronce", esp.clean()))
    # placa M4 = techo de la caja (tapa los cantos de laterales y fondo)
    pl = box(0, M.DEP, M.YP0, M.YPT, -M.T, M.W + M.T).cut(cyl_at("y", M.YP0 - 1, M.YPT + 1, XC, ZC, M.HOLE / 2))
    P.append(("M4 placa techo", "placa", pl))
    duc = cyl_at("y", DUC_Y0, DUC_Y1, XC, ZC, R_DO).cut(cyl_at("y", DUC_Y0 - 1, DUC_Y1 + 1, XC, ZC, R_DI))
    duc = duc.cut(cyl_at("x", XC, XC + 120, ZC, Y_NZ, 17.0))           # Ø34 para la boquilla, del lado del fondo
    P.append(("M7 caño de salida D182 x 300", "ducto", duc))
    xb0, xb1 = XC + 21, XC + R_DO + 29                                   # boquilla 1": del codo de adentro a 29 afuera del caño
    P.append(("Boquilla 1 pulg x 99 roscada", "aire", cyl_at("x", xb0, xb1, ZC, Y_NZ, 16.7).cut(cyl_at("x", xb0 - 1, xb1 + 1, ZC, Y_NZ, 13.3))))
    P.append(("Codo 1 pulg (adentro)", "fitting", cyl_at("x", XC - 20, XC + 38, ZC, Y_NZ, 20).fuse(cyl_at("y", Y_NZ - 38, Y_NZ + 20, XC, ZC, 20))))
    xc0 = xb1 - 17
    P.append(("Cupla 1 pulg", "fitting", cyl_at("x", xc0, xc0 + 40, ZC, Y_NZ, 20).cut(cyl_at("x", xc0 - 1, xc0 + 41, ZC, Y_NZ, 15))))
    xe0 = xc0 + 23
    esp2 = cyl_at("x", xe0, xe0 + 29, ZC, Y_NZ, 16.7).fuse(cyl_at("x", xe0 + 17, xe0 + 29, ZC, Y_NZ, 19)).fuse(cyl_at("x", xe0 + 29, xe0 + 72, ZC, Y_NZ, 15))
    P.append(("Espiga 1 pulg (boquilla)", "bronce", esp2.cut(cyl_at("x", xe0 - 1, xe0 + 73, ZC, Y_NZ, 11))))
    # manguera 1": de la espiga de la boquilla a la espiga de la llave (por afuera del fondo)
    pts = [V(xe0 + 40, Y_NZ, ZC), V(M.DEP + 45, 1800, ZC + 70), V(XV, YV + 70, zv1 + 70), V(XV, YV, zv1 + 22)]
    path = cq.Wire.assembleEdges([cq.Edge.makeSpline(pts, tangents=[V(1, 0, 0), V(0, 0, -1)])])
    prof = cq.Wire.makeCircle(19, pts[0], V(1, 0, 0)); prof_i = cq.Wire.makeCircle(12.7, pts[0], V(1, 0, 0))
    P.append(("Manguera 1 pulg", "manguera", cq.Solid.sweep(prof, [prof_i], path, makeSolid=True, isFrenet=False)))
    # manguera Ø180 a la turbina, calzada 60 sobre el caño
    P.append(("Manguera D180 a la turbina", "manguera", cyl_at("y", DUC_Y1 - 60, DUC_Y1 + 250, XC, ZC, 97).cut(cyl_at("y", DUC_Y1 - 61, DUC_Y1 + 251, XC, ZC, 90))))
    P.append(("Abrazadera D180", "abraz", cyl_at("y", DUC_Y1 - 40, DUC_Y1 - 26, XC, ZC, 99.5).cut(cyl_at("y", DUC_Y1 - 41, DUC_Y1 - 25, XC, ZC, 97))))
    return P

def cartucho_fondo():
    return cyl_at("y", 1200, 1203, XC, ZC, 107.5).cut(cyl_at("y", 1199, 1204, XC, ZC, 8.5))

asm = cq.Assembly(name="Modulo_Recuperacion_revF")
cnt = {}
def put(name, grupo, s):
    cnt[name] = cnt.get(name, 0) + 1
    nm = f"{name}-{cnt[name]}" if cnt[name] > 1 or True else name
    nm = re.sub(r'["/]', " ", nm).replace("Ø", "D")
    asm.add(s, name=nm, color=cq.Color(*COL.get(grupo, (0.7, 0.7, 0.7))))

for it in M.items():
    if it["name"] in FUERA: continue
    if it["name"] == "Varilla M16": continue
    g = it.get("grupo", "")
    if it["name"] == "Cartucho": g = "cartucho"
    if it["name"] == "M2 fondo": it = dict(it, holes=[h for h in it["holes"] if h[1] < M.YR])
    if it["name"].startswith("Pulmón caño"): it = dict(it, ri=44.45 - 3.5)      # caño Ø89 x 3,5 (el que hay)
    put(it["name"], g, solid(it))
put("Cartucho fondo", "cartucho", cartucho_fondo())
for n, g, s in nuevos():
    put(n, g, s)

out = sys.argv[1]
asm.export(out)   # STEP AP214 con nombres y colores
bb = cq.Compound.makeCompound([c.obj for c in asm.children]).BoundingBox()
print("ok", len(asm.children), "componentes", [round(v, 1) for v in (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax)])
if len(sys.argv) > 2:
    asm.export(sys.argv[2], tolerance=0.3, angularTolerance=0.2)
    print("glb ok")
