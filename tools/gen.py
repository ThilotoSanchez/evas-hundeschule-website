#!/usr/bin/env python3
# Erzeugt die statischen Seiten, damit Navigation und Footer überall gleich sind.
# Aufruf: python3 tools/gen.py (schreibt die HTML-Dateien ins Hauptverzeichnis)
import os, html

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = {  # Schlüssel: (Dateiname in images/, Fotograf:in auf Unsplash)
 "welpe": ("welpe-liegt-im-gras", "Mia Anderson"),
 "leckerli": ("hund-wartet-auf-leckerli", "Dogfluence.com"),
 "bindung": ("frau-spielt-mit-hund-im-gras", "Richard Brutyo"),
 "tenne": ("holztenne-innenraum", "Jan Allbeck"),
 "agility": ("hund-springt-ueber-agility-huerde", "Roger Chapman"),
 "faehrte": ("hund-mit-nase-am-boden-faehrte", "Sydney Moore"),
 "anfahrt": ("landstrasse-zwischen-wiesen-und-bergen", "Anjith Paul"),
}
# Eigene Fotos von Eva (images/NAME.jpg 1000 px breit, images/NAME-600.jpg 600 px breit)
LOCAL = {
 "bank":  ("eva-mit-hunden-bank", 1000, 1333, "Eva sitzt lächelnd im Gras, um sie herum fünf große Hunde vor einer Bank unter einem Baum", "50% 75%"),
 "haus":  ("gruppe-vor-dem-haus", 1000, 1333, "Hundehalter mit ihren Hunden stehen auf der sonnigen Wiese vor dem Haus der Hundeschule", "50% 40%"),
 "welpentraining": ("welpentraining-dackelwelpe", 1000, 1333, "Eine Trainerin hockt auf der Wiese und übt mit einem jungen Dackelwelpen an der Leine", "50% 65%"),
 "eva": ("eva-mit-rottweiler", 952, 956, "Eva kniet im Freien und hat den Arm um ihren Rottweiler gelegt, beide schauen freundlich in die Kamera", "50% 40%"),
 "geschichte": ("eva-und-freundin-mit-chihuahua", 1000, 750, "Zwei lachende Frauen halten einen kleinen beigen Chihuahua im Arm, im Hintergrund ein Haus", "50% 40%"),
 "kontakt": ("frau-mit-rottweiler-und-welpe", 1000, 1333, "Eine Frau mit Kappe hockt im Herbstlaub neben einem Rottweiler, vor ihr steht ein kleiner Welpe", "50% 0%"),
 "gespraech": ("frau-uebt-mit-rottweiler-auf-wiese", 1000, 1333, "Eine Frau mit Kappe übt auf der Wiese mit einem Rottweiler, der aufmerksam zu ihrer Hand schaut", "50% 30%"),
 "gruppe1": ("hundehalter-mit-hunden-auf-der-wiese", 1000, 1333, "Hundehalter stehen mit ihren Hunden auf der sonnigen Wiese der Hundeschule, zwei Leonberger und zwei Rottweiler begrüßen sich", "50% 35%"),
 "gruppe2": ("rottweiler-wartet-auf-der-wiese", 1000, 1333, "Ein Rottweiler wartet ruhig im Gras, im Hintergrund sitzt eine Frau auf einer Bank", "50% 50%"),
 "gruppe3": ("hundehalter-streicheln-hunde-in-der-gruppe", 1000, 1233, "Zwei Hundehalter streicheln ihre Hunde, einen Leonberger und einen braunen Hund, in der Gruppe", "50% 30%"),
 "uebung": ("gruppe-uebung-wiese", 1000, 1333, "Mehrere Teams üben auf der Wiese der Hundeschule, die Hunde warten ruhig neben ihren Menschen", "50% 55%"),
}
TEL = "0152/34124401"
TEL_HREF = "tel:+4915234124401"
WA = "https://wa.me/4915234124401"
WA_HELLO = WA + "?text=Hallo%20Eva%2C%20ich%20m%C3%B6chte%20ein%20Kennenlerngespr%C3%A4ch%20vereinbaren."

ARROW = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M3 10h13M11 4l6 6-6 6"/></svg>'
PERSON = '<svg viewBox="0 0 200 250" aria-hidden="true"><circle cx="100" cy="95" r="44"/><path d="M14 250c0-66 38-104 86-104s86 38 86 104z"/></svg>'
PAW = '<svg viewBox="-24 -26 48 48" aria-hidden="true"><ellipse cx="0" cy="8" rx="12" ry="10"/><ellipse cx="-14" cy="-6" rx="4.5" ry="6" transform="rotate(-22 -14 -6)"/><ellipse cx="-5" cy="-14" rx="4.5" ry="6.5"/><ellipse cx="6" cy="-14" rx="4.5" ry="6.5"/><ellipse cx="15" cy="-6" rx="4.5" ry="6" transform="rotate(22 15 -6)"/></svg>'

NAV = [("training", "Training"), ("ablauf", "So läuft's ab"), ("ueber-eva", "Über Eva"),
       ("stimmen", "Stimmen"), ("kontakt", "Anfahrt &amp; Kontakt")]

VOICES = [
 ("Wow. Des war heut voll die gute Stunde für mich/uns. Danke. Hat sich nicht nach Arbeit angefühlt.", "Sarah B."),
 ("Wir haben viel über uns mit unserem pelzigen Mitbewohner gelernt. Sehr zu empfehlen!", "Markus B."),
 ("Beste Hundeschule. Souveränes, liebevolles und auf jeden Hund und Halter bestens abgestimmtes Training. Und ein freundschaftliches, sogar fast familiäres Miteinander. Wir genießen unsere Samstage bei euch. Danke liebe Eva 😘", "Sandra T."),
 ("Ich bin sehr zufrieden. Mein Hund und ich haben sehr viel über Hunde und Menschen gelernt. Die familiäre Atmosphäre und der freundliche Umgang miteinander tun gut. Wir freuen uns immer auf die Trainingsstunde. Liebe Grüße, Petra", "Petra K."),
 ("Die beste Hundeschule jemals!! Super Training. Die beste Trainerin, die man haben kann. Meine Hunde lernen in einer schönen Umgebung und mit viel Geduld, sich zu benehmen 🙏🏼", "Haruka N."),
 ("Mega gut, souverän und top Service. Bin seit knapp 7 Monaten da und werde auch weiterhin kommen. Habe dort so viel über meinen Hund und mich gelernt. Einfach top", "Mike K."),
 ("Eine der besten Hundeschulen überhaupt. Hier wird Mensch wie Hund erzogen. Das Band, die Leine, muss für beide passen. Und hier lernt erst der Besitzer, dann der Hund. Auch ist es sehr familiär, hier wird man nicht einfach abgefertigt. Für Tratsch und Klatsch ist immer Zeit. Hier steckt sehr viel Liebe drin 🥰🐶🐕", "Eva R."),
 ("Gehe seit einem halben Jahr hin. Die Hunde bekommen eine sehr gute Ausbildung dort, der Umgang mit allen Leuten ist sehr herzlich. Und Eva ist ein wahrer Profi beim Hundetraining! Gute Einrichtungen, selbst bei Regen. Immer ein großer Spaß für Hund und Mensch.", "Matthias G."),
 ("Ich möchte Evas Hundeschule wärmstens empfehlen. Der Ort ist super für Hunde jeden Alters und Stils. Eva ist eine großartige Trainerin mit viel Wissen, aber noch wichtiger, eine tolle Person. Sie lässt jeden sich so willkommen fühlen wie in einer Familie. Unsere Frida freut sich immer, dorthin zu gehen und ihre tollen Hundefreunde zu treffen, und wir freuen uns auch, ihre super netten Besitzer kennenzulernen. Die Einrichtungen sind geräumig und für jedes Wetter gut organisiert, und die unglaubliche Aussicht auf unsere Allgäuer Alpen ist unschlagbar! Ein großartiger Ort.", "Adriana C."),
]
HOME_VOICES = [VOICES[4], VOICES[6], VOICES[2]]  # Haruka N., Eva R., Sandra T. (wörtlich)


def img(key, w, h, alt, eager=False, cls=""):
    name = IMG[key][0]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="images/{name}.jpg" srcset="images/{name}-600.jpg 600w, images/{name}.jpg 1000w" '
            f'sizes="(min-width:56rem) 40vw, 100vw" width="{w}" height="{h}" alt="{html.escape(alt)}" {load}>')


def limg(key, sizes="(min-width:56rem) 40vw, 100vw", eager=False, cls="", alt=None):
    name, w, h, a, pos = LOCAL[key]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="images/{name}.jpg" srcset="images/{name}-600.jpg 600w, images/{name}.jpg {w}w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{html.escape(alt if alt is not None else a)}" style="object-position:{pos}" {load}>')


def lphoto(key, ratio="r-54", shape="", eager=False, extra="", sizes="(min-width:56rem) 40vw, 100vw"):
    return f'<figure class="photo {ratio} {shape} {extra}">{limg(key, sizes, eager)}</figure>'


def photo(key, w, h, alt, ratio="r-54", shape="", eager=False, extra=""):
    return f'<figure class="photo {ratio} {shape} {extra}">{img(key, w, h, alt, eager)}</figure>'


def ph(kind, caption, ratio="r-45", shape="arch", extra=""):
    svg = PERSON if kind == "person" else PAW
    cls = "ph paw" if kind != "person" else "ph"
    return (f'<figure class="{cls} {ratio} {shape} {extra}"><!-- BEISPIEL: Platzhalter, durch echtes Foto ersetzen -->{svg}'
            f'<figcaption>{caption}</figcaption></figure>')


def avatar(name):
    return f'<span class="avatar" aria-hidden="true">{PERSON}<b>{name[0]}</b></span><!-- BEISPIEL: Platzhalter für Kundenfoto -->'


def head(page, title, desc, og_title=None):
    return f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:title" content="{og_title or title}">
<meta property="og:description" content="{desc}">
<!-- BEISPIEL: og:url und og:image setzen, sobald Domain und echtes Foto feststehen -->
<meta name="theme-color" content="#344e41">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,800;1,9..144,400;1,9..144,600&family=Figtree:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
{JSONLD if page == "index" else ""}
</head>
<body data-page="{page}">
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Evas Hundeschule, zur Startseite">
      <svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><ellipse cx="16" cy="21" rx="7" ry="6"/><ellipse cx="6.5" cy="13" rx="2.8" ry="3.6" transform="rotate(-20 6.5 13)"/><ellipse cx="12.5" cy="7.5" rx="2.8" ry="3.8"/><ellipse cx="19.5" cy="7.5" rx="2.8" ry="3.8"/><ellipse cx="25.5" cy="13" rx="2.8" ry="3.6" transform="rotate(20 25.5 13)"/></svg>
      Evas Hundeschule
    </a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menü öffnen"><span></span><span></span><span></span></button>
    <nav class="menu" id="menu" aria-label="Hauptnavigation">
      {"".join(f'<a href="{s}.html" data-page="{s}">{l}</a>' for s, l in NAV)}
      <a class="btn" href="kontakt.html#anmelden">Kennenlerngespräch vereinbaren</a>
    </nav>
  </div>
  <div class="leash" aria-hidden="true"><i id="leash"></i></div>
</header>
<main id="inhalt">
'''


JSONLD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Evas Hundeschule",
  "description": "Gewaltfreies Hundetraining im Allgäu: Welpenstunde, Gruppenstunde für Junghunde bis ins hohe Alter, Einzelstunde.",
  "telephone": "+49 152 34124401",
  "founder": { "@type": "Person", "name": "Eva Kupzok" },
  "address": { "@type": "PostalAddress", "streetAddress": "Gries 1", "postalCode": "87452", "addressLocality": "Altusried/Krugzell", "addressCountry": "DE" }
}
</script>'''


def foot():
    names = ", ".join(sorted({v[1] for v in IMG.values()}))
    return f'''</main>
<footer>
  <div class="wrap">
    <p class="foot-big">Das Ziel ist Lebensfreude.</p>
    <div class="foot-grid">
      <div>
        <h2>Evas Hundeschule</h2>
        <address>Gries 1<br>87452 Altusried/Krugzell<br>
        <a href="{TEL_HREF}">{TEL}</a><br>
        <a href="{WA_HELLO}" rel="noopener">WhatsApp schreiben</a></address>
      </div>
      <div>
        <h2>Seiten</h2>
        {"<br>".join(f'<a href="{s}.html">{l}</a>' for s, l in NAV)}
      </div>
      <div>
        <h2>Rechtliches</h2>
        <a href="impressum.html">Impressum</a><br>
        <a href="datenschutz.html">Datenschutz</a>
      </div>
    </div>
    <details class="credits">
      <summary>Bildnachweis</summary>
      <p>Fotos von <a href="https://unsplash.com/?utm_source=evas_hundeschule&amp;utm_medium=referral">Unsplash</a>: {names}. Die Fotos von Eva, ihren Hunden und der Hundeschule sind eigene Aufnahmen; die übrigen Unsplash-Fotos sind Platzhalter und werden nach und nach ersetzt.</p>
    </details>
    <p class="legal">© <span class="year">2026</span> Evas Hundeschule · Eva Kupzok</p>
  </div>
</footer>
<script src="assets/app.js" defer></script>
</body>
</html>
'''


def wave():
    return '<svg class="wave" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true"><path d="M0 80V40C180 0 360 0 540 28s360 52 540 20c140-24 260-30 360-6v38z"/></svg>'


def cta_band(dark=False, title="Lust auf ein Kennenlerngespräch?"):
    cls = "section dark" if dark else "section"
    return f'''<section class="{cls} cta-band" aria-labelledby="h-cta">
  <div class="wrap">
    <p class="eyebrow">Der erste Schritt</p>
    <h2 class="big rv" id="h-cta">{title}</h2>
    <p class="lead rv" style="margin-top:var(--s3)">Ruf Eva an oder schreib ihr bei WhatsApp. Wenn sie nicht rangehen kann, ruft sie zurück.</p>
    <div class="btn-row rv">
      <a class="btn" href="{TEL_HREF}">Eva anrufen {ARROW}</a>
      <a class="btn ghost" href="{WA_HELLO}" rel="noopener">WhatsApp schreiben</a>
    </div>
  </div>
</section>
'''


def voice_card(text, name):
    return (f'<figure class="voice rv"><blockquote>{text}</blockquote>'
            f'<header>{avatar(name)}<cite>{name}</cite></header></figure>')


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- STARTSEITE
def stage_html():
    drops = "".join(
        f'<rect class="drop" style="--d:{d}" x="{x}" y="0" width="3" height="18" rx="1.5"/>'
        for x, d in [(30, 0), (80, .5), (130, .2), (180, .8), (230, .35), (280, .65), (330, .1), (380, .9), (430, .45), (470, .7)])
    return f'''<div class="stage rv" id="stage" role="img" aria-label="Foto: die Wiese bei Sonne, bei Regen die Tenne">
        {limg("haus", sizes="(min-width:56rem) 50vw, 100vw", cls="s-sun", alt="")}
        {img("tenne", 1000, 800, "", cls="s-rain")}
        <svg class="rain-fx" viewBox="0 0 500 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{drops}</svg>
      </div>'''


def index():
    p = head("index",
             "Evas Hundeschule – Hundetraining im Allgäu, gewaltfrei und persönlich",
             "Evas Hundeschule in Altusried/Krugzell: gewaltfreies Hundetraining im Allgäu. Welpenstunde, Gruppenstunde und Einzelstunde. Vereinbare ein Kennenlerngespräch mit Eva.",
             "Evas Hundeschule – Das Ziel ist Lebensfreude.")
    p += f'''
<section class="hero" id="top" aria-labelledby="h-hero">
  <div class="wrap hero-grid">
    <div>
      <h1 id="h-hero">Das Ziel ist <em>Lebensfreude.</em></h1>
      <p class="claim">Hundetraining im Allgäu – gewaltfrei, persönlich, auf euch zugeschnitten.</p>
      <div class="cta-row">
        <a class="btn" href="kontakt.html#anmelden">Kennenlerngespräch vereinbaren {ARROW}</a>
        <a class="tlink desk-only" href="{TEL_HREF}">unkompliziert per WhatsApp oder Anruf: {TEL}</a>
      </div>
      <p class="note">Altusried/Krugzell · Gruppen mit 3 bis 10 Teams · Freitag und Samstag</p>
    </div>
    {lphoto("bank", "r-54", "arch hero-photo", eager=True, sizes="(min-width:56rem) 32rem, 100vw")}
  </div>
  <div class="scene" aria-hidden="true">
    <svg viewBox="0 0 1440 520" preserveAspectRatio="xMidYMax slice" width="1440" height="520">
      <circle class="sun" cx="1130" cy="190" r="70" fill="var(--sage)" opacity=".9"/>
      <path class="ridge-1" d="M0 300 L120 210 L210 270 L360 120 L470 240 L560 190 L700 300 L840 170 L960 270 L1090 200 L1230 290 L1340 230 L1440 280 V520 H0Z"/>
      <path class="ridge-2" d="M0 380 C160 300 260 340 400 300 C560 255 640 360 820 330 C1000 300 1120 250 1260 300 C1340 328 1400 320 1440 310 V520 H0Z"/>
      <path class="ridge-3" d="M0 440 C200 390 360 430 560 405 C760 380 960 340 1180 385 C1300 408 1380 400 1440 390 V520 H0Z"/>
      <path class="ridge-4" d="M0 490 C240 455 480 480 720 460 C960 440 1200 455 1440 470 V520 H0Z"/>
      <g class="paws">
        {"".join(f'<g class="p" style="--k:{i}"><use href="#paw" transform="translate({x} {y}) rotate(-6) scale(.8)"/></g>' for i, (x, y) in enumerate([(150,463),(250,452),(360,463),(470,450),(585,460),(700,445),(820,452),(940,440)]))}
      </g>
      <defs><g id="paw" class="paw"><ellipse cx="0" cy="8" rx="12" ry="10"/><ellipse cx="-14" cy="-6" rx="4.5" ry="6" transform="rotate(-22 -14 -6)"/><ellipse cx="-5" cy="-14" rx="4.5" ry="6.5"/><ellipse cx="6" cy="-14" rx="4.5" ry="6.5"/><ellipse cx="15" cy="-6" rx="4.5" ry="6" transform="rotate(22 15 -6)"/></g></defs>
    </svg>
  </div>
</section>

<section class="section" aria-labelledby="h-angebot">
  <div class="wrap">
    <p class="eyebrow">Training</p>
    <h2 class="big rv" id="h-angebot">Eine Stunde, die zu euch passt.</h2>
    <div class="bento">
      <a class="tile big rv" href="training.html#gruppe">
        {limg("haus", sizes="(min-width:56rem) 50vw, 100vw")}
        <div class="tile-body"><h3>Junghunde bis ins hohe Alter</h3><p>Es ist nie zu spät. Gruppenstunde in kleiner Runde, mit 3 bis 10 Teams.</p><span class="go">Mehr zur Gruppenstunde {ARROW}</span></div>
      </a>
      <a class="tile rv" style="--i:1" href="training.html#welpen">
        {limg("welpentraining", sizes="(min-width:56rem) 30vw, 100vw")}
        <div class="tile-body"><h3>Welpenstunde</h3><p>Ruhig starten. Welpen lernen die Welt kennen, ganz in ihrem Tempo.</p><span class="go">Mehr zur Welpenstunde {ARROW}</span></div>
      </a>
      <a class="tile rv" style="--i:2" href="training.html#einzel">
        {img("leckerli", 700, 560, "Ein Hund wartet gespannt auf ein Leckerli")}
        <div class="tile-body"><h3>Einzelstunde</h3><p>Nur ihr und Eva, genau auf euer Thema zugeschnitten.</p><span class="go">Mehr zur Einzelstunde {ARROW}</span></div>
      </a>
    </div>
    <p class="also rv">Dazu gibt es Hausbesuche, Agility, Fährtentraining und Begleithund. <a class="tlink" href="training.html">Alle Angebote mit Terminen ansehen</a></p>
  </div>
</section>

<section class="section dark stance" aria-labelledby="h-stance">
  <div class="wrap">
    <div class="stance-grid">
      <div>
        <p class="eyebrow">Evas Haltung</p>
        <h2 class="statement rv" id="h-stance">Wir arbeiten mit <b>Bindung und Vertrauen</b>, nicht mit Druck.</h2>
      </div>
      {photo("bindung", 800, 640, "Eine Frau sitzt im Gras und spielt mit ihrem Hund", "r-54", "round-l rv")}
    </div>
    <ol class="promises">
      <li class="promise rv"><span class="n">eins</span><h3>Gewaltfrei</h3><p>Eva arbeitet ohne tierschutzrelevante Hilfsmittel und liest die Körpersprache deines Hundes.</p></li>
      <li class="promise rv"><span class="n">zwei</span><h3>Persönlich</h3><p>Am Anfang steht ein Kennenlerngespräch. Danach trainiert ihr in der Gruppe oder in der Einzelstunde.</p></li>
      <li class="promise rv"><span class="n">drei</span><h3>Alltagstauglich</h3><p>Mensch und Hund lernen gleichermaßen: auf der Wiese, in der Tenne und im echten Leben.</p></li>
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="h-eva">
  <div class="wrap eva-grid">
    <div class="eva-photos rv">
      {lphoto("eva", "r-45", "arch main", sizes="(min-width:56rem) 30vw, 100vw")}
      {ph("dog", "", "r-45", "mini a sm")}
    </div>
    <div>
      <p class="eyebrow">Eva Kupzok</p>
      <h2 class="big rv" id="h-eva">Eva trainiert mit euch. Chito arbeitet mit.</h2>
      <div class="prose rv" style="margin-top:var(--s3)">
        <p>Die Begeisterung für Hunde begann bei den Hunden ihrer Großeltern. Mit 20 bekam Eva eine Appenzeller Sennenhündin und lernte so einen erfahrenen Hundetrainer kennen. Er wurde über zwölf Jahre ihr Lehrmeister. Auch ihr Rottweiler Chito hilft heute mit im Training.</p>
        <p style="margin-top:var(--s3)"><a class="btn" href="ueber-eva.html">Evas Geschichte lesen {ARROW}</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section dark forest" aria-labelledby="h-ablauf">
  <div class="wrap">
    <p class="eyebrow">So läuft's ab</p>
    <h2 class="big rv" id="h-ablauf">In drei Schritten vom Fragezeichen zum Training.</h2>
    <ol class="steps">
      <li class="step rv"><div><h3>Kennenlerngespräch</h3><p>Ihr erzählt, was euch beschäftigt. Eva schaut sich Hund und Mensch an.</p></div></li>
      <li class="step rv" style="--i:1"><div><h3>Euer Plan</h3><p>Eva sagt, welche Stunde zu euch passt und was ihr als Erstes übt.</p></div></li>
      <li class="step rv" style="--i:2"><div><h3>Training</h3><p>Ihr startet auf der Wiese oder in der Tenne, in eurem Tempo.</p></div></li>
    </ol>
    <div class="steps-cta rv"><a class="btn ghost" href="ablauf.html">Den Ablauf im Detail {ARROW}</a></div>
  </div>
</section>

<section class="section" id="ort" aria-labelledby="h-ort">
  <div class="wrap place-grid">
    <div>
      <p class="eyebrow">Trainingsort</p>
      <h2 class="big rv" id="h-ort">Bei <em>jedem</em> Wetter ist Platz für euch.</h2>
      <div class="toggle on-sand rv" role="group" aria-label="Wetter wählen">
        <button type="button" id="b-sun" aria-pressed="true">Sonne</button>
        <button type="button" id="b-rain" aria-pressed="false">Regen</button>
      </div>
      <div class="place-text" aria-live="polite">
        <div class="pane on" id="p-sun"><p class="lead">Bei gutem Wetter trainieren wir auf einer eingezäunten Wiese mit Blick auf die Allgäuer Alpen.</p></div>
        <div class="pane" id="p-rain"><p class="lead">Wenn es regnet, ziehen wir in die Tenne, den ehemaligen Heuboden. So fällt keine Stunde aus.</p></div>
      </div>
      <p><a class="tlink" href="kontakt.html#anfahrt">So findet ihr uns</a></p>
    </div>
    {stage_html()}
  </div>
</section>

<section class="section dark" aria-labelledby="h-stimmen">
  <div class="wrap">
    <p class="eyebrow">Stimmen</p>
    <h2 class="big rv" id="h-stimmen">Das sagen die, die jede Woche kommen.</h2>
    <div class="voices home" style="margin-top:var(--s6)">
      {"".join(voice_card(t, n) for t, n in HOME_VOICES)}
    </div>
    <p class="rv"><a class="btn ghost" href="stimmen.html">Alle Stimmen lesen {ARROW}</a></p>
  </div>
</section>
'''
    p += cta_band()
    p += foot()
    return p


# ---------------------------------------------------------------- TRAINING
def training():
    p = head("training", "Training – Evas Hundeschule",
             "Welpenstunde, Gruppenstunde für Junghunde bis ins hohe Alter, Einzelstunde, Hausbesuch, Agility, Fährte und Begleithund bei Evas Hundeschule im Allgäu.")
    def row(price, name, text, when, sub, href):
        return f'''<li class="row rv"><div class="price">{price}<small>pro Stunde</small></div>
        <div><h3>{name}</h3><p>{text}</p></div>
        <div class="when">{when}<span>{sub}</span></div>
        <a class="btn ghost" href="{href}">Details ansehen</a></li>'''
    p += f'''
<section class="page-hero" aria-labelledby="h-page">
  <div class="wrap grid">
    <div>
      <p class="eyebrow">Training</p>
      <h1 id="h-page">Für jedes Team die <em>passende</em> Stunde.</h1>
      <p class="lead">Vom Welpen bis zum Senior. Gruppen mit 3 bis 10 Teams, damit niemand untergeht.</p>
      <nav class="chips" aria-label="Angebote">
        <a class="chip" href="#welpen">Welpenstunde</a><a class="chip" href="#gruppe">Gruppenstunde</a>
        <a class="chip" href="#einzel">Einzelstunde</a><a class="chip" href="#spezielles">Agility, Fährte, Begleithund</a>
      </nav>
    </div>
    {lphoto("gruppe1", "r-54", "round-l side tall-desk", sizes="(min-width:56rem) 24rem, 100vw")}
  </div>
  {wave()}
</section>

<section class="section" aria-labelledby="h-over">
  <div class="wrap">
    <h2 class="big rv" id="h-over">Alle Angebote auf einen Blick.</h2>
    <ul class="offer-list rv" style="margin-top:var(--s5)">
      <li><a href="#welpen"><span class="n">Welpenstunde</span><span class="t">Fr 17 Uhr · Sa 10 Uhr</span><span class="p">10 € pro Stunde</span></a></li>
      <li><a href="#gruppe"><span class="n">Junghunde bis ins hohe Alter</span><span class="t">Fr 17 Uhr · Sa 10 Uhr</span><span class="p">25 € pro Stunde</span></a></li>
      <li><a href="#einzel"><span class="n">Einzelstunde</span><span class="t">Nach Absprache</span><span class="p">50 € pro Stunde</span></a></li>
      <li><a href="#spezielles"><span class="n">Agility, Fährte, Begleithund</span><span class="t">Agility: Mi 18 Uhr, nur im Sommer</span><span class="p">Preis bei Eva erfragen</span></a></li>
    </ul>
    <!-- TODO Eva: Preise pro Stunde und Dauer einer Stunde bestätigen; Preise und Termine für Hausbesuch, Agility, Fährte, Begleithund -->
    <p class="tbc rv">Alle Preise gelten pro Stunde. Die genaue Dauer und die offenen Preise teilt Eva dir im Kennenlerngespräch mit.</p>
  </div>
</section>

<section class="section" id="welpen" aria-labelledby="h-welpen" style="padding-top:0">
  <div class="wrap offer">
    <div>
      <p class="eyebrow">Welpenstunde</p>
      <h2 class="big rv" id="h-welpen">Grundlagen der Welpen-Erziehung.</h2>
      <p class="lead rv" style="margin-top:var(--s3)">Je früher, desto leichter. In der Welpenstunde lernt euer Hund die Welt kennen, ganz in seinem Tempo.</p>
      <h3 class="sub">Das lernt ihr</h3>
      <ul class="checks two rv">
        <li>Ruhe finden und entspannen</li><li>Andere Hunde, Menschen und Tiere kennenlernen</li>
        <li>Geräusche und Gegenstände ohne Angst erleben</li><li>Stubenreinheit und nicht alles anknabbern</li>
        <li>Sitz, Platz und Bleib</li><li>Schrittweise allein bleiben</li>
        <li>Anfassen an Maul, Ohren und Augen, damit der Tierarztbesuch entspannt klappt</li>
        <li>Leinenführigkeit und Rückruf über den Namen</li><li>Individuelle Regeln, die zu eurem Alltag passen</li>
      </ul>
      <div class="pricebox rv">
        <div class="amount">10&nbsp;€<small>pro Stunde</small></div>
        <ul><li>Gruppe mit 3 bis 10 Teams</li><li>Fr 17 Uhr oder Sa 10 Uhr</li></ul>
        <a class="btn" href="kontakt.html#anmelden">Platz in der Welpenstunde anfragen</a>
      </div>
    </div>
    <div class="offer-media">
      {lphoto("welpentraining", "r-54", "round-l rv", sizes="(min-width:56rem) 40vw, 100vw")}
      {photo("welpe", 900, 720, "Ein Welpe liegt neugierig im Gras", "r-54", "round-l rv")}
    </div>
  </div>
</section>

<section class="section dark" id="gruppe" aria-labelledby="h-gruppe">
  <div class="wrap offer flip">
    <div>
      <p class="eyebrow">Gruppenstunde</p>
      <h2 class="big rv" id="h-gruppe">Junghunde bis ins hohe Alter.</h2>
      <p class="lead rv" style="margin-top:var(--s3)">Es ist nie zu spät. Ob Junghund mit Flausen, Neuzugang aus dem Tierschutz oder Senior, der noch etwas lernen will: Eva holt euch dort ab, wo ihr steht.</p>
      <h3 class="sub">Das lernt ihr</h3>
      <ul class="checks two rv">
        <li>Ruhetraining und zuverlässiger Rückruf</li><li>Sozialisierung und Gewöhnung an Geräusche und Gegenstände</li>
        <li>Artgerechte Auslastung für Kopf und Körper</li><li>Sitz, Platz, Bleib</li>
        <li>Allein bleiben ohne Trennungsangst</li><li>Leinenführigkeit, auch ohne Leine</li>
        <li>Individuelle Regeln für den Halter</li>
      </ul>
      <div class="pricebox rv">
        <div class="amount">25&nbsp;€<small>pro Stunde</small></div>
        <ul><li>Gruppe mit 3 bis 10 Teams</li><li>Fr 17 Uhr oder Sa 10 Uhr</li></ul>
        <a class="btn" href="kontakt.html#anmelden">Platz in der Gruppenstunde anfragen</a>
      </div>
    </div>
    <div class="offer-media pair offer-media-flip">
      {lphoto("uebung", "r-34", "round-l rv", sizes="(min-width:56rem) 20vw, 50vw")}
      {lphoto("gruppe1", "r-34", "round-l rv", sizes="(min-width:56rem) 20vw, 50vw")}
      {lphoto("gruppe2", "r-34", "round-l rv desk-only", sizes="(min-width:56rem) 20vw, 50vw")}
      {lphoto("gruppe3", "r-34", "round-l rv desk-only", sizes="(min-width:56rem) 20vw, 50vw")}
    </div>
  </div>
</section>

<section class="section" id="einzel" aria-labelledby="h-einzel">
  <div class="wrap offer">
    <div>
      <p class="eyebrow">Einzelstunde und Hausbesuch</p>
      <h2 class="big rv" id="h-einzel">Nur ihr und Eva.</h2>
      <p class="lead rv" style="margin-top:var(--s3)">Manche Themen brauchen Ruhe und volle Aufmerksamkeit. In der Einzelstunde arbeitet Eva nur mit euch: auf der Wiese, in der Tenne oder bei einem Hausbesuch bei euch zu Hause.</p>
      <dl class="fact-list rv">
        <div><dt>Für wen</dt><dd>Alle, die ein konkretes Thema haben oder lieber ohne Gruppe starten.</dd></div>
        <div><dt>Ablauf</dt><dd>Erst Kennenlerngespräch, dann ein Plan, der zu euch passt.</dd></div>
      </dl>
      <div class="pricebox rv">
        <div class="amount">50&nbsp;€<small>pro Einzelstunde</small></div>
        <ul><li>Termin nach Absprache</li><li>Hausbesuch: Preis auf Anfrage</li></ul>
        <a class="btn" href="kontakt.html#anmelden">Termin anfragen</a>
      </div>
    </div>
    <div class="offer-media">
      {photo("leckerli", 800, 1000, "Ein Hund schaut gespannt auf ein Leckerli in der Hand seines Menschen", "r-45", "arch rv")}
    </div>
  </div>
</section>

<section class="section dark forest" id="spezielles" aria-labelledby="h-spezielles">
  <div class="wrap">
    <div class="split">
      <div>
        <p class="eyebrow">Spezielles</p>
        <h2 class="big rv" id="h-spezielles">Für Teams, die mehr wollen.</h2>
        <p class="lead rv" style="margin-top:var(--s3)">Bewegung, Nasenarbeit und Alltagstauglichkeit mit Prüfung.</p>
        <div class="mini-offers">
          <article class="rv"><h3>Agility</h3><p>Im Sommer mittwochs um 18 Uhr, in der Gruppe. Preis: bei Eva erfragen.</p></article>
          <article class="rv"><h3>Fährtentraining</h3><p>Den Hund mit der Nase arbeiten lassen. Preis und Termin: bei Eva erfragen.</p></article>
          <article class="rv"><h3>Begleithund</h3><p>Training für den entspannten Alltag, auf Wunsch mit Prüfung. Preis und Termin: bei Eva erfragen.</p></article>
        </div>
        <p class="rv" style="margin-top:var(--s4)"><a class="btn" href="kontakt.html#anmelden">Termin anfragen {ARROW}</a></p>
      </div>
      <div class="offer-media pair">
        {photo("agility", 700, 933, "Ein Hund springt bei einer Agility-Übung über eine Hürde", "r-34", "round-l rv")}
        {photo("faehrte", 700, 933, "Ein Hund im Geschirr hat die Nase am Boden", "r-34", "round-l rv")}
      </div>
    </div>
  </div>
</section>
'''
    p += cta_band()
    p += foot()
    return p


# ---------------------------------------------------------------- ABLAUF
def ablauf():
    p = head("ablauf", "So läuft's ab – Evas Hundeschule",
             "In drei Schritten zum Training: Kennenlerngespräch, euer Plan, Training auf der Wiese oder in der Tenne.")
    p += f'''
<section class="page-hero" aria-labelledby="h-page">
  <div class="wrap grid">
    <div>
      <p class="eyebrow">So läuft's ab</p>
      <h1 id="h-page">Vom Fragezeichen zum <em>Training.</em></h1>
      <p class="lead">Drei Schritte. Kein Druck. Ihr bestimmt das Tempo.</p>
    </div>
    {photo("bindung", 700, 560, "Eine Frau sitzt im Gras und spielt mit ihrem Hund", "r-54", "round-l side")}
  </div>
  {wave()}
</section>

<section class="section" aria-labelledby="h-steps" style="padding-top:0">
  <div class="wrap">
    <h2 class="big rv" id="h-steps">Was passiert, wenn ihr euch meldet?</h2>
    <div class="big-steps">
      <article class="big-step rv">
        <div><span class="num">1</span><h2>Kennenlerngespräch</h2>
          <p class="lead">Ihr erzählt, was euch beschäftigt. Eva schaut sich Hund und Mensch an.</p>
          <p style="margin-top:var(--s2);max-width:44ch">Am Anfang steht immer das Gespräch. Danach passt Eva das Training an euch an.</p></div>
        {lphoto("gespraech", "r-54", "round-l", sizes="(min-width:56rem) 40vw, 100vw")}
      </article>
      <article class="big-step rv">
        <div><span class="num">2</span><h2>Euer Plan</h2>
          <p class="lead">Eva sagt, welche Stunde zu euch passt, Gruppe oder Einzelstunde, und was ihr als Erstes übt.</p>
          <p style="margin-top:var(--s3)"><a class="tlink" href="training.html">Alle Stunden im Überblick</a></p></div>
        {lphoto("haus", "r-54", "round-l", sizes="(min-width:56rem) 40vw, 100vw")}
      </article>
      <article class="big-step rv">
        <div><span class="num">3</span><h2>Training</h2>
          <p class="lead">Ihr startet auf der Wiese oder in der Tenne, in eurem Tempo.</p>
          <p style="margin-top:var(--s2);max-width:44ch">Gruppen haben 3 bis 10 Teams und treffen sich freitags um 17 Uhr und samstags um 10 Uhr.</p></div>
        {lphoto("uebung", "r-54", "round-l", sizes="(min-width:56rem) 40vw, 100vw")}
      </article>
    </div>
  </div>
</section>

<section class="section dark forest" aria-labelledby="h-ort">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Trainingsort</p>
      <h2 class="big rv" id="h-ort">So fällt keine Stunde aus.</h2>
      <p class="lead rv" style="margin-top:var(--s3)">Bei gutem Wetter trainieren wir auf einer eingezäunten Wiese. Wenn es regnet, ziehen wir in die Tenne, den ehemaligen Heuboden. Ihr habt immer Platz.</p>
    </div>
    {photo("tenne", 900, 720, "Innenraum einer alten Holztenne mit Balken", "r-54", "round-l rv")}
  </div>
</section>
'''
    p += cta_band()
    p += foot()
    return p


# ---------------------------------------------------------------- ÜBER EVA
def ueber_eva():
    p = head("ueber-eva", "Über Eva – Evas Hundeschule",
             "Eva Kupzok lebt im Allgäu an der Iller, mit ihrem Mann und ihrem Rottweiler Chito. Sie trainiert gewaltfrei und hat den Sachkundenachweis nach § 11 Tierschutzgesetz.")
    p += f'''
<section class="page-hero" aria-labelledby="h-page">
  <div class="wrap grid">
    <div>
      <p class="eyebrow">Über Eva</p>
      <h1 id="h-page">Das Ziel ist <em>Lebensfreude.</em></h1>
      <p class="lead">Eva Kupzok lebt im Allgäu an der Iller, mit ihrem Mann und ihrem Rottweiler Chito, der im Training mitarbeitet.</p>
    </div>
    {lphoto("eva", "r-45", "arch side", sizes="(min-width:56rem) 24rem, 100vw")}
  </div>
  {wave()}
</section>

<section class="section" aria-labelledby="h-story" style="padding-top:0">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Ihre Geschichte</p>
      <h2 class="big rv" id="h-story">Zwölf Jahre Lehrzeit.</h2>
      <div class="prose rv" style="margin-top:var(--s3)">
        <p>Die Begeisterung für Hunde begann bei den Hunden ihrer Großeltern.</p>
        <p>Mit 20 bekam Eva eine Appenzeller Sennenhündin und lernte so einen erfahrenen Hundetrainer kennen. Er wurde über zwölf Jahre ihr Lehrmeister. Auch ihr Rottweiler Chito hilft heute mit im Training.</p>
      </div>
    </div>
    {lphoto("geschichte", "r-54", "round-l rv", sizes="(min-width:56rem) 40vw, 100vw")}
  </div>
</section>

<section class="section dark" aria-labelledby="h-haltung">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Ihre Haltung</p>
      <h2 class="big rv" id="h-haltung">Bindung und <em>Vertrauen</em> stehen im Mittelpunkt.</h2>
    </div>
    <div class="prose rv">
      <p class="lead">Eva liest die Körpersprache des Hundes, arbeitet ohne Gewalt und ohne tierschutzrelevante Hilfsmittel.</p>
      <p>Nach dem Kennenlerngespräch passt sie das Training an euch an. Mensch und Hund lernen gleichermaßen.</p>
      <p style="margin-top:var(--s3)"><a class="btn" href="kontakt.html#anmelden">Kennenlerngespräch vereinbaren {ARROW}</a></p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="h-qual">
  <div class="wrap split">
    {ph("person", "Foto des Sachkundenachweises folgt", "r-43", "round-l", "cert")}
    <div>
      <p class="eyebrow">Qualifikation</p>
      <h2 class="big rv" id="h-qual">Geprüft und anerkannt.</h2>
      <p class="lead rv" style="margin-top:var(--s3)">Eva hat den Sachkundenachweis für Hundeausbildung nach § 11 Abs. 1 Nr. 8 f Tierschutzgesetz.</p>
      <!-- TODO Eva: Foto des Zertifikats einsetzen -->
    </div>
  </div>
</section>

<section class="section dark forest" aria-labelledby="h-dogs">
  <div class="wrap">
    <p class="eyebrow">Im Training dabei</p>
    <h2 class="big rv" id="h-dogs">Chito arbeitet mit.</h2>
    <p class="lead rv" style="margin-top:var(--s3)">Hunde lernen am besten von anderen Hunden. Chito ist ein sehr routinierter Rüde und unterstützt Eva bei der Erziehung.</p>
    <div class="dog-trio rv">
      {ph("dog", "Foto von Chito folgt", "r-45", "round-l")}
      {ph("dog", "Foto von Chito folgt", "r-45", "round-l desk-only")}
      {ph("dog", "Foto von Chito folgt", "r-45", "round-l desk-only")}
    </div>
  </div>
</section>
'''
    p += cta_band()
    p += foot()
    return p


# ---------------------------------------------------------------- STIMMEN
def stimmen():
    p = head("stimmen", "Stimmen – Evas Hundeschule",
             "Was Kundinnen und Kunden über Evas Hundeschule sagen: familiäre Atmosphäre, souveränes Training, viel gelernt über Hund und Mensch.")
    p += f'''
<section class="page-hero" aria-labelledby="h-page">
  <div class="wrap grid">
    <div>
      <p class="eyebrow">Stimmen</p>
      <h1 id="h-page">Das sagen die, die jede <em>Woche</em> kommen.</h1>
    </div>
    <figure class="voice-hero rv" style="margin:0">
      <blockquote style="font:400 clamp(1.75rem,3.5vw,2.75rem)/1.1 var(--f-display);letter-spacing:-.02em">„Souveränes, liebevolles und auf jeden Hund und Halter bestens abgestimmtes Training.“</blockquote>
      <figcaption style="margin-top:var(--s2);font-weight:700">Sandra T.</figcaption>
    </figure>
  </div>
  {wave()}
</section>

<section class="section" aria-labelledby="h-all" style="padding-top:0">
  <div class="wrap">
    <h2 class="big rv" id="h-all">Neun Stimmen, unverändert.</h2>
    <p class="lead rv" style="margin:var(--s3) 0 var(--s6)">Nur die Tippfehler sind korrigiert. Ton und Dialekt bleiben.</p>
    <div class="voices">
      {"".join(voice_card(t, n) for t, n in VOICES)}
    </div>
    <!-- TODO: Link zu den Google-Bewertungen einfügen, sobald es welche gibt -->
  </div>
</section>
'''
    p += cta_band()
    p += foot()
    return p


# ---------------------------------------------------------------- KONTAKT
def kontakt():
    p = head("kontakt", "Anfahrt und Kontakt – Evas Hundeschule",
             "Kennenlerngespräch vereinbaren: Eva anrufen oder per WhatsApp schreiben. Evas Hundeschule, Gries 1, 87452 Altusried/Krugzell.")
    p += f'''
<section class="page-hero" aria-labelledby="h-page">
  <div class="wrap grid">
    <div>
      <p class="eyebrow">Anmelden · Anfahrt · Kontakt</p>
      <h1 id="h-page">Ruf Eva einfach <em>an.</em></h1>
      <p class="lead">Eva ist am besten telefonisch erreichbar. Wenn sie gerade nicht rangehen kann, ruft sie zurück.</p>
    </div>
    {lphoto("kontakt", "r-45", "arch side", sizes="(min-width:56rem) 24rem, 100vw")}
  </div>
  {wave()}
</section>

<section class="section" id="anmelden" aria-labelledby="h-anmelden" style="padding-top:0">
  <div class="wrap">
    <h2 class="big rv" id="h-anmelden">Anmelden.</h2>
    <p class="lead rv" style="margin-top:var(--s3)">Ein einfaches erstes Gespräch ist der schnellste Weg herauszufinden, was für Hund und Mensch gerade das Beste ist. Erzähl Eva kurz, was euch beschäftigt, ob Welpenstunde, Gruppenstunde, Einzelstunde oder etwas anderes.</p>
    <div class="direct rv" style="margin-top:var(--s5)">
      <a class="phone" href="{TEL_HREF}">{TEL}</a>
      <div class="btn-row">
        <a class="btn" href="{TEL_HREF}">Eva anrufen</a>
        <a class="btn ghost" href="{WA_HELLO}" rel="noopener">WhatsApp schreiben</a>
      </div>
      <!-- TODO Eva: Soll eine E-Mail-Adresse genannt werden? Bisher keine, alles läuft über die Handynummer. -->
    </div>
  </div>
</section>

<section class="section dark" id="anfahrt" aria-labelledby="h-anfahrt">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Anfahrt</p>
      <h2 class="big rv" id="h-anfahrt">So findet ihr uns.</h2>
      <address class="rv" style="font-style:normal;margin-top:var(--s3)">
        <p class="lead">Evas Hundeschule<br>Gries 1<br>87452 Altusried/Krugzell</p>
        <!-- TODO Eva: Wegbeschreibung (zwei Sätze) und Parkhinweis -->
        <p style="margin-top:var(--s2);max-width:42ch">Wegbeschreibung und Parkhinweis ergänzt Eva in Kürze.</p>
        <p style="margin-top:var(--s3)"><a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query=Gries+1%2C+87452+Altusried" rel="noopener" target="_blank">Route planen (öffnet Google Maps)</a></p>
      </address>
    </div>
    {photo("anfahrt", 900, 720, "Landstraße zwischen grünen Wiesen und Bergen im Hintergrund", "r-54", "round-l rv")}
  </div>
</section>
'''
    p += foot()
    return p


# ---------------------------------------------------------------- RECHTLICHES
def impressum():
    p = head("impressum", "Impressum – Evas Hundeschule", "Impressum von Evas Hundeschule.")
    p += f'''
<section class="page-hero" aria-labelledby="h-page">
  <div class="wrap"><h1 id="h-page" style="font-size:clamp(2.5rem,7vw,5rem)">Impressum</h1></div>
  {wave()}
</section>
<section class="section" style="padding-top:0">
  <div class="wrap legal-page">
    <h2>Angaben gemäß § 5 DDG</h2>
    <p>Evas Hundeschule<br>Eva Kupzok<br>Gries 1<br>87452 Altusried/Krugzell</p>
    <h2>Kontakt</h2>
    <p>Telefon: <a href="tel:+4915234124401">{TEL}</a><br>E-Mail: <a href="mailto:kupzok66@googlemail.de">kupzok66@googlemail.de</a></p>
    <h2>Berufsbezogene Angaben</h2>
    <p>Eva Kupzok verfügt über den Sachkundenachweis zur Ausbildung von Hunden nach § 11 Abs. 1 Satz 1 Nr. 8 Buchstabe f Tierschutzgesetz (TierSchG).</p>
  </div>
</section>
'''
    p += foot()
    return p


def datenschutz():
    p = head("datenschutz", "Datenschutz – Evas Hundeschule", "Datenschutzerklärung von Evas Hundeschule: Welche Daten beim Besuch der Website und bei der Kontaktaufnahme verarbeitet werden.")
    p += f'''
<section class="page-hero" aria-labelledby="h-page">
  <div class="wrap"><h1 id="h-page" style="font-size:clamp(2.5rem,7vw,5rem)">Datenschutz</h1></div>
  {wave()}
</section>
<section class="section" style="padding-top:0">
  <div class="wrap legal-page">
    <!-- MUSTER: Vor der Veröffentlichung die Stellen in [eckigen Klammern] ausfüllen und rechtlich prüfen lassen. -->
    <p class="lead">Schön, dass du dich für Evas Hundeschule interessierst. Hier steht in einfachen Worten, was mit deinen Daten passiert, wenn du die Website besuchst oder Eva kontaktierst. Die Kurzfassung: Die Seite hat kein Kontaktformular, keine Werbung und keine Statistik-Werkzeuge. Eva speichert nur das, was du ihr selbst schickst.</p>

    <h2>1. Wer ist verantwortlich?</h2>
    <p>Verantwortlich im Sinne der Datenschutz-Grundverordnung (DSGVO) ist:</p>
    <p>Evas Hundeschule<br>Eva Kupzok<br>Gries 1<br>87452 Altusried/Krugzell<br>Telefon: <a href="{TEL_HREF}">{TEL}</a><br>E-Mail: <a href="mailto:kupzok66@googlemail.de">kupzok66@googlemail.de</a></p>

    <h2>2. Deine Rechte</h2>
    <p>Du hast jederzeit das Recht auf:</p>
    <ul>
      <li>Auskunft darüber, welche Daten wir von dir haben (Art. 15 DSGVO),</li>
      <li>Berichtigung falscher Daten (Art. 16 DSGVO),</li>
      <li>Löschung deiner Daten (Art. 17 DSGVO),</li>
      <li>Einschränkung der Verarbeitung (Art. 18 DSGVO),</li>
      <li>Datenübertragbarkeit (Art. 20 DSGVO) und</li>
      <li>Widerspruch gegen die Verarbeitung (Art. 21 DSGVO).</li>
    </ul>
    <p>Eine Einwilligung, die du gegeben hast, kannst du jederzeit mit Wirkung für die Zukunft widerrufen. Schreib oder ruf dafür einfach Eva an (Kontakt siehe oben).</p>
    <p>Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren. Zuständig für Evas Hundeschule ist das Bayerische Landesamt für Datenschutzaufsicht (BayLDA), Promenade 18, 91522 Ansbach, <a href="https://www.lda.bayern.de" rel="noopener">www.lda.bayern.de</a>.</p>

    <h2>3. Hosting dieser Website</h2>
    <p>Diese Website wird bei [HOSTER: Name und Anschrift des Anbieters] gehalten. Beim Aufruf einer Seite speichert der Server kurzzeitig technische Daten in sogenannten Logfiles: deine IP-Adresse, Datum und Uhrzeit, die aufgerufene Seite, die Datenmenge, die Browser-Kennung und die Seite, von der du kommst. Das ist technisch nötig, damit die Seite bei dir ankommt und sicher läuft.</p>
    <p>Rechtsgrundlage ist unser berechtigtes Interesse an einem sicheren und stabilen Betrieb der Website (Art. 6 Abs. 1 lit. f DSGVO). Die Logfiles werden nach [FRIST, z. B. 7 Tagen] gelöscht. Mit dem Anbieter besteht ein Vertrag zur Auftragsverarbeitung nach Art. 28 DSGVO.</p>

    <h2>4. Schriftarten (Google Fonts)</h2>
    <p>Für die einheitliche Darstellung nutzt diese Website Schriftarten von Google Fonts. Sie werden beim Aufruf einer Seite von Servern der Google Ireland Limited (Gordon House, Barrow Street, Dublin 4, Irland) geladen. Dabei erfährt Google deine IP-Adresse und dass du diese Website besuchst. Google kann die Daten auch an die Muttergesellschaft Google LLC in den USA übermitteln. Google LLC ist nach dem EU-US Data Privacy Framework zertifiziert.</p>
    <p>Rechtsgrundlage ist unser berechtigtes Interesse an einer ansprechenden Darstellung der Website (Art. 6 Abs. 1 lit. f DSGVO). Mehr dazu: <a href="https://policies.google.com/privacy" rel="noopener">policies.google.com/privacy</a>.</p>

    <h2>5. Kontakt per Telefon, WhatsApp oder E-Mail</h2>
    <p>Du kannst Eva anrufen, ihr bei WhatsApp schreiben oder ihr eine E-Mail schicken. Dabei verarbeitet sie die Daten, die du ihr mitteilst, zum Beispiel deinen Namen, deine Telefonnummer, den Namen und die Rasse deines Hundes und dein Anliegen. Sie nutzt sie nur, um deine Anfrage zu beantworten und ein Kennenlerngespräch oder Training zu vereinbaren.</p>
    <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (Vorbereitung und Durchführung eines Vertrags) oder, bei allgemeinen Anfragen, Art. 6 Abs. 1 lit. f DSGVO (unser Interesse, Anfragen zu beantworten). Die Daten werden gelöscht, sobald sie nicht mehr gebraucht werden und keine gesetzliche Aufbewahrungspflicht besteht. Bei Anfragen, die zu keinem Training führen, ist das [FRIST, z. B. nach 6 Monaten].</p>
    <p><strong>Wichtig bei WhatsApp:</strong> Der Link auf dieser Seite öffnet nur die WhatsApp-App oder WhatsApp Web auf deinem Gerät, mit einer vorbereiteten Nachricht, die du vor dem Senden ändern kannst. Erst wenn du die Nachricht abschickst, verarbeitet WhatsApp Daten. Verantwortlich dafür ist WhatsApp Ireland Limited (Merrion Road, Dublin 4, Irland), mehr in der <a href="https://www.whatsapp.com/legal/privacy-policy-eea" rel="noopener">Datenschutzrichtlinie von WhatsApp</a>. Wenn du das nicht möchtest, ruf Eva einfach an.</p>
    <p>Beim Telefonlink (Anrufen) und beim E-Mail-Link wird dein Telefon- oder E-Mail-Programm geöffnet. Die Seite selbst übermittelt dabei nichts.</p>

    <h2>6. Anfahrt mit Google Maps</h2>
    <p>Auf der Seite „Anfahrt &amp; Kontakt“ gibt es einen Link „Route planen“. Er ist nur ein normaler Link und keine eingebettete Karte. Erst wenn du darauf klickst, öffnet sich Google Maps in einem neuen Tab, und es gelten die Datenschutzbestimmungen von Google (<a href="https://policies.google.com/privacy" rel="noopener">policies.google.com/privacy</a>). Vorher werden keine Daten an Google gesendet.</p>

    <h2>7. Cookies und lokaler Speicher</h2>
    <p>Diese Website setzt keine Cookies und nutzt keine Analyse-, Statistik- oder Werbe-Werkzeuge. Es gibt deshalb auch kein Cookie-Banner.</p>
    <p>Die Seite merkt sich nur kurz in deinem Browser (im „Session Storage“), wie weit du gescrollt hast, damit du beim Zurückgehen an der gleichen Stelle landest. Dieser Wert bleibt auf deinem Gerät, wird nicht an uns gesendet und verschwindet, wenn du den Tab schließt.</p>

    <h2>8. Externe Links</h2>
    <p>Auf dieser Website gibt es Links zu anderen Seiten, zum Beispiel zu Unsplash im Bildnachweis. Für deren Datenschutz sind die jeweiligen Betreiber verantwortlich.</p>

    <h2>9. Sicherheit und Änderungen</h2>
    <p>Die Website wird verschlüsselt (HTTPS) ausgeliefert. Wenn sich die Website oder die Rechtslage ändert, passen wir diese Erklärung an.</p>
    <p>Stand: [DATUM EINTRAGEN]</p>
  </div>
</section>
'''
    p += foot()
    return p


if __name__ == "__main__":
    write("index.html", index())
    write("training.html", training())
    write("ablauf.html", ablauf())
    write("ueber-eva.html", ueber_eva())
    write("stimmen.html", stimmen())
    write("kontakt.html", kontakt())
    write("impressum.html", impressum())
    write("datenschutz.html", datenschutz())
    print("ok")
