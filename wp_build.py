#!/usr/bin/env python3
"""Genera wp-block.html: el contingut de la pàgina WordPress cbgrupbarna.com/barna-cultura/ (ID 20696).
Agafa index.html (CA) i es/index.html (ES) ja generats per build.py. Ús: python3 build.py && python3 wp_build.py"""
import re, json
from pathlib import Path

ROOT = Path(__file__).parent
COM = "https://cbgrupbarna.com/barna-cultura/"
ASSETS = "https://cultura.cbgrupbarna.info/"
SCOPE = "#cbgb-cultura"


def scope_css(css):
    out = []
    def rules(block, indent=""):
        res = []
        for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", block):
            sels = []
            for x in sel.split(","):
                x = x.strip()
                if x in (":root", "body"):
                    sels.append(SCOPE)
                elif x == "*":
                    sels.append(f"{SCOPE},{SCOPE} *")
                else:
                    sels.append(f"{SCOPE} {x}")
            decl = ";".join(d.strip() + ("" if "!important" in d else "!important")
                            for d in body.split(";") if d.strip())
            res.append(f"{indent}{','.join(sels)}{{{decl}}}")
        return res
    i = 0
    while i < len(css):
        m = re.compile(r"@media[^{]+\{").search(css, i)
        if not m:
            out += rules(css[i:]); break
        out += rules(css[i:m.start()])
        depth, j = 1, m.end()
        while depth:
            depth += {"{": 1, "}": -1}.get(css[j], 0); j += 1
        out.append(m.group(0) + "\n" + "\n".join(rules(css[m.end():j - 1])) + "\n}")
        i = j
    return "\n".join(out)


def main_of(path, lang):
    h = (ROOT / path).read_text()
    m = re.search(r"<main>(.*)</main>", h, re.S).group(1)
    m = re.sub(r'src="(\.\./)?logos/', f'src="{ASSETS}logos/', m)
    for i in ("grid", "q", "qinfo", "agenda", "sortejos"):
        m = m.replace(f'id="{i}"', f'id="{i}-{lang}"').replace(f'for="{i}"', f'for="{i}-{lang}"')
    t = json.loads(re.search(r"const T=(\{.*?\});", h).group(1))
    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S).group(1)
    return m, t, ld


css = scope_css((ROOT / "style.css").read_text())
css += f"\n{SCOPE} .langbar{{display:flex!important;justify-content:flex-end!important;gap:0!important;margin:0 0 8px!important}}"
css += f"\n{SCOPE} .langbar button{{all:unset;cursor:pointer;padding:6px 14px!important;font:700 13px Montserrat,sans-serif!important;border:1.5px solid #0A0A0C!important}}"
css += f"\n{SCOPE} .langbar button[aria-pressed=true]{{background:#0A0A0C!important;color:#fff!important}}"
css += f"\n{SCOPE}{{max-width:1120px;margin:0 auto;padding:0 16px 24px}}"

ca, tca, ld = main_of("index.html", "ca")
es, tes, _ = main_of("es/index.html", "es")
ld = ld.replace("https://cultura.cbgrupbarna.info/es/", COM).replace("https://cultura.cbgrupbarna.info/", COM)

js = """(function(){var R=document.getElementById('cbgb-cultura');if(!R)return;var T=%s;
var today=new Date().toISOString().slice(0,10);R.querySelectorAll('[data-until]').forEach(function(c){if(c.dataset.until<today)c.remove();});
var norm=function(x){return x.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();};
function setLang(l){R.querySelectorAll('[data-lang]').forEach(function(d){d.hidden=d.dataset.lang!==l;});
 R.querySelectorAll('.langbar button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l);});try{localStorage.setItem('bc-lang',l);}catch(e){}}
R.querySelector('.langbar').addEventListener('click',function(e){var l=e.target.dataset.l;if(l)setLang(l);});
var saved=null;try{saved=localStorage.getItem('bc-lang');}catch(e){}if(saved==='es'||(saved===null?/^es/.test(navigator.language):false))setLang('es');
R.querySelectorAll('[data-lang]').forEach(function(box){var l=box.dataset.lang,F='all',t=T[l];
 var items=[].slice.call(box.querySelectorAll('[data-s]'));items.forEach(function(i){i._s=norm(i.dataset.s+' '+i.textContent);});
 var q=box.querySelector('#q-'+l),info=box.querySelector('#qinfo-'+l);
 function apply(){var w=norm(q.value.trim()).split(/\\s+/).filter(Boolean),n=0;
  items.forEach(function(i){if(!i.isConnected)return;var okF=!i.classList.contains('card')||F==='all'||i.dataset.cat===F;
   var okQ=w.every(function(x){return i._s.indexOf(x)>-1;});i.hidden=!okF||!okQ;if(!i.hidden)n++;});
  box.querySelectorAll('.agenda,.sortejos').forEach(function(s){s.hidden=![].slice.call(s.querySelectorAll('[data-s]')).some(function(i){return !i.hidden;});});
  info.textContent=w.length?(n?t.sRes.replace('{n}',n):t.sNone):'';}
 q.addEventListener('input',apply);
 box.querySelector('.filters').addEventListener('click',function(e){var f=e.target.dataset.f;if(!f)return;F=f;
  box.querySelectorAll('.filters button').forEach(function(b){b.setAttribute('aria-pressed',b===e.target);});apply();});
 box.addEventListener('click',function(e){var b=e.target.closest('.copy');if(!b)return;
  if(navigator.clipboard)navigator.clipboard.writeText(b.dataset.c);b.textContent=t.copied;setTimeout(function(){b.textContent=t.copy;},1600);});
});})();""" % json.dumps({"ca": tca, "es": tes}, ensure_ascii=False)

assert "&" not in js, "JS amb & (WordPress el trenca)"
out = f"""<!-- wp:html -->
<div id="cbgb-cultura">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Montserrat:wght@400;500;700&display=swap" rel="stylesheet">
<style>
{css}
</style>
<div class="langbar" role="group" aria-label="Idioma / Idioma"><button type="button" data-l="ca" aria-pressed="true">CA</button><button type="button" data-l="es" aria-pressed="false">ES</button></div>
<div data-lang="ca" lang="ca">{ca}</div>
<div data-lang="es" lang="es" hidden>{es}</div>
<script type="application/ld+json">{ld}</script>
<script>{js}</script>
</div>
<!-- /wp:html -->
"""
# WordPress (wpautop/kses) trenca línies en blanc dins de wp:html en alguns temes: compactem
out = re.sub(r"\n\s*\n", "\n", out)
(ROOT / "wp-block.html").write_text(out)
print(f"wp-block.html · {len(out)//1024} KB")
