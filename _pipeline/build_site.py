import os, html, json, urllib.parse
import sys, json, glob
# usage: python3 build_site.py <businesses_dir_or_json...> <out_dir>
_args=sys.argv[1:-1]
BIZ=[]
for a in _args:
    for f in (sorted(glob.glob(a+'/*.json')) if not a.endswith('.json') else [a]):
        BIZ.append(json.load(open(f)))

OUT = sys.argv[-1]
os.makedirs(OUT, exist_ok=True)
U = "https://images.unsplash.com/photo-{}?auto=format&fit=crop&q=70&w={}"
# photo entries containing "/" are local files (e.g. assets/x.svg); others are Unsplash IDs
def img(p, w): return p if "/" in p else U.format(p, w)
DAYS = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
e = html.escape

CSS = """
:root{--bg:%(bg)s;--ink:%(ink)s;--soft:%(soft)s;--line:%(line)s;--brand:%(brand)s;--on:%(on)s;--acc:%(acc)s;--r:%(radius)s}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%%;scroll-behavior:smooth}
body{background:var(--bg);color:var(--ink);font:17px/1.6 '%(bfont)s',system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
img{display:block;width:100%%;height:100%%;object-fit:cover}
a{color:inherit}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
.wrap{max-width:1200px;margin:0 auto;padding:0 24px}
.note{background:var(--ink);color:var(--bg);font-size:13px;text-align:center;padding:7px 16px}
h1,h2,h3,.logo{font-family:'%(hfont)s',Georgia,serif;font-weight:500;letter-spacing:-.01em;line-height:1.08}
nav{display:flex;align-items:center;justify-content:space-between;height:72px;gap:24px}
.logo{font-size:22px;text-decoration:none}
.links{display:flex;gap:28px;align-items:center;font-size:15px}
.links a{text-decoration:none}
.links a:hover{text-decoration:underline;text-underline-offset:4px}
.links .tel{font-weight:600;font-variant-numeric:tabular-nums}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 24px;font:600 16px/1 '%(bfont)s',system-ui,sans-serif;text-decoration:none;border-radius:var(--r);transition:transform .15s,background .15s,box-shadow .15s,color .15s;cursor:pointer;border:0}
.btn.main{background:var(--acc);color:#fff}
.btn.main:hover{transform:translateY(-1px);box-shadow:0 6px 16px rgba(0,0,0,.15)}
.btn.main:active{transform:none}
.btn.line{border:1.5px solid currentColor;background:transparent;color:inherit}
.btn.line:hover{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.hero{min-height:calc(100dvh - 105px);display:grid;grid-template-columns:5fr 7fr;gap:48px;align-items:center;padding-bottom:40px}
.status{display:inline-flex;align-items:center;gap:8px;font-size:15px;color:var(--soft);margin-bottom:20px;min-height:22px}
.dot{width:9px;height:9px;border-radius:50%%;background:#9aa1a8}
.dot.open{background:#1f8a4c}
h1{font-size:clamp(40px,5.2vw,74px);margin-bottom:24px;max-width:13ch}
.sub{font-size:19px;color:var(--soft);max-width:36ch;margin-bottom:32px}
.ctas{display:flex;gap:12px;flex-wrap:wrap}
.rating{margin-top:24px;font-size:16px;color:var(--soft)}
.rating b{color:var(--ink)}
.ph{overflow:hidden;border-radius:var(--r);background:var(--line)}
.ph img{transition:transform .5s ease}
.ph:hover img{transform:scale(1.03)}
.hero .ph{height:min(78dvh,720px)}
section{padding:96px 0}
h2{font-size:clamp(32px,3.6vw,48px);margin-bottom:16px}
.intro{color:var(--soft);max-width:58ch;margin-bottom:40px}
.gal{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;padding-bottom:96px}
.gal .ph{aspect-ratio:1}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:32px}
.tab{min-height:44px;padding:0 18px;border:1.5px solid var(--line);background:transparent;border-radius:999px;font:600 15px '%(bfont)s',system-ui,sans-serif;color:var(--ink);cursor:pointer;transition:background .15s,border-color .15s}
.tab:hover{border-color:var(--ink)}
.tab[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.cats{columns:2;column-gap:64px}
.cat{break-inside:avoid;margin-bottom:40px}
.cat[hidden]{display:none}
.cat h3{font-size:24px;margin-bottom:8px}
.menu{list-style:none}
.menu li{display:grid;grid-template-columns:1fr auto auto;gap:16px;align-items:baseline;padding:14px 0;border-bottom:1px solid var(--line)}
.menu .d{color:var(--soft);font-size:15px;white-space:nowrap}
.menu .p{font-weight:600;font-variant-numeric:tabular-nums;min-width:3.2ch;text-align:right}
.menu.plain li{grid-template-columns:1fr}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;list-style:none;counter-reset:s}
.steps li{counter-increment:s;padding-top:20px;border-top:2px solid var(--ink)}
.steps li::before{content:counter(s);display:block;font:500 40px/1 '%(hfont)s',Georgia,serif;color:var(--acc);margin-bottom:16px}
.steps b{display:block;font-size:19px;margin-bottom:6px}
.steps p{color:var(--soft)}
.good{margin-top:48px;padding:24px 28px;background:color-mix(in srgb,var(--acc) 8%%,var(--bg));border-left:3px solid var(--acc);border-radius:var(--r)}
.good b{display:block;margin-bottom:8px}
.good ul{padding-left:20px;color:var(--soft)}
.good li+li{margin-top:4px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:start}
details{border-bottom:1px solid var(--line)}
summary{list-style:none;cursor:pointer;padding:20px 40px 20px 0;font-size:18px;font-weight:600;position:relative}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;right:4px;top:16px;font-size:26px;font-weight:400;transition:transform .2s}
details[open] summary::after{transform:rotate(45deg)}
details p{padding:0 0 20px;color:var(--soft);max-width:56ch}
.band{background:var(--brand);color:var(--on)}
.band .intro{color:var(--on);opacity:.85}
.band .btn.main{background:var(--on);color:var(--brand)}
.band .btn.line:hover{background:var(--on);color:var(--brand);border-color:var(--on)}
table{width:100%%;border-collapse:collapse;font-variant-numeric:tabular-nums}
td{padding:13px 0;border-bottom:1px solid rgba(255,255,255,.18)}
td+td{text-align:right;opacity:.85}
tr.today td{font-weight:600;opacity:1}
.addr{font-size:20px;margin-bottom:24px}
.acts{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:28px}
.contact{list-style:none;opacity:.9}
.contact li{padding:6px 0;overflow-wrap:anywhere}
.map{width:100%%;aspect-ratio:16/10;border:0;border-radius:var(--r);background:rgba(255,255,255,.1);margin-top:32px;display:block}
footer{padding:40px 0 48px;color:var(--soft);font-size:14px}
footer p+p{margin-top:6px}
.bar{display:none}
@keyframes in{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
@media (max-width:960px){.links a:not(.tel){display:none}.cats{columns:1}}
@media (max-width:860px){
 body{font-size:16px;padding-bottom:76px}
 .hero{grid-template-columns:1fr;gap:24px;min-height:auto;padding-top:4px}
 .hero .ph{order:-1;height:34dvh}
 .split{grid-template-columns:1fr;gap:40px}
 .steps{grid-template-columns:1fr;gap:28px}
 .gal{grid-template-columns:1fr 1fr;gap:12px;padding-bottom:64px}
 .gal .ph:nth-child(3){display:none}
 section{padding:64px 0}
 .links{display:none}
 .ctas .btn,.acts .btn{width:100%%}
 .tabs{flex-wrap:nowrap;overflow-x:auto;margin:0 -24px 24px;padding:0 24px;scrollbar-width:none}
 .tab{flex:none}
 .bar{display:flex;position:fixed;left:0;right:0;bottom:0;padding:10px 16px calc(10px + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid var(--line);z-index:10}
 .bar .btn{width:100%%}
}
"""

JS = """
(function(){
 var H=%(hours)s,TZ='%(tz)s';
 function nowLondon(){var f=new Intl.DateTimeFormat('en-GB',{timeZone:TZ,weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date());var o={};f.forEach(function(p){o[p.type]=p.value});return{d:['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].indexOf(o.weekday),m:(+o.hour%%24)*60+(+o.minute)}}
 function mins(t){var a=t.split(':');return a[0]*60+(+a[1])}
 function f12(t){var a=t.split(':'),h=+a[0],m=+a[1],ap=h<12?'am':'pm';h=h%%12||12;return h+(m?':'+(m<10?'0':'')+m:'')+ap}
 var names=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'];
 try{
  var n=nowLondon(),el=document.getElementById('status');
  var rows=document.querySelectorAll('[data-day]');if(rows[n.d])rows[n.d].classList.add('today');
  if(!H||!el)return;
  var t=H[n.d],txt,open=false;
  if(t&&n.m>=mins(t[0])&&n.m<mins(t[1])){open=true;txt='Open now, closes at '+f12(t[1])}
  else{for(var i=0;i<8;i++){var d=(n.d+i)%%7,h=H[d];if(!h)continue;if(i===0&&n.m<mins(h[0])){txt='Closed now, opens today at '+f12(h[0]);break}if(i>0){txt='Closed now, opens '+(i===1?'tomorrow':names[d])+' at '+f12(h[0]);break}}}
  el.innerHTML='<span class="dot'+(open?' open':'')+'"></span>'+txt;
 }catch(x){}
 var tabs=document.querySelectorAll('.tab');
 tabs.forEach(function(b){b.addEventListener('click',function(){var c=b.getAttribute('data-cat');tabs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});document.querySelectorAll('.cat').forEach(function(s){s.hidden=!(c==='all'||s.getAttribute('data-cat')===c)})})});
})();
"""

def fmt(t):
    h,m=map(int,t.split(":")); ap="am" if h<12 else "pm"; h12=h%12 or 12
    return f"{h12}{ap}" if m==0 else f"{h12}:{m:02d}{ap}"

def page(b):
    tel = (b.get("phone") or "").replace(" ", "")
    disp = (b.get("phone_disp") or ("0" + b["phone"][4:])) if tel else ""
    q = urllib.parse.quote(f'{b["name"]}, {b["address"]}')
    maps = f"https://www.google.com/maps/search/?api=1&query={q}"
    embed = f"https://maps.google.com/maps?q={q}&output=embed"
    ph = b["photos"]; place = b["kind"] == "place"
    cta_label, cta_url = b["cta"]
    cta_href = cta_url or f"tel:{tel}"
    ext = ' target="_blank" rel="noopener"' if cta_url else ""
    main_btn = f'<a class="btn main" href="{cta_href}"{ext}>{e(cta_label)}</a>'
    second = (f'<a class="btn line" href="tel:{tel}">Call {e(disp)}</a>' if cta_url and tel
              else f'<a class="btn line" href="{maps}" target="_blank" rel="noopener">Get directions</a>' if place or "garage" in b["slug"] else "")
    css = CSS % dict(b["pal"], radius=b["radius"], hfont=b["hfont"], bfont=b.get("bfont","Inter"))
    css += EXTRA_CSS + PREMIUM_CSS
    fonts = "family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Jost:wght@400;500"

    # menu
    cats = b["menu"]; priced = any(it[2] for _, items in cats for it in items)
    tabs = ""
    if len(cats) > 2:
        tabs = '<div class="tabs" role="group" aria-label="Filter by category"><button class="tab" data-cat="all" aria-pressed="true">All</button>' + \
               "".join(f'<button class="tab" data-cat="{e(c)}" aria-pressed="false">{e(c)}</button>' for c, _ in cats) + "</div>"
    def li(n, d, p):
        if not priced: return f"<li>{e(n)}</li>"
        return f'<li><span>{e(n)}</span><span class="d">{e(d or "")}</span><span class="p">{e(p or "")}</span></li>'
    menu = "".join(f'<div class="cat" data-cat="{e(c)}">{f"<h3>{e(c)}</h3>" if len(cats)>1 else ""}<ul class="menu{"" if priced else " plain"}">' +
                   "".join(li(*it) for it in items) + "</ul></div>" for c, items in cats)
    notice = f'<p class="notice">{e(b["notice"])}</p>' if b.get("notice") else ""
    menu_photo = "" if place else f'<div class="ph" style="aspect-ratio:4/5"><img src="{img(ph[1],900)}" alt="" loading="lazy" width="900" height="1125"></div>'
    menu_sec = (f'<section id="prices"><div class="wrap"><div class="head"><div class="rule"></div><h2>{e(b["menu_h"])}</h2><p class="intro">{e(b["menu_intro"])}</p></div>{tabs}<div class="cats">{menu}</div>{notice}</div></section>'
                if place else
                f'<section id="prices"><div class="wrap split"><div><h2>{e(b["menu_h"])}</h2><p class="intro">{e(b["menu_intro"])}</p>{menu}{notice}</div>{menu_photo}</div></section>')

    qs = b.get("quotes") or []
    quotes_sec = (f'<section id="reviews" class="qband"><div class="wrap"><div class="head"><h2>{e(b.get("quotes_h") or "What customers say on Google")}</h2><p class="intro">{"Short quotes from Google reviews." if b.get("rating_src") else b["rating"]+" out of 5 from "+b["reviews"]+" Google reviews."}</p></div><ul class="quotes">' +
                  "".join(f"<li><q>{e(x)}</q><span>Google review</span></li>" for x in qs) + "</ul></div></section>") if qs else ""
    fm = b.get("form")
    form_html = ""
    if fm:
        flds = "".join(f'<label class="{"full" if t=="textarea" else ""}">{e(l)}' + (f'<textarea name="{e(l)}"></textarea>' if t=="textarea" else f'<input name="{e(l)}" type="{t}"' + (' autocomplete="name"' if t=="text" and l=="Your name" else ' autocomplete="tel"' if t=="tel" else "") + ">") + "</label>" for l, t in fm["fields"])
        form_html = f'<h3 style="margin-top:48px">{e(fm["h"])}</h3><p class="intro">{e(fm["intro"])}</p><form class="req" data-to="{b["email"]}" data-subject="{e(fm["subject"])}">{flds}<button class="btn main" type="submit">{e(fm["button"])}</button></form>'
    steps = "".join(f"<li><b>{e(t)}</b><p>{e(d)}</p></li>" for t, d in b["steps"])
    good = "".join(f"<li>{e(g)}</li>" for g in b["good"])
    how = f'''<section id="book" style="padding-top:0"><div class="wrap"><h2>{b.get('book_h') or ('How to book' if place else 'How it works')}</h2><p class="intro">{"Three steps, start to finish." }</p>
<ol class="steps">{steps}</ol><div class="good"><b>Good to know</b><ul>{good}</ul></div>{form_html}</div></section>'''

    faq = "".join(f"<details><summary>{e(qq)}</summary><p>{e(a)}</p></details>" for qq, a in b["faq"])
    faq_sec = f'<section id="faq" style="padding-top:0"><div class="wrap split"><div><h2>Questions</h2><p class="intro">Quick answers to common questions.</p></div><div>{faq}</div></div></section>'

    if b["hours"] and all(b["hours"]) and len(set(map(tuple,b["hours"])))==1:
        h=b["hours"][0]; hrs = f'<tr><td>Every day</td><td>{fmt(h[0])} to {fmt(h[1])}</td></tr>'
    elif b["hours"]:
        hrs = "".join(f'<tr data-day="{i}"><td>{d}</td><td>{(fmt(h[0])+" to "+fmt(h[1])) if h else "Closed"}</td></tr>' for i, (d, h) in enumerate(zip(DAYS, b["hours"])))
    else:
        hrs = '<tr><td>Hours</td><td>Call to check today\'s hours</td></tr>'
    contact = [f'<li>Phone: <a href="tel:{tel}">{e(disp)}</a></li>'] if tel else []
    if b["sms"] and tel: contact.append(f'<li>Text: <a href="sms:{tel}">{e(disp)}</a></li>')
    if b["email"]: contact.append(f'<li>Email: <a href="mailto:{b["email"]}">{e(b["email"])}</a></li>')
    if b["instagram"]: contact.append(f'<li>Instagram: <a href="https://www.instagram.com/{b["instagram"]}/" target="_blank" rel="noopener">@{e(b["instagram"])}</a></li>')
    band_second = f'<a class="btn line" href="{maps}" target="_blank" rel="noopener">Get directions</a>' if (place or "garage" in b["slug"]) else ""
    visit = f'''<section class="band" id="visit"><div class="wrap split">
 <div><h2>{('Opening hours and address' if b['hours'] else 'Address and contact') if place else 'Hours, area and contact'}</h2><p class="addr">{e(b["address"])}</p>
  <div class="acts">{main_btn}{band_second}</div><ul class="contact">{"".join(contact)}</ul></div>
 <div><table>{hrs}</table>{f'<iframe class="map" title="Map of {e(b["name"])}" src="{embed}" loading="lazy"></iframe>' if place or "garage" in b["slug"] else ""}</div>
</div></section>'''

    gallery = "".join(f'<div class="ph"><img src="{img(p,800)}" alt="" loading="lazy" width="800" height="800"></div>' for p in ph[1:4]) if place else ""
    navlinks = f'<div class="links"><a href="#prices">{e(b["menu_h"])}</a><a href="#book">{b.get('book_h') or ("How to book" if place else "How it works")}</a><a href="#faq">Questions</a><a href="#visit">{"Find us" if place else "Contact"}</a>{f'<a class="tel" href="tel:{tel}">{e(disp)}</a>' if tel else ''}</div>'
    hours_js = json.dumps(b["hours"]) if b["hours"] else "null"
    _h = b["h1"]
    h1_html = (e(_h.split(", ",1)[0]) + ", <em>" + e(_h.split(", ",1)[1]) + "</em>") if ", " in _h else e(_h)

    return f"""<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(b["name"])} | {e(b["h1"])}</title>
<meta name="description" content="{e(b["h1"])}. {e(b["sub"])}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<div class="note">Preview made for {e(b["name"])}. Not the official site yet.</div>
<div class="top"><div class="wrap"><nav><a class="logo" href="#">{e(b["name"])}</a>{navlinks}</nav></div></div>
<header class="hero2">
 <img src="{img(ph[0],2000)}" alt="" width="2000" height="1300" fetchpriority="high">
 <div class="wrap txt">
  <p class="status" id="status" aria-live="polite"></p>
  <h1>{h1_html}</h1>
  <p class="sub">{e(b["sub"])}</p>
  <div class="ctas">{main_btn}{second}</div>
  <p class="rating"><b>{b["rating"]} out of 5</b> from {b["reviews"]} {("reviews on "+e(b["rating_src"])) if b.get("rating_src") else ("reviews on <a href=\"" + maps + "\" target=\"_blank\" rel=\"noopener\">Google</a>")}</p>
 </div>
</header>
{f'<div class="wrap"><div class="gal">{gallery}</div></div>' if gallery else ''}
{menu_sec}
{quotes_sec}
{how}
{faq_sec}
{visit}
<footer class="pf"><div class="wrap">
 <div class="cols"><div><span class="logo">{e(b["name"])}</span><p>{e(b["address"])}</p></div>
 <div><h4>Contact</h4>{f'<p><a href="tel:{tel}">{e(disp)}</a></p>' if tel else ''}{f'<p><a href="mailto:{b["email"]}">{e(b["email"])}</a></p>' if b["email"] else ''}</div></div>
 <p class="fine">{("Drawings are stand-ins" if all("/" in x for x in ph) else "Photos are stand-ins from Unsplash")+", to be replaced with the business&#x27;s own photos."}</p>
</div></footer>
<div class="bar">{main_btn}</div>
<script>document.querySelectorAll("form.req").forEach(function(f){{f.addEventListener("submit",function(ev){{ev.preventDefault();var b=[];f.querySelectorAll("input,textarea").forEach(function(i){{if(i.value)b.push(i.name+": "+i.value)}});location.href="mailto:"+f.dataset.to+"?subject="+encodeURIComponent(f.dataset.subject)+"&body="+encodeURIComponent(b.join("\\n"))}})}});</script>
<script>{JS % dict(hours=hours_js, tz=b.get('tz','Europe/London'))}</script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15/dist/ScrollTrigger.min.js"></script>
<script>
if(window.gsap&&window.ScrollTrigger){{gsap.registerPlugin(ScrollTrigger);var mm=gsap.matchMedia();
mm.add("(prefers-reduced-motion: no-preference)",function(){{
gsap.from(".hero2 .txt > *",{{y:16,opacity:0,duration:.7,stagger:.07,ease:"power2.out"}});
gsap.from(".hero2 > img",{{scale:1.06,duration:2.2,ease:"power2.out"}});
}});}}
</script>
</body></html>"""

PREMIUM_CSS = r"""
body{font-family:'Jost',system-ui,sans-serif;letter-spacing:.005em}
h1,h2,h3,.logo{font-family:'Cormorant Garamond',Georgia,serif;font-weight:400;letter-spacing:-.015em}
h1 em,h2 em{font-style:italic}
.btn{border-radius:999px;font-family:'Jost',system-ui,sans-serif;font-weight:500;letter-spacing:.02em}
.btn.main{background:var(--brand);color:var(--on)}
.btn.main:hover{filter:brightness(.92)}
.tab{border-width:1px;font-family:'Jost',system-ui,sans-serif;font-weight:500}
.tab[aria-pressed=true]{background:var(--brand);border-color:var(--brand);color:var(--on)}
.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:saturate(1.4) blur(10px);box-shadow:0 1px 0 var(--line)}
nav{height:72px}
.logo{font-size:26px}
.links .tel{font-weight:500;color:var(--soft)}
.hero2{position:relative;min-height:calc(100dvh - 110px);display:flex;align-items:flex-end;overflow:hidden;color:#fff}
.hero2>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero2::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(15,15,14,.78) 0%,rgba(15,15,14,.45) 45%,rgba(15,15,14,0) 78%),linear-gradient(0deg,rgba(15,15,14,.5),rgba(15,15,14,0) 40%)}
.hero2 .txt{position:relative;z-index:1;width:100%;padding-top:96px;padding-bottom:88px}
.hero2 h1{font-size:clamp(52px,7vw,104px);line-height:.98;max-width:12ch;margin-bottom:28px;color:#fff}
.hero2 .sub{color:#EEE9E1;max-width:38ch}
.hero2 .status,.hero2 .rating{color:#EEE9E1}.hero2 .rating b{color:#fff}
.hero2 .btn.main{background:#fff;color:#141413}.hero2 .btn.main:hover{background:#F3EFE8;filter:none}
.hero2 .btn.line{color:#fff;border-color:rgba(255,255,255,.7)}.hero2 .btn.line:hover{background:#fff;color:#141413;border-color:#fff}
.gal{padding-top:32px}
.gal .ph{aspect-ratio:4/5;border-radius:4px}
.head{text-align:center;max-width:720px;margin:0 auto 48px}
.head .intro{margin:0 auto}
.rule{width:56px;height:1px;background:var(--acc);margin:0 auto 24px}
h2{font-size:clamp(40px,4.6vw,62px)}
.cat h3{font-size:30px;font-style:italic}
.menu li{border-bottom-color:var(--line)}
.qband{background:var(--brand);color:var(--on)}
.qband .intro{color:var(--on);opacity:.85}
.quotes li{border:0;border-top:1px solid color-mix(in srgb,var(--on) 35%,transparent);background:transparent;padding:20px 0 0}
.quotes q{font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-size:28px;line-height:1.3}
.quotes span{color:var(--on);opacity:.8}
.steps li{border-top:1px solid var(--acc)}
.steps li::before{font-style:italic}
.good{border-radius:6px}
.map{border-radius:6px}
footer.pf{background:#161614;color:#CFCAC0;padding:72px 0 40px;font-size:15px}
.pf .cols{display:grid;grid-template-columns:2fr 1fr;gap:40px;margin-bottom:40px}
.pf .logo{display:block;color:#F6F2EB;font-size:30px;margin-bottom:8px}
.pf h4{font:500 15px 'Jost',system-ui,sans-serif;color:#F6F2EB;margin-bottom:8px}
.pf a{color:#CFCAC0;text-decoration:none}.pf a:hover{color:#fff}
.pf .fine{border-top:1px solid rgba(255,255,255,.12);padding-top:20px;font-size:13px}
.bar{background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(10px)}
@media (max-width:860px){
 .hero2{min-height:78dvh}
 .hero2::after{background:linear-gradient(0deg,rgba(15,15,14,.85) 0%,rgba(15,15,14,.6) 55%,rgba(15,15,14,.45) 100%)}
 .hero2 .txt{padding-bottom:40px}
 .gal .ph:nth-child(3){display:none}
 .pf .cols{grid-template-columns:1fr}
 .quotes q{font-size:24px}
}
@media (max-width:480px){.hero2 h1{font-size:50px}}
"""

EXTRA_CSS = r"""
.quotes{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;list-style:none}
.quotes li{border:1px solid var(--line);padding:24px;background:#fff8}
.quotes q{display:block;font-size:18px;line-height:1.5;quotes:"\201C" "\201D"}
.quotes span{display:block;margin-top:12px;color:var(--soft);font-size:15px}
@media(max-width:760px){.quotes{grid-template-columns:1fr;gap:12px}}
.notice{margin-top:24px;color:var(--soft);font-size:14px;max-width:62ch}
form.req{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:32px;max-width:760px}
form.req label{display:grid;gap:6px;font-size:15px;font-weight:600}
form.req .full{grid-column:1/-1}
form.req input,form.req textarea{font:inherit;font-size:16px;min-height:48px;padding:10px 12px;border:1px solid var(--soft);background:#fff;color:var(--ink);border-radius:var(--r,0)}
form.req textarea{min-height:110px}
form.req button{grid-column:1/-1;justify-self:start}
@media(max-width:760px){form.req{grid-template-columns:1fr}form.req button{justify-self:stretch}}
"""

for b in BIZ:
    open(f"{OUT}/{b['slug']}.html", "w").write(page(b))
    print("wrote", b["slug"])
