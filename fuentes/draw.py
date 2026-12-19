# Mini librería de dibujo técnico en SVG (mm). Hoja A3 apaisada 420 x 297.
import math, html

PW, PH = 420.0, 297.0
LW_VIS, LW_THIN, LW_AX = 0.5, 0.18, 0.18
TXT = 3.2          # alto de texto de cotas
RED = "#c00000"
BLUE = "#1f5fbf"


def esc(s):
    return html.escape(str(s))


def fmt(v, dec=1):
    """Número con coma decimal y sin ceros de más."""
    s = f"{v:.{dec}f}".rstrip("0").rstrip(".") if dec else f"{v:.0f}"
    return s.replace(".", ",")


class Page:
    def __init__(self, num, total_ref, titulo, pieza, material, cant, escala, nota_cant="por módulo"):
        self.el = []
        self.num, self.total_ref = num, total_ref
        self.titulo, self.pieza, self.material, self.cant, self.escala = titulo, pieza, material, cant, escala
        self.nota_cant = nota_cant

    # ---------------------------------------------------------------- primitivas (coordenadas de hoja, mm, y hacia abajo)
    def add(self, s):
        self.el.append(s)

    def line(self, a, b, w=LW_VIS, color="#000", dash=None, cap="butt"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<line x1="{a[0]:.3f}" y1="{a[1]:.3f}" x2="{b[0]:.3f}" y2="{b[1]:.3f}" stroke="{color}" '
                 f'stroke-width="{w}"{d} stroke-linecap="{cap}"/>')

    def poly(self, pts, w=LW_VIS, color="#000", fill="none", closed=True, dash=None, op=1.0):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        tag = "polygon" if closed else "polyline"
        p = " ".join(f"{x:.3f},{y:.3f}" for x, y in pts)
        self.add(f'<{tag} points="{p}" fill="{fill}" fill-opacity="{op}" stroke="{color}" stroke-width="{w}"{d} '
                 f'stroke-linejoin="round"/>')

    def circle(self, c, r, w=LW_VIS, color="#000", fill="none", dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<circle cx="{c[0]:.3f}" cy="{c[1]:.3f}" r="{r:.3f}" fill="{fill}" stroke="{color}" stroke-width="{w}"{d}/>')

    def rect(self, x, y, w, h, lw=LW_VIS, color="#000", fill="none", dash=None):
        self.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], lw, color, fill, dash=dash)

    def text(self, p, s, size=TXT, anchor="middle", rot=0, color="#000", bold=False, italic=False, base="middle"):
        fw = ' font-weight="bold"' if bold else ""
        fs = ' font-style="italic"' if italic else ""
        tr = f' transform="rotate({rot:.2f} {p[0]:.3f} {p[1]:.3f})"' if rot else ""
        self.add(f'<text x="{p[0]:.3f}" y="{p[1]:.3f}" font-size="{size}" text-anchor="{anchor}" '
                 f'dominant-baseline="{base}" fill="{color}"{fw}{fs}{tr}>{esc(s)}</text>')

    def mtext(self, p, lines, size=3.4, lh=1.45, anchor="start", color="#000", bold_first=False):
        for i, s in enumerate(lines):
            self.text((p[0], p[1] + i * size * lh), s, size, anchor, color=color, bold=(bold_first and i == 0), base="hanging")
        return p[1] + len(lines) * size * lh

    def arrow(self, tip, direction, size=2.6, color="#000"):
        ux, uy = direction
        n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
        bx, by = tip[0] - ux * size, tip[1] - uy * size
        px, py = -uy * size * 0.32, ux * size * 0.32
        self.poly([tip, (bx + px, by + py), (bx - px, by - py)], 0.1, color, color)

    # ---------------------------------------------------------------- cotas
    def dim(self, a, b, off, txt, color="#000", size=TXT, ext=True, txt_off=1.2, flip_text=False):
        """Cota alineada entre a y b (hoja). off: distancia de la línea de cota (signo = lado, a la izquierda de a->b)."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        nx, ny = uy, -ux                       # normal a la izquierda (en pantalla, y hacia abajo)
        A = (a[0] + nx * off, a[1] + ny * off)
        B = (b[0] + nx * off, b[1] + ny * off)
        s = 1 if off >= 0 else -1
        if ext:
            g = 1.0
            self.line((a[0] + nx * g * s, a[1] + ny * g * s), (A[0] + nx * 1.5 * s, A[1] + ny * 1.5 * s), LW_THIN, color)
            self.line((b[0] + nx * g * s, b[1] + ny * g * s), (B[0] + nx * 1.5 * s, B[1] + ny * 1.5 * s), LW_THIN, color)
        self.line(A, B, LW_THIN, color)
        if L > 9:
            self.arrow(A, (-ux, -uy), color=color); self.arrow(B, (ux, uy), color=color)
        else:                                   # flechas por fuera
            self.arrow(A, (ux, uy), color=color); self.arrow(B, (-ux, -uy), color=color)
            self.line((A[0] - ux * 5, A[1] - uy * 5), A, LW_THIN, color)
            self.line(B, (B[0] + ux * 5, B[1] + uy * 5), LW_THIN, color)
        ang = math.degrees(math.atan2(dy, dx))
        if ang > 90.01 or ang <= -90.01:
            ang -= 180 if ang > 0 else -180
        # texto del lado de afuera de la cota
        tn = s * (size * 0.5 + txt_off)
        if flip_text: tn = -tn
        M = ((A[0] + B[0]) / 2 + nx * tn, (A[1] + B[1]) / 2 + ny * tn)
        self.text(M, txt, size, "middle", rot=ang, color=color)

    def hdim(self, x1, x2, y_ref1, y_ref2, y_line, txt, **kw):
        """Cota horizontal: puntos (x1,y_ref1) y (x2,y_ref2), línea a la altura y_line."""
        color = kw.get("color", "#000"); size = kw.get("size", TXT)
        for x, yr in ((x1, y_ref1), (x2, y_ref2)):
            s = 1 if y_line > yr else -1
            self.line((x, yr + 1.0 * s), (x, y_line + 1.5 * s), LW_THIN, color)
        self._dline((x1, y_line), (x2, y_line), txt, color, size, above=kw.get("above", True))

    def vdim(self, y1, y2, x_ref1, x_ref2, x_line, txt, **kw):
        color = kw.get("color", "#000"); size = kw.get("size", TXT)
        for y, xr in ((y1, x_ref1), (y2, x_ref2)):
            s = 1 if x_line > xr else -1
            self.line((xr + 1.0 * s, y), (x_line + 1.5 * s, y), LW_THIN, color)
        self._dline((x_line, y1), (x_line, y2), txt, color, size, above=kw.get("above", True))

    def _dline(self, A, B, txt, color, size, above=True):
        dx, dy = B[0] - A[0], B[1] - A[1]
        L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        self.line(A, B, LW_THIN, color)
        if L > 9:
            self.arrow(A, (-ux, -uy), color=color); self.arrow(B, (ux, uy), color=color)
        else:
            self.arrow(A, (ux, uy), color=color); self.arrow(B, (-ux, -uy), color=color)
            self.line((A[0] - ux * 5, A[1] - uy * 5), A, LW_THIN, color)
            self.line(B, (B[0] + ux * 5, B[1] + uy * 5), LW_THIN, color)
        M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
        if abs(dy) < 1e-9:      # horizontal
            off = -(size * 0.5 + 1.2) if above else (size * 0.5 + 1.2)
            self.text((M[0], M[1] + off), txt, size, color=color)
        else:                   # vertical: texto girado, a la izquierda de la línea
            off = -(size * 0.5 + 1.2) if above else (size * 0.5 + 1.2)
            self.text((M[0] + off, M[1]), txt, size, rot=-90, color=color)

    def leader(self, tip, knee, txt, size=3.2, color="#000", anchor=None, dot=False):
        self.line(tip, knee, LW_THIN, color)
        if dot:
            self.circle(tip, 0.6, 0.1, color, color)
        else:
            self.arrow(tip, (tip[0] - knee[0], tip[1] - knee[1]), 2.2, color)
        right = knee[0] >= tip[0]
        a = anchor or ("start" if right else "end")
        L = len(txt) * size * 0.5
        end = (knee[0] + (L + 2 if right else -L - 2), knee[1])
        self.line(knee, end, LW_THIN, color)
        self.text((knee[0] + (1 if right else -1), knee[1] - size * 0.65), txt, size, a, color=color)

    def diam(self, c, r, ang_deg, txt, out=14, size=TXT, color="#000"):
        """Cota de diámetro: flecha en el borde del círculo, línea hacia afuera con el texto."""
        a = math.radians(ang_deg)
        tip = (c[0] + r * math.cos(a), c[1] - r * math.sin(a))
        knee = (c[0] + (r + out) * math.cos(a), c[1] - (r + out) * math.sin(a))
        self.leader(tip, knee, txt, size, color)

    def center(self, c, r, ext=3):
        L = r + ext
        self.line((c[0] - L, c[1]), (c[0] + L, c[1]), LW_AX, "#000", "6 1.2 1 1.2")
        self.line((c[0], c[1] - L), (c[0], c[1] + L), LW_AX, "#000", "6 1.2 1 1.2")

    def axis(self, a, b):
        self.line(a, b, LW_AX, "#000", "8 1.5 1.2 1.5")

    def hatch_poly(self, pts, step=1.6, ang=45, color="#000", w=0.12):
        cid = f"h{len(self.el)}"
        p = " ".join(f"{x:.3f},{y:.3f}" for x, y in pts)
        self.add(f'<clipPath id="{cid}"><polygon points="{p}"/></clipPath>')
        xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        D = (x1 - x0) + (y1 - y0)
        lines = []
        k = -D
        while k < D:
            ax_, ay_ = x0 + k, y1
            bx_, by_ = x0 + k + D, y1 - D
            if ang < 0: ay_, by_ = y0, y0 + D
            lines.append(f'<line x1="{ax_:.2f}" y1="{ay_:.2f}" x2="{bx_:.2f}" y2="{by_:.2f}"/>')
            k += step
        self.add(f'<g clip-path="url(#{cid})" stroke="{color}" stroke-width="{w}">{"".join(lines)}</g>')
        self.poly(pts, LW_VIS)

    def view_title(self, p, s, escala=None, size=4.0):
        self.text(p, s, size, "middle", bold=True, base="hanging")
        if escala:
            self.text((p[0], p[1] + size * 1.35), f"({escala})", 3.0, "middle", base="hanging")

    def weld(self, tip, knee, code, desc=None, color=RED):
        """Flecha + bandera con el código de la soldadura (la descripción va en la tabla)."""
        self.line(tip, knee, 0.3, color)
        self.arrow(tip, (tip[0] - knee[0], tip[1] - knee[1]), 2.4, color)
        right = knee[0] >= tip[0]
        sg = 1 if right else -1
        end = (knee[0] + sg * 6, knee[1])
        self.line(knee, end, 0.3, color)
        w = 4 + len(code) * 1.9
        e = end[0]
        self.poly([(e, end[1]), (e + sg * 2, end[1] - 2.8), (e + sg * (w - 2), end[1] - 2.8), (e + sg * w, end[1]),
                   (e + sg * (w - 2), end[1] + 2.8), (e + sg * 2, end[1] + 2.8)], 0.3, color, "#fff")
        self.text((e + sg * w / 2, end[1]), code, 3.0, "middle", color=color, bold=True)
        if desc:
            self.text((e + sg * (w + 1.5), end[1]), desc, 2.9, "start" if right else "end", color=color)

    # ---------------------------------------------------------------- marco, rótulo y caja de notas
    def frame(self, notas=None, notas_titulo="QUÉ TENER EN CUENTA", notas_x=None, notas_w=110):
        self.rect(10, 10, PW - 20, PH - 20, 0.7)
        # rótulo abajo a la derecha
        bx, by, bw, bh = PW - 10 - 190, PH - 10 - 34, 190, 34
        self.rect(bx, by, bw, bh, 0.5, fill="#fff")
        self.line((bx, by + 12), (bx + bw, by + 12), 0.3)
        self.line((bx, by + 23), (bx + bw, by + 23), 0.3)
        for xx in (bx + 55, bx + 105, bx + 160):
            self.line((xx, by + 12), (xx, by + bh), 0.3)
        self.text((bx + 3, by + 3.2), "MÓDULO DE RECUPERACIÓN – CARTUCHO PARADO", 3.0, "start", base="hanging")
        self.text((bx + 3, by + 7.2), self.titulo, 4.0, "start", bold=True, base="hanging")
        self.text((bx + bw - 3, by + 3.2), "rev. F – planos por pieza", 2.6, "end", base="hanging")
        cells = [("PIEZA", self.pieza), ("MATERIAL", self.material), (f"CANTIDAD ({self.nota_cant})" if self.nota_cant else "CANTIDAD", f"{self.cant}"),
                 ("PLANO N°", self.num)]
        xs = [bx, bx + 55, bx + 105, bx + 160, bx + bw]
        for i, (k, v) in enumerate(cells):
            self.text((xs[i] + 2, by + 13.2), k, 2.2, "start", base="hanging", color="#555")
            self.text((xs[i] + 2, by + 17.0), v, 3.1, "start", base="hanging", bold=(i in (0, 3)))
        cells2 = [("ESCALA", self.escala), ("MEDIDAS", "en mm"), ("TOLERANCIA", "ISO 2768-mK"), ("FECHA", "19/12/2026")]
        for i, (k, v) in enumerate(cells2):
            self.text((xs[i] + 2, by + 24.2), k, 2.2, "start", base="hanging", color="#555")
            self.text((xs[i] + 2, by + 28.0), v, 3.1, "start", base="hanging")
        if notas:
            nx = notas_x if notas_x is not None else PW - 10 - notas_w
            ny = 10
            h = by - ny - 4
            self.rect(nx, ny, PW - 10 - nx, h, 0.4, fill="#fbf7e9")
            self.text((nx + 4, ny + 4), notas_titulo, 3.6, "start", bold=True, base="hanging", color="#7a4b00")
            y = ny + 11
            width_chars = int((PW - 10 - nx - 10) / (3.25 * 0.5))
            for item in notas:
                if item.startswith("##"):
                    y += 1.5
                    self.text((nx + 4, y), item[2:].strip(), 3.3, "start", bold=True, base="hanging", color="#7a4b00")
                    y += 5.2
                    continue
                lines = wrap(item, width_chars)
                for j, ln in enumerate(lines):
                    self.text((nx + 4 if j == 0 else nx + 8, y), ("• " if j == 0 else "") + ln, 3.25, "start", base="hanging")
                    y += 4.6
                y += 1.4
        return

    def svg(self):
        body = "\n".join(self.el)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}mm" height="{PH}mm" viewBox="0 0 {PW} {PH}" '
                f'font-family="Arial, Liberation Sans, Helvetica, sans-serif">\n{body}\n</svg>')


def wrap(s, n):
    words, out, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur: out.append(cur)
    return out


class View:
    """Pasa coordenadas de pieza (mm, y hacia arriba) a la hoja con una escala."""
    def __init__(self, page, ox, oy, s, rot=0):
        self.p, self.ox, self.oy, self.s, self.rot = page, ox, oy, s, rot

    def t(self, x, y):
        if self.rot == 90:          # gira la pieza 90° antihorario: x->y, y->-x
            x, y = -y, x
        elif self.rot == -90:
            x, y = y, -x
        return (self.ox + x * self.s, self.oy - y * self.s)

    def pts(self, P):
        return [self.t(*q) for q in P]
