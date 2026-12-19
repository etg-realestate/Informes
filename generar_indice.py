# Genera index.html (listado de todas las valoraciones) a partir de informes.json
# Estructura: <carpeta>/ = última versión; <carpeta>/AAAA-MM-DD/ = cada versión archivada.
import json, html
B="https://etg-realestate.github.io/Informes/"
I=json.load(open("informes.json"))
f0=lambda v: f"{v:,.0f}".replace(",",".")
fd=lambda d: "/".join(reversed(d.split("-")))
e=html.escape
rows=[]
for r in sorted(I,key=lambda r:r["versiones"][-1]["fecha"],reverse=True):
    v=r["versiones"][-1]; c=r["carpeta"]
    hist="".join(f'<li><span class=d>{fd(x["fecha"])}</span> · {f0(x["venta_justo"])}&nbsp;€ · {f0(x["renta_justa"])}&nbsp;€/mes · <a href="{c}/{x["fecha"]}/">Web</a> · <a href="{c}/{x["fecha"]}/informe.pdf">PDF</a>{(" · "+e(x["nota"])) if x.get("nota") else ""}</li>' for x in reversed(r["versiones"]))
    rows.append(f'''<article><div class=h><div><h2>{e(r["direccion"])}</h2><p class=s>{e(r["cp_ciudad"])} · {e(r["barrio"])} · RC {e(r["ref_catastral"])}</p></div>
<div class=b><a class=btn href="{c}/">Abrir informe</a><a class="btn o" href="{c}/informe.pdf">PDF</a></div></div>
<div class=k><div><span>Venta</span><b>{f0(v["venta_justo"])}&nbsp;€</b><small>{f0(v["venta_min"])} – {f0(v["venta_max"])}&nbsp;€</small></div><div><span>Alquiler</span><b>{f0(v["renta_justa"])}&nbsp;€/mes</b><small>{f0(v["renta_min"])} – {f0(v["renta_max"])}&nbsp;€</small></div>{f'<div><span>Titular</span><b class=t>{e(r["titular"])}</b><small>{("Arrendatario: "+e(r["arrendatario"])) if r.get("arrendatario") else "&nbsp;"}</small></div>' if r.get("titular") else ""}<div><span>Última actualización</span><b>{fd(v["fecha"])}</b><small>{len(r["versiones"])} versión(es)</small></div></div>
<details><summary>Historial de versiones</summary><ul>{hist}</ul></details></article>''')
page=f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Informes de valoración · ETG Real Estate Strategy</title>
<style>:root{{--g:#9A7D40;--ink:#23272E;--mu:#6B675F;--ln:#E6DFD0}}*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,-apple-system,Segoe UI,sans-serif;background:#FBF8F1;color:var(--ink)}}
.top{{background:#fff;border-bottom:1px solid #D9C9A3;padding:16px 20px}}.w{{max-width:960px;margin:0 auto;padding:0 20px}}.top .w{{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px}}
.top b{{font-family:Georgia,serif;font-size:20px;font-weight:400}}.top a{{color:var(--g);font-weight:600;text-decoration:none}}
h1{{font-family:Georgia,serif;font-weight:400;font-size:32px;margin:32px 0 4px}}.lead{{color:var(--mu);margin:0 0 20px}}
input{{width:100%;padding:12px 14px;border:1px solid var(--ln);border-radius:8px;font-size:16px;margin-bottom:18px;background:#fff}}
article{{background:#fff;border:1px solid var(--ln);border-radius:10px;padding:18px 20px;margin-bottom:14px}}
.h{{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}}h2{{font-family:Georgia,serif;font-weight:400;font-size:21px;margin:0}}.s{{color:var(--mu);font-size:13.5px;margin:4px 0 0}}
.btn{{display:inline-block;background:var(--g);color:#fff;text-decoration:none;padding:8px 14px;border-radius:6px;font-weight:600;font-size:14px;margin-left:6px}}.btn.o{{background:#fff;color:var(--g);border:1px solid var(--g)}}
.k{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:14px 0 6px}}.k div{{background:#F6F1E6;border-radius:8px;padding:10px 12px}}.k span{{display:block;font-size:12px;color:var(--mu)}}.k b{{font-family:Georgia,serif;font-weight:400;font-size:19px}}.k b.t{{font-size:16px;line-height:1.25;display:block}}.k small{{display:block;color:var(--mu);font-size:12px}}
details{{margin-top:8px;font-size:14px}}summary{{cursor:pointer;color:var(--g);font-weight:600}}ul{{padding-left:18px;margin:8px 0 0}}li{{margin:4px 0}}li a{{color:var(--g)}}.d{{font-variant-numeric:tabular-nums}}</style></head><body>
<div class=top><div class=w><b>ETG Real Estate Strategy</b><a href="tel:+34722717475">+34 722 717 475</a></div></div>
<main class=w><h1>Informes de valoración</h1><p class=lead>{len(I)} inmueble(s) valorado(s). El botón abre la última versión; en «Historial de versiones» están todas las anteriores tal y como se entregaron.</p>
<input id=q type=search placeholder="Buscar por calle, barrio o referencia catastral…" aria-label="Buscar">
<div id=l>{"".join(rows)}</div></main>
<script>const n=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');q.addEventListener('input',()=>{{const t=n(q.value);for(const a of l.children)a.style.display=n(a.textContent).includes(t)?'':'none'}})</script></body></html>'''
open("index.html","w").write(page); print("ok", len(I))
