# Arma el PDF (A3 apaisado, una hoja por plano) y PNG de control.
import sys, os, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sheets
importlib.reload(sheets)


def build(out_pdf, png_dir=None, only=None):
    pages = sheets.all_pages()
    if only:
        pages = [p for p in pages if p.num in only]
    html = ["<!DOCTYPE html><html><head><meta charset='utf-8'><style>",
            "@page{size:420mm 297mm;margin:0} body{margin:0} .pg{width:420mm;height:297mm;page-break-after:always;overflow:hidden}",
            "</style></head><body>"]
    for p in pages:
        html.append(f"<div class='pg'>{p.svg()}</div>")
    html.append("</body></html>")
    hp = os.path.join(HERE, "out.html")
    open(hp, "w", encoding="utf-8").write("\n".join(html))
    import subprocess, json
    jobs = []
    if png_dir:
        os.makedirs(png_dir, exist_ok=True)
        for p in pages:
            ph = os.path.join(png_dir, f"{p.num}.html")
            open(ph, "w", encoding="utf-8").write("<html><body style='margin:0;background:#fff'>" + p.svg().replace('width="420mm" height="297mm"', 'width="1680" height="1188"') + "</body></html>")
            jobs.append([ph, os.path.join(png_dir, f"{p.num}.png")])
    js = os.path.join(HERE, "render.js")
    subprocess.run(["node", js, hp, out_pdf, json.dumps(jobs)], check=True)
    print("ok", len(pages), "hojas")


if __name__ == "__main__":
    only = sys.argv[3:] or None
    build(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "-" else None, only)
