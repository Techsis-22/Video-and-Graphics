"""Builds site/index.html. Run: python build.py
To add a video: put <name>.mp4 (720x1280) and <name>.webp in site/video, scene stills
(<name>-1.webp, 270 wide) in site/scenes, then add an entry to VIDEOS and a colour in style.css."""
from html import escape as e
from pathlib import Path
SITE = Path(__file__).parent / "site"
URL = "https://techsis-22.github.io/Video-and-Graphics/"
DATA = "https://techsis-22.github.io/"
MAIL = "Jacobjoyonyi@gmail.com"
NAME = "Jacob Onyinyechi Joy"
CV = "cv/Jacob_Onyinyechi_Joy_Video_Editor_CV.pdf"
VIDEOS = [  # file, name, length, story, what I did, honest note, [(second it starts, words for the scene)]
    ("beloxxi", "Beloxxi Cream Crackers", 30, "One cracker goes to school, to work and on the road.",
     "The scene changes land on the beat of the music. I edited the photos to remove a logo and blur the people in the background.",
     "A practice piece, not an official Beloxxi ad.",
     [(0, "Hungry?"), (4, "At school."), (9, "At work."), (14, "On the road."), (21, "Easy snack. Anywhere."), (24, "The name")]),
    ("first-sip", "The First Sip", 15, "A cold can, the pour, and that first sip.",
     "Built from free-licence photos and clips, with sound effects for the can opening, the ice and the pour.",
     "A concept ad, not affiliated with The Coca-Cola Company.",
     [(0, "Hot day?"), (2, "Listen."), (4, "Ice."), (6, "Ahh."), (8, "The can"), (10, "That first sip."), (12, "Best served ice cold.")]),
    ("kolas-kitchen", "Kola's Kitchen", 15, "A menu in ten seconds, then one clear action.",
     "Each dish gets its own moment. The last five seconds hold still, so there is time to read the number and order.",
     "The restaurant is a made-up practice brand.",
     [(0, "Hungry?"), (2, "Jollof"), (4.15, "Fried rice"), (6, "Grilled chicken"), (8.05, "Made fresh every day."), (10, "Order on WhatsApp")]),
]

def video(f, name, secs):
    return (f'<video id="v-{f}" controls playsinline preload="none" width="720" height="1280" poster="video/{f}.webp" '
            f'aria-label="{e(name)}, {secs} seconds, music and no speech"><source src="video/{f}.mp4" type="video/mp4"></video>')

def band(f, name, secs, story, did, note, scenes):
    strip = "".join(f'<li><button type="button" data-video="v-{f}" data-at="{t}"><img src="scenes/{f}-{n}.webp" width="270" height="480" alt="" loading="lazy">'
                    f'<span>{e(w)}</span><span class="time"><span class="vh">at </span>0:{int(t):02d}</span></button></li>' for n, (t, w) in enumerate(scenes, 1))
    return f'''<section class="band {f}" id="{f}"><div class="wrap">{video(f, name, secs)}
<div class="tell"><h2>{e(name)}</h2><p class="story">{e(story)}</p><p>{e(did)}</p><p class="small">{secs} seconds. {e(note)}</p></div>
<ol class="strip" aria-label="Scenes in {e(name)}. Choose one to play from there.">{strip}</ol></div></section>'''

links = "".join(f'<a href="#{i}"><span>{e(n)}</span></a>' for i, n in [(v[0], v[1]) for v in VIDEOS] + [("jollof", "Weekend Jollof Special")])
desc = f"Short vertical videos, flyers and social graphics by {NAME}, made for Reels, TikTok and WhatsApp status."
page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{NAME}, video and graphics</title><meta name="description" content="{desc}">
<link rel="canonical" href="{URL}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}">
<meta property="og:title" content="{NAME}, video and graphics"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{URL}img/share.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#1a1a1a">
<link rel="icon" href="img/icon.svg" type="image/svg+xml"><link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css"></head><body>
<a class="skip" href="#main">Skip to the work</a>
<header class="hero"><div class="say"><p class="name">{NAME}</p>
<div><h1>I make short videos and graphics for phone screens</h1>
<p class="lead">Promos for Reels, TikTok and WhatsApp status. The sound starts when you press play.</p></div>
<p class="go"><a class="button" href="#contact">Work with me</a><a href="{CV}">Video editor CV (PDF)</a></p></div>
<div class="wall"><video id="wall" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video>
<nav aria-label="Videos">{links}</nav><button type="button" id="still" hidden>Pause</button></div></header>
<main id="main">
{"".join(band(*v) for v in VIDEOS)}
<section class="shapes" id="jollof"><div class="wrap"><div class="tell"><h2>One offer, three shapes</h2>
<p class="story">A weekend special for the same made-up restaurant.</p>
<p>The flyer came first. I laid it out in Canva, then gave it a taller shape for WhatsApp status, then made that one move for 8 seconds.</p></div>
<figure class="a"><a href="img/flyer.webp"><img src="img/flyer.webp" width="1080" height="1350" loading="lazy" alt="Flyer: Weekend Jollof Special. Jollof rice, chicken and a cold drink for 4,500 naira, Saturday and Sunday, 12pm to 8pm."></a><figcaption>Instagram flyer</figcaption></figure>
<figure class="b"><a href="img/status.webp"><img src="img/status.webp" width="1080" height="1920" loading="lazy" alt="The same offer in a tall shape that fills a phone screen."></a><figcaption>WhatsApp status</figcaption></figure>
<figure class="c">{video("weekend-jollof", "Weekend Jollof Special", 8)}<figcaption>Moving status</figcaption></figure></div></section>
<section class="sketch" id="sketch"><div class="wrap"><a href="img/sketch.webp"><img src="img/sketch.webp" width="1600" height="1280" loading="lazy" alt="A hand-drawn style television with a bar chart on its screen: titles Netflix added each year from 2015 to 2021, highest in 2019 at 2,015."></a>
<div class="tell"><h2>A chart drawn as a television</h2><p>Part of a sketchbook about Netflix titles. The numbers are real, from a public list of 8,803 movies and shows.</p>
<p><a href="https://techsis-22.github.io/Netflix-Catalogue-Sketchbook/">Open the whole sketchbook</a></p></div></div></section>
</main>
<footer class="end" id="contact"><div class="wrap"><h2>Have something people should see?</h2>
<div class="tell"><p class="story">I also edit long videos. I took a nine-minute teaching episode from raw footage to the finished file, with chapters, captions, cutaways and sound.</p>
<p>I work with HyperFrames, Remotion, FFmpeg and Canva. My other half is data analysis, and that has <a href="{DATA}">its own portfolio</a>.</p>
<p class="go"><a class="button" href="mailto:{MAIL}">Email me</a><a href="https://www.linkedin.com/in/joyjacob22">LinkedIn</a><a href="{CV}">Video editor CV (PDF)</a></p>
<p class="small">{MAIL}</p></div></div></footer>
<script src="script.js"></script></body></html>
'''
low = page.lower()
assert "\u2014" not in page, "no em dashes"
assert not any(w in low for w in ("ai tools", "ai-assisted", "ai coding")), "Jacob's rule: no AI tools wording"
(SITE / "index.html").write_text(page, encoding="utf8", newline="\n")
print("built", len(page))
