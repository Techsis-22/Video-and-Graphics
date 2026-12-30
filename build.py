"""Builds site/index.html. Run: python build.py
To add a video: put <name>.mp4 (720x1280) and <name>.webp in site/video, scene stills
(<name>-1.webp, 270 wide) in site/scenes, then add an entry to VIDEOS."""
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

def film(f, name, secs, story, did, note, scenes):
    strip = "".join(f'<li><button type="button" data-video="v-{f}" data-at="{t}"><img src="scenes/{f}-{n}.webp" width="270" height="480" alt="" loading="lazy">'
                    f'<span>{e(w)}</span><span class="time"><span class="vh">at </span>0:{int(t):02d}</span></button></li>' for n, (t, w) in enumerate(scenes, 1))
    return f'''<article class="film" id="{f}">{video(f, name, secs)}
<div class="tell"><h3>{e(name)}</h3><p class="lead">{e(story)}</p><p>{e(did)}</p><p class="note">{secs} seconds. {e(note)}</p></div>
<ol class="strip" aria-label="Scenes in {e(name)}. Choose one to play from there.">{strip}</ol></article>'''

# Tools: name, count, what for, link. Skills: only what the work here or the CV can prove.
TOOLS = [("Video editing", "4 videos", "Promos for Reels, TikTok and WhatsApp status", "#work"), ("Graphic design", "3 graphics", "A flyer, a WhatsApp status and a drawn chart", "#graphics"),
         ("HyperFrames", "", "Motion graphics and animated text", ""), ("Canva", "", "Flyer and status layouts", ""), ("FFmpeg and Whisper", "", "Clean exports, sound levels and transcripts", "")]
SKILLS = [("Editing", "Cold opens, chapters, punch-ins, cutaways, transitions, lower thirds, pacing"),
          ("Captions and text", "Transcript correction, timed captions, keyword text, title cards"),
          ("Motion graphics", "Animated explainers, product promos, logo and text animation"),
          ("Sound", "Music, sound effects, balancing voice and music, loudness for online video"),
          ("Graphic design", "Flyers, WhatsApp status and drawn charts, with one offer reshaped for each screen"),
          ("Formats", "Vertical video for phones, widescreen for long videos")]
def card(name, count, what, to):
    inside = f'<h3>{name}</h3><span>{count}</span><p>{what}</p>'
    return f'<li><a href="{to}">{inside}</a></li>' if to else f'<li><div>{inside}</div></li>'
kit = "".join(card(*t) for t in TOOLS)
skill = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in SKILLS)
stills = [(v[0], n) for n in range(1, 7) for v in VIDEOS]
frames = "".join(f'<img src="scenes/{f}-{n}.webp" width="270" height="480" alt="" style="--i:{i}">' for i, (f, n) in enumerate(stills))
desc = f"Short vertical videos, flyers and social graphics by {NAME}, made for Reels, TikTok and WhatsApp status."
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{NAME}, video and graphics</title><meta name="description" content="{desc}">
<link rel="canonical" href="{URL}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}">
<meta property="og:title" content="{NAME}, video and graphics"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{URL}img/share.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#120d10">
<link rel="icon" href="img/icon.svg" type="image/svg+xml"><link rel="preload" href="fonts/schibsted-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css"></head><body class="home">
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="name" href="./">{NAME}</a><nav aria-label="Main"><a href="#work">Work</a><a class="tools" href="#tools">Tools</a><a class="data" href="{DATA}">Data portfolio</a><a class="reach" href="#contact">Contact</a></nav></header>
<main id="main">
<section class="hero"><div class="intro"><p>I edit videos and design graphics in Abuja, for Reels, TikTok and WhatsApp status.</p>
<p class="actions"><a class="button" href="#work">Watch my videos</a><a class="button quiet" href="{CV}">Video editor CV (PDF)</a></p></div>
<div class="frames" aria-hidden="true">{frames}</div>
<img class="me" src="img/jacob.webp" srcset="img/jacob-s.webp 720w, img/jacob.webp 1280w" sizes="(max-width:47.5rem) 116vw, 60vw" width="1280" height="1589" alt="{NAME} in a wine suit with arms crossed" fetchpriority="high">
<h1><span>Made for the </span><span>screen in </span><span>your hand.</span></h1></section>
<section class="tools wrap" id="tools"><h2>Tools I use</h2><ul class="kit">{kit}</ul></section>
<section class="skills wrap" id="skills"><h2>Skills</h2><dl>{skill}</dl></section>
<section class="work wrap" id="work"><h2>Videos, best with the sound on</h2>{"".join(film(*v) for v in VIDEOS)}</section>
<section class="graphics" id="graphics"><div class="wrap"><h2>Graphics</h2>
<article class="piece trio" id="jollof"><div class="tell"><h3>One offer, three shapes</h3>
<p>A weekend special for the same made-up restaurant. The flyer came first. I laid it out in Canva, gave it a taller shape for WhatsApp status, then made that one move for 8 seconds.</p></div>
<figure class="a"><a href="img/flyer.webp"><img src="img/flyer.webp" width="1080" height="1350" loading="lazy" alt="Flyer: Weekend Jollof Special. Jollof rice, chicken and a cold drink for 4,500 naira, Saturday and Sunday, 12pm to 8pm."></a><figcaption>Instagram flyer</figcaption></figure>
<figure class="b"><a href="img/status.webp"><img src="img/status.webp" width="1080" height="1920" loading="lazy" alt="The same offer in a tall shape that fills a phone screen."></a><figcaption>WhatsApp status</figcaption></figure>
<figure class="c">{video("weekend-jollof", "Weekend Jollof Special", 8)}<figcaption>Moving status</figcaption></figure></article>
<article class="piece drawn" id="sketch"><a href="img/sketch.webp"><img src="img/sketch.webp" width="1600" height="1280" loading="lazy" alt="A hand-drawn style television with a bar chart on its screen: titles Netflix added each year from 2015 to 2021, highest in 2019 at 2,015."></a>
<div class="tell"><h3>A chart drawn as a television</h3><p>Part of a sketchbook about Netflix titles. The numbers are real, from a public list of 8,803 movies and shows.</p>
<p><a class="text" href="https://techsis-22.github.io/Netflix-Catalogue-Sketchbook/">Open the whole sketchbook</a></p></div></article></div></section>
</main>
<footer id="contact"><div class="wrap hire">
<img class="seat" src="img/jacob-chair.webp" srcset="img/jacob-chair-s.webp 640w, img/jacob-chair.webp 896w" sizes="(max-width:60rem) 90vw, 42vw" width="896" height="1092" alt="{NAME} in a wine suit, sitting in an armchair and looking to the side" loading="lazy">
<div class="ask"><h2>Work with me</h2><p class="lead">I make short promos and social graphics, and I edit long videos too.</p>
<p class="did">I took a nine-minute teaching episode from raw footage to the finished file, with chapters, captions, cutaways and sound. I am also a data analyst, and that work has <a href="{DATA}">its own portfolio</a>.</p>
<p class="actions"><a class="button light" href="mailto:{MAIL}">Email me</a><a class="button quiet" href="https://www.linkedin.com/in/joyjacob22">Message me on LinkedIn</a></p>
<div class="ways"><a href="mailto:{MAIL}"><span>Email</span>{MAIL}</a><a href="https://www.linkedin.com/in/joyjacob22"><span>LinkedIn</span>joyjacob22</a></div></div></div></footer>
<script src="script.js"></script></body></html>
'''
low = page.lower()
assert "\u2014" not in page, "no em dashes"
assert not any(w in low for w in ("ai tools", "ai-assisted", "ai coding")), "Jacob's rule: no AI tools wording"
(SITE / "index.html").write_text(page, encoding="utf8", newline="\n")
print("built", len(page))
