#!/usr/bin/env python3
"""Genera Barna Cultura (CA a l'arrel, ES a /es/) + sitemap, robots, llms.txt.
Ús: python3 build.py   (edita data.json per afegir/treure descomptes)"""
import json, datetime, html
from urllib.parse import quote
from pathlib import Path

ROOT = Path(__file__).parent
BASE = "https://cultura.cbgrupbarna.info/"
D = json.loads((ROOT / "data.json").read_text())
UPD = D["actualitzat"]
TODAY = datetime.date.today().isoformat()
AGENDA = sorted(D.get("agenda", []))
SORTEJOS = sorted(D.get("sortejos", []))
OFFERS = sorted([o for o in D["ofertes"] if o["until"] >= TODAY], key=lambda o: o["until"])
esc = html.escape
fmt = lambda d: "/".join(reversed(d.split("-")))

T = {
 "ca": {
  "path": "", "url": BASE, "other": "es", "olabel": "ES",
  "title": "Descomptes en teatre i concerts · Barna Cultura",
  "desc": "Descomptes en teatres i concerts de Barcelona per a socis, famílies i seguidors del CB Grup Barna: Texas, Tantarantana, Poliorama, Palau de la Música i més.",
  "kicker": "Avantatges del club",
  "lead": "Descomptes confirmats en teatre, concerts i música. Fes servir el codi del Barna i compra directament a la web de cada sala.",
  "who": ["Socis i sòcies", "Famílies", "Seguidors del club"],
  "sumT": "En resum",
  "sum": "El CB Grup Barna, club de bàsquet base del Clot (Sant Martí, Barcelona) des del 1965, ofereix {n} descomptes vigents en teatres i concerts a tota la seva comunitat. Són oberts a socis, famílies i seguidors, sense carnet: només cal introduir el codi del club en comprar a la web de cada sala.",
  "howT": "Com funciona",
  "how": [("Tria l'espectacle", "Mira els descomptes vigents i entra a la web de la sala."),
          ("Copia el codi", "Enganxa'l al pagament o digues-lo a taquilla."),
          ("Gaudeix-ho", "No cal ser soci: obert a tota la comunitat del Barna.")],
  "secT": "Descomptes vigents", "fAll": "Tots", "fTeatre": "Teatre", "fMusica": "Música i concerts",
  "code": "Codi", "copy": "Copiar", "copied": "Copiat ✓", "buy": "Comprar entrades", "until": "Vàlid fins al",
  "soon": "Acaba aviat", "empty": "Ara mateix no hi ha descomptes vigents en aquesta categoria.",
  "faqT": "Preguntes freqüents",
 "sPh": "Cerca: obra, sala, mes, música, Madrid, codi…", "sLabel": "Cerca al portal Barna Cultura", "sNone": "No hem trobat res. Prova amb una altra paraula.", "sRes": "{n} resultats",
 "mailL": "Demana-les a", "ask": "Demanar entrades", "info": "Info del concert",
 "nocode": "Sense codi: s'aplica amb l'enllaç",
  "agT": "Agenda: funcions amb descompte", "agI": "Espectacles concrets amb el descompte del club, per data. Entra a la fitxa per veure totes les sessions.",
  "soT": "Calendari de sortejos", "soI": "Quan publicarem aproximadament cada sorteig d'entrades a l'Instagram del club (@cbgrupbarna). Les dates són orientatives i poden canviar.",
  "soWhen": "Publicació aprox. ", "soShow": "funció el", "soVenue": "Sala per confirmar", "soPrize": "2 entrades dobles",
  "faq": [
   ("Quins descomptes de teatre i concerts té el CB Grup Barna?",
    "El CB Grup Barna té {n} descomptes confirmats: {names}. Van del 10 % al 25 %, a preu fix (12 € a l'Antic Teatre, 14 € al Tantarantana) o són entrades gratuïtes (Banda Neon). Cada sala aplica el codi del club a la seva web oficial."),
   ("Qui pot fer servir els descomptes de Barna Cultura?",
    "Qualsevol persona de la comunitat del CB Grup Barna: socis i sòcies, famílies, jugadors i jugadores, entrenadors i seguidors del club. No es demana carnet de soci ni cap acreditació; n'hi ha prou amb introduir el codi del club en fer la compra."),
   ("Com s'aplica el codi de descompte a les entrades?",
    "Entra a la web oficial del teatre o sala amb el botó «Comprar entrades», tria la funció i escriu el codi del Barna al camp de codi promocional abans de pagar. Al Palau de la Música el descompte ja s'aplica amb l'enllaç. Alguns teatres també l'accepten a taquilla."),
   ("El club ven les entrades o cobra alguna comissió?",
    "No. El CB Grup Barna no ven entrades ni cobra res: la compra es fa directament a cada teatre o sala, i el descompte és un acord de col·laboració entre el club i l'equipament cultural. Les condicions (dates, places, límits) les fixa cada sala."),
   ("Quan es publiquen els sortejos d'entrades del CB Grup Barna?",
    "Els sortejos d'entrades es publiquen a l'Instagram del club, @cbgrupbarna. En aquesta pàgina hi ha el calendari aproximat: cada sorteig sol obrir-se unes dues setmanes abans de la funció i reparteix dues entrades dobles. Les bases i la data exacta es publiquen el dia que s'obre."),
   ("El codi no funciona, què faig?",
    "Comprova que l'espectacle i la data entren a la promoció i que el codi està escrit exactament igual, amb majúscules. Algunes ofertes tenen places limitades. Si tot i així falla, escriu a voluntaris@cbgrupbarna.info i el club ho consultarà amb la sala."),
  ],
  "upd": "Actualitzat el {d} · Només descomptes confirmats · Font: CB Grup Barna",
  "partners": "Partners del club →", "club": "Web del club →",
  "crumb": ["CB Grup Barna", "Barna Cultura"],
 },
 "es": {
  "path": "es/", "url": BASE + "es/", "other": "ca", "olabel": "CA",
  "title": "Descuentos en teatro y conciertos · Barna Cultura",
  "desc": "Descuentos en teatros y conciertos de Barcelona para socios, familias y seguidores del CB Grup Barna: Texas, Tantarantana, Poliorama, Palau de la Música…",
  "kicker": "Ventajas del club",
  "lead": "Descuentos confirmados en teatro, conciertos y música. Usa el código del Barna y compra directamente en la web de cada sala.",
  "who": ["Socios y socias", "Familias", "Seguidores del club"],
  "sumT": "En resumen",
  "sum": "El CB Grup Barna, club de baloncesto de formación del Clot (Sant Martí, Barcelona) desde 1965, ofrece {n} descuentos vigentes en teatros y conciertos a toda su comunidad. Están abiertos a socios, familias y seguidores, sin carnet: solo hay que introducir el código del club al comprar en la web de cada sala.",
  "howT": "Cómo funciona",
  "how": [("Elige el espectáculo", "Mira los descuentos vigentes y entra en la web de la sala."),
          ("Copia el código", "Pégalo en el pago o dilo en taquilla."),
          ("Disfrútalo", "No hace falta ser socio: abierto a toda la comunidad del Barna.")],
  "secT": "Descuentos vigentes", "fAll": "Todos", "fTeatre": "Teatro", "fMusica": "Música y conciertos",
  "code": "Código", "copy": "Copiar", "copied": "Copiado ✓", "buy": "Comprar entradas", "until": "Válido hasta el",
  "soon": "Acaba pronto", "empty": "Ahora mismo no hay descuentos vigentes en esta categoría.",
  "faqT": "Preguntas frecuentes",
 "sPh": "Busca: obra, sala, mes, música, Madrid, código…", "sLabel": "Buscar en el portal Barna Cultura", "sNone": "No hemos encontrado nada. Prueba con otra palabra.", "sRes": "{n} resultados",
 "mailL": "Pídelas a", "ask": "Pedir entradas", "info": "Info del concierto",
 "nocode": "Sin código: se aplica con el enlace",
  "agT": "Agenda: funciones con descuento", "agI": "Espectáculos concretos con el descuento del club, por fecha. Entra en la ficha para ver todas las sesiones.",
  "soT": "Calendario de sorteos", "soI": "Cuándo publicaremos aproximadamente cada sorteo de entradas en el Instagram del club (@cbgrupbarna). Las fechas son orientativas y pueden cambiar.",
  "soWhen": "Publicación aprox. ", "soShow": "función el", "soVenue": "Sala por confirmar", "soPrize": "2 entradas dobles",
  "faq": [
   ("¿Qué descuentos de teatro y conciertos tiene el CB Grup Barna?",
    "El CB Grup Barna tiene {n} descuentos confirmados: {names}. Van del 10 % al 25 %, a precio fijo (12 € en el Antic Teatre, 14 € en el Tantarantana) o son entradas gratuitas (Banda Neon). Cada sala aplica el código del club en su web oficial."),
   ("¿Quién puede usar los descuentos de Barna Cultura?",
    "Cualquier persona de la comunidad del CB Grup Barna: socios y socias, familias, jugadores y jugadoras, entrenadores y seguidores del club. No se pide carnet de socio ni ninguna acreditación; basta con introducir el código del club al hacer la compra."),
   ("¿Cómo se aplica el código de descuento a las entradas?",
    "Entra en la web oficial del teatro o sala con el botón «Comprar entradas», elige la función y escribe el código del Barna en el campo de código promocional antes de pagar. En el Palau de la Música el descuento ya se aplica con el enlace. Algunos teatros también lo aceptan en taquilla."),
   ("¿El club vende las entradas o cobra alguna comisión?",
    "No. El CB Grup Barna no vende entradas ni cobra nada: la compra se hace directamente en cada teatro o sala, y el descuento es un acuerdo de colaboración entre el club y el equipamiento cultural. Las condiciones (fechas, plazas, límites) las fija cada sala."),
   ("¿Cuándo se publican los sorteos de entradas del CB Grup Barna?",
    "Los sorteos de entradas se publican en el Instagram del club, @cbgrupbarna. En esta página está el calendario aproximado: cada sorteo suele abrirse unas dos semanas antes de la función y reparte dos entradas dobles. Las bases y la fecha exacta se publican el día que se abre."),
   ("El código no funciona, ¿qué hago?",
    "Comprueba que el espectáculo y la fecha entran en la promoción y que el código está escrito exactamente igual, con mayúsculas. Algunas ofertas tienen plazas limitadas. Si aun así falla, escribe a voluntaris@cbgrupbarna.info y el club lo consultará con la sala."),
  ],
  "upd": "Actualizado el {d} · Solo descuentos confirmados · Fuente: CB Grup Barna",
  "partners": "Partners del club →", "club": "Web del club →",
  "crumb": ["CB Grup Barna", "Barna Cultura"],
 },
}

def stext(*parts):
    """Text de cerca: tot en minúscules, amb mesos en CA i ES."""
    out = []
    for x in parts:
        x = str(x or "")
        if len(x) == 10 and x[4] == "-" and x[7] == "-":
            m = int(x[5:7]) - 1
            out += [fmt(x), MESF["ca"][m], MESF["es"][m]]
        else:
            out.append(x)
    return esc(" ".join(out).lower(), quote=True)

def mailbox(o, t):
    return f'<div class="code"><span>{t["mailL"]}</span><code class="mail">{esc(o["mail"])}</code><button class="copy" type="button" data-c="{esc(o["mail"])}">{t["copy"]}</button></div>'

def codebox(code, t):
    if not code:
        return f'<div class="code nocode"><span>{t["code"]}</span><em>{t["nocode"]}</em></div>'
    return f'<div class="code"><span>{t["code"]}</span><code>{esc(code)}</code><button class="copy" type="button" data-c="{esc(code)}">{t["copy"]}</button></div>'

MES = {"ca": "gen. febr. març abr. maig juny jul. ag. set. oct. nov. des.".split(),
       "es": "ene. feb. mar. abr. may. jun. jul. ago. sept. oct. nov. dic.".split()}
def dlabel(d, lang):
    y, m, dd = d.split("-"); return f"{int(dd)} {MES[lang][int(m)-1]}"
MESF = {"ca": "gener febrer març abril maig juny juliol agost setembre octubre novembre desembre".split(),
        "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()}
def quinzena(d, lang):
    y, m, dd = d.split("-"); mes = MESF[lang][int(m)-1]
    if lang == "ca":
        part = "principis de" if int(dd) <= 10 else ("mitjans de" if int(dd) <= 20 else "finals de")
        return f"{part} {mes}" if mes[0] not in "aeiou" else f"{part.replace(' de','')} d'{mes}"
    part = "principios de" if int(dd) <= 10 else ("mediados de" if int(dd) <= 20 else "finales de")
    return f"{part} {mes}"

def agenda_html(t, lang):
    rows = [a for a in AGENDA if a[0] >= TODAY]
    if not rows: return ""
    li = "".join(f'''<li class="ag" data-until="{a[0]}" data-s="{stext(*a[:5], 'agenda funció función', 'música musica concert concierto' if any(k in a[1] for k in ('Pol·len','Christmas','Rock','Michael','Jana')) else 'teatre teatro')}"><time datetime="{a[0]}">{dlabel(a[0], lang)}</time>
  <div class="agt"><strong>{esc(a[1])}</strong><span>{esc(a[2])}</span></div><b class="agd">{esc(a[3])}</b>
  {f'<code class="agc">{esc(a[4])}</code>' if a[4] else ''}<a class="agb" href="{esc(a[5])}" target="_blank" rel="noopener">{t["buy"]} ↗</a></li>''' for a in rows)
    return f'<section class="agenda" id="agenda"><h2 class="sec">{t["agT"]}</h2><p class="intro">{t["agI"]}</p><ul>{li}</ul></section>'

def sortejos_html(t, lang):
    rows = [x for x in SORTEJOS if x[3] >= TODAY]
    if not rows: return ""
    li = "".join(f'''<li class="so" data-until="{x[3]}" data-s="{stext(*x, 'sorteig sorteo entrades entradas gratis', 'teatre teatro' if x[2]=='Antic Teatre' else 'música musica concert concierto')}"><span class="when">{t["soWhen"]}<b>{quinzena(x[0], lang)}</b></span>
  <div class="agt"><strong>{esc(x[1])}</strong><span>{esc(x[2]) or t["soVenue"]} · {t["soShow"]} {dlabel(x[3], lang)}</span></div><span class="prize">{t["soPrize"]}</span></li>''' for x in rows)
    return f'<section class="sortejos" id="sortejos"><h2 class="sec">{t["soT"]}</h2><p class="intro">{t["soI"]}</p><ul>{li}</ul></section>'

def card(o, t, lang, pre):
    days = (datetime.date.fromisoformat(o["until"]) - datetime.date.today()).days
    soon = f'<span class="soon">{t["soon"]}</span>' if days <= 10 else ""
    return f'''<li class="card" data-cat="{o["cat"]}" data-until="{o["until"]}" data-s="{stext(o["n"], o["p"], o["ca"], o["es"], o["code"], o["adv"], o["until"], "teatre teatro" if o["cat"]=="teatre" else "música musica concert concierto")}">
  <div class="lg{' dark' if o.get('dark') else ''}">{f'<img src="{pre}logos/{o["logo"]}" alt="Logo {esc(o["n"])}" width="200" height="72" loading="lazy">' if o.get("logo") else f'<span class="lgtxt">{esc(o["n"].split(",")[0])}</span>'}</div>
  <div class="body">
    <div class="row"><div><h3 class="name">{esc(o["n"])}</h3><div class="place">{esc(o["p"])}</div></div><div class="adv">{esc(o["adv"])}</div></div>
    <p class="desc">{esc(o[lang])}</p>
    {mailbox(o, t) if o.get("mail") else codebox(o["code"], t)}
    <div class="until">{t["until"]} <time datetime="{o["until"]}">{fmt(o["until"])}</time>{soon}</div>
    {f'<a class="btn" href="mailto:{o["mail"]}?subject={quote(o.get("mailsubj",""))}">{t["ask"]} ✉</a><a class="btn2" href="{esc(o["url"])}" target="_blank" rel="noopener">{t["info"]} ↗</a>' if o.get("mail") else f'<a class="btn" href="{esc(o["url"])}" target="_blank" rel="noopener">{t["buy"]} ↗</a>'}
  </div></li>'''

def page(lang):
    t = T[lang]; o_t = T[t["other"]]
    pre = "../" if lang == "es" else ""
    n = len(OFFERS)
    names = ", ".join(o["n"].split(" · ")[0] for o in OFFERS)
    faq = [(q, a.format(n=n, names=names)) for q, a in t["faq"]]
    ld = {"@context": "https://schema.org", "@graph": [
      {"@type": "CollectionPage", "@id": t["url"] + "#page", "url": t["url"], "name": t["title"],
       "description": t["desc"], "inLanguage": lang, "dateModified": UPD,
       "isPartOf": {"@type": "WebSite", "name": "CB Grup Barna", "url": "https://cbgrupbarna.com/"},
       "publisher": {"@type": "SportsClub", "name": "CB Grup Barna", "url": "https://cbgrupbarna.com/",
                     "sameAs": ["https://www.instagram.com/cbgrupbarna/"]},
       "audience": {"@type": "Audience", "audienceType": ", ".join(t["who"])},
       "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": t["crumb"][0], "item": "https://cbgrupbarna.com/"},
          {"@type": "ListItem", "position": 2, "name": t["crumb"][1], "item": t["url"]}]},
       "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": [
          {"@type": "ListItem", "position": i + 1, "item": {
             "@type": "Offer", "name": f'{o["n"]} {o["adv"]}', "description": o[lang],
             "url": o["url"], "validThrough": o["until"], "availability": "https://schema.org/InStock",
             "category": "Theater" if o["cat"] == "teatre" else "Music",
             "offeredBy": {"@type": "Organization", "name": o["n"].split(" · ")[0]},
             "areaServed": o["p"].split(" · ")[-1]}} for i, o in enumerate(OFFERS)]}},
      {"@type": "FAQPage", "@id": t["url"] + "#faq", "inLanguage": lang, "mainEntity": [
          {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    cards = "\n".join(card(o, t, lang, pre) for o in OFFERS) or f"<li>{t['empty']}</li>"
    how = "".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a, b in t["how"])
    faqh = "".join(f'<section class="qa"><h3>{esc(q)}</h3><p>{esc(a)}</p></section>' for q, a in faq)
    i18n = json.dumps({k: t[k] for k in ("copy", "copied", "empty", "sNone", "sRes")}, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://cbgrupbarna.com/barna-cultura/">
<link rel="alternate" hreflang="ca" href="{BASE}">
<link rel="alternate" hreflang="es" href="{BASE}es/">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{'ca_ES' if lang=='ca' else 'es_ES'}">
<meta property="og:site_name" content="CB Grup Barna">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:url" content="https://cbgrupbarna.com/barna-cultura/">
<meta property="og:image" content="https://cbgrupbarna.com/wp-content/uploads/2026/11/barna-cultura-poster.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Montserrat:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
  <header class="top">
    <a class="brand" href="https://cbgrupbarna.com/">CB GRUP <b>BARNA</b></a>
    <nav class="lang" aria-label="Idioma">
      <span class="on" aria-current="page">{lang.upper()}</span><a href="{'../' if lang=='es' else 'es/'}" hreflang="{t['other']}" lang="{t['other']}">{t["olabel"]}</a>
    </nav>
  </header>
  <main>
  <section class="hero">
    <div>
      <span class="kicker">{t["kicker"]}</span>
      <h1>Barna <span>Cultura</span></h1>
      <p class="lead">{t["lead"]}</p>
      <ul class="who">{"".join(f"<li>{w}</li>" for w in t["who"])}</ul>
    </div>
    <figure class="reel">
      <video src="https://cbgrupbarna.com/wp-content/uploads/2026/11/barna-cultura-reel.mp4" poster="https://cbgrupbarna.com/wp-content/uploads/2026/11/barna-cultura-poster.jpg" controls playsinline preload="none" aria-label="Reel Barna Cultura"></video>
    </figure>
  </section>
  <section class="summary"><h2>{t["sumT"]}</h2><p><strong>{t["sum"].format(n=n)}</strong></p></section>
  <section class="how"><h2>{t["howT"]}</h2><ol>{how}</ol></section>
  <div class="search" role="search">
    <label for="q" class="sr">{t["sLabel"]}</label>
    <input id="q" type="search" placeholder="{t["sPh"]}" autocomplete="off">
    <p id="qinfo" class="qinfo" aria-live="polite"></p>
  </div>
  <h2 class="sec">{t["secT"]}</h2>
  <div class="filters" role="group">
    <button type="button" data-f="all" aria-pressed="true">{t["fAll"]}</button>
    <button type="button" data-f="teatre" aria-pressed="false">{t["fTeatre"]}</button>
    <button type="button" data-f="musica" aria-pressed="false">{t["fMusica"]}</button>
  </div>
  <ul class="grid" id="grid">
{cards}
  </ul>
  {agenda_html(t, lang)}
  {sortejos_html(t, lang)}
  <section class="faq"><h2 class="sec">{t["faqT"]}</h2>{faqh}</section>
  </main>
  <footer>
    <span>{t["upd"].format(d=fmt(UPD))}</span>
    <span><a href="https://cbgrupbarna.com/">{t["club"]}</a> · <a href="https://cbgrupbarna.com/patrocinadors/">{t["partners"]}</a></span>
  </footer>
</div>
<script>
const T={i18n};const today=new Date().toISOString().slice(0,10);
const cards=[...document.querySelectorAll('.card')];
document.querySelectorAll('[data-until]').forEach(c=>{{if(c.dataset.until<today)c.remove();}});
let F='all';const norm=x=>x.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const items=[...document.querySelectorAll('[data-s]')];items.forEach(i=>i._s=norm(i.dataset.s+' '+i.textContent));
function apply(){{const q=norm(document.getElementById('q').value.trim());const words=q.split(/\s+/).filter(Boolean);let n=0;
 items.forEach(i=>{{if(!i.isConnected)return;const okF=!i.classList.contains('card')||F==='all'||i.dataset.cat===F;const okQ=words.every(w=>i._s.includes(w));i.hidden=!(okF&&okQ);if(!i.hidden)n++;}});
 document.querySelectorAll('.agenda,.sortejos').forEach(s=>s.hidden=![...s.querySelectorAll('[data-s]')].some(i=>!i.hidden));
 document.getElementById('qinfo').textContent=words.length?(n?T.sRes.replace('{{n}}',n):T.sNone):'';}}
document.getElementById('q').addEventListener('input',apply);
document.querySelector('.filters').addEventListener('click',e=>{{const f=e.target.dataset.f;if(!f)return;F=f;
 document.querySelectorAll('.filters button').forEach(b=>b.setAttribute('aria-pressed',b===e.target));apply();}});
document.getElementById('grid').addEventListener('click',async e=>{{const b=e.target.closest('.copy');if(!b)return;
 try{{await navigator.clipboard.writeText(b.dataset.c);}}catch(_){{}}b.textContent=T.copied;setTimeout(()=>b.textContent=T.copy,1600);}});
</script>
</body>
</html>
'''

def main():
    (ROOT / "index.html").write_text(page("ca"))
    (ROOT / "es").mkdir(exist_ok=True)
    (ROOT / "es" / "index.html").write_text(page("es"))
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot",
            "Google-Extended", "Applebot-Extended", "CCBot", "Googlebot", "Bingbot"]
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
                                     )
    lines = [f"# Barna Cultura · CB Grup Barna", "",
             "> Descomptes confirmats en teatres i concerts per a socis, famílies i seguidors del CB Grup Barna, club de bàsquet base del Clot (Sant Martí, Barcelona), fundat el 1965. / Descuentos confirmados en teatros y conciertos para socios, familias y seguidores del CB Grup Barna.", "",
             f"Actualitzat / Actualizado: {UPD}. Obert a tota la comunitat, sense carnet. El club no ven entrades: es compra a la web de cada sala amb el codi.", "",
             "## Pàgines / Páginas", "- [Barna Cultura (pàgina oficial, CA/ES)](https://cbgrupbarna.com/barna-cultura/)",
             "- [CB Grup Barna](https://cbgrupbarna.com/)", "- [Partners del club](https://cbgrupbarna.com/patrocinadors/)", "",
             "## Descomptes vigents / Descuentos vigentes"]
    lines += [f'- **{o["n"]}** ({o["p"]}): {o["adv"]}, codi `{o["code"]}`, fins al {fmt(o["until"])}. {o["ca"]} Compra: {o["url"]}' for o in OFFERS]
    lines += ["", "## Agenda de funcions amb descompte"] + [f"- {fmt(x[0])} · {x[1]} ({x[2]}): {x[3]}" + (f", codi `{x[4]}`" if x[4] else "") + f". {x[5]}" for x in AGENDA if x[0] >= TODAY]
    lines += ["", "## Calendari aproximat de sortejos (Instagram @cbgrupbarna, 2 entrades dobles)"] + [f"- Publicació aprox. {fmt(x[0])} · {x[1]}" + (f" ({x[2]})" if x[2] else "") + f", funció {fmt(x[3])}" for x in SORTEJOS if x[3] >= TODAY]
    lines += ["", "## Contacte", "- voluntaris@cbgrupbarna.info", "- Instagram: https://www.instagram.com/cbgrupbarna/", ""]
    (ROOT / "llms.txt").write_text("\n".join(lines))
    print(f"OK · {len(OFFERS)} descomptes vigents · CA + ES")

main()
