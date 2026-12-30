"""Builds the static portfolio site (GitHub Pages) from the content below.
Run: python3 build_site.py   ->  writes index.html, projects.html and projects/*.html
Facts come from applications/MASTER_PROFILE.md. Edit here, rebuild, push."""
import os, glob, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://vihaankhurana2002-beep.github.io"
EMAIL = "vihaankhurana2002@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/vihaan-khurana-ki2"
GITHUB = "https://github.com/vihaankhurana2002-beep"
RESUME = "resume/Vihaan%20Khurana%20-%20Resume.pdf"
MV = '<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.0.0/model-viewer.min.js"></script>'

CAD = [
    ("cycloidal-gearbox", "Cycloidal gearbox, 11:1",
     "A compact two-disc cycloidal reducer for a robot joint: cycloid profile from its equation, bearing fits, interference-checked assembly."),
    ("bracket", "Machined bearing bracket",
     "A 6061 aluminium bracket for a 608 bearing, designed for 3-axis CNC milling, with a dimensioned drawing."),
    ("snap-fit-cover", "Snap-fit moulded battery cover",
     "An ABS battery door designed for injection moulding: draft, even walls, ribs, a cantilever snap-fit and a tolerance stack-up."),
]
ENG = [
    ("projects/fyp-condition-monitoring.html", "Robot condition monitoring (final-year project)",
     "LSTM model of motor torque on an autonomous mobile robot, Schaeffler-NTU Joint Lab. R² 0.983; 7 experiments.", "MATLAB"),
    (f"{GITHUB}/machining-tool-wear-doe", "Milling tool wear: DOE and Bayesian optimisation",
     "ANOVA on NASA milling tests (2³ factorial), a Gaussian-process surrogate and the next trial to run.", "Python"),
    (f"{GITHUB}/manufacturing-quality-secom", "Manufacturing quality: defect model and SPC",
     "590 sensors, 1,567 semiconductor lots: drift found in 309 sensors, SPC charts and a first-article checker.", "Python"),
]


def nav(depth, active):
    p = "../" * depth
    a = lambda k: ' active' if k == active else ''
    cad_links = "".join(f'<a href="{p}projects/{s}.html">{t}</a>' for s, t, _ in CAD)
    return f'''<header class="nav"><div class="wrap">
<a class="brand" href="{p}index.html">Vihaan <span>Khurana</span></a>
<button class="menu-toggle" onclick="this.nextElementSibling.classList.toggle('open')">Menu</button>
<ul>
<li><a class="item{a('home')}" href="{p}index.html">Home</a></li>
<li><a class="item{a('projects')}" href="{p}projects.html">Projects &#9662;</a>
  <div class="sub">
   <a href="{p}projects.html#all">All projects</a>
   <a href="{p}projects.html#data">Data &amp; code</a>
   <a href="{p}projects.html#build">Design &amp; build</a>
   <a href="{p}projects.html#robotics">Robotics</a>
   <a href="{p}projects.html#machining">Machining</a>
   <a href="{p}projects.html#cad">CAD</a>
  </div></li>
<li><a class="item{a('protos')}" href="{p}projects/design-and-build.html">Prototypes &amp; Photos &#9662;</a>
  <div class="sub">
   <a href="{p}projects/design-and-build.html#icaps">i-CAPS posture-sensing chair</a>
   <a href="{p}projects/design-and-build.html#robotics">Underwater robot (Mecatron)</a>
   <a href="{p}projects/design-and-build.html#videos">Videos and photos (with filter)</a>
  </div></li>
<li><a class="item" href="{GITHUB}" target="_blank" rel="noopener">GitHub &#9662;</a>
  <div class="sub">
   <a href="{GITHUB}/injection-mould-cooling-study" target="_blank" rel="noopener">Injection mould cooling study</a>
   <a href="{GITHUB}/shuttlecock-gripper" target="_blank" rel="noopener">Shuttlecock gripper</a>
   <a href="{GITHUB}/manufacturing-quality-secom" target="_blank" rel="noopener">Manufacturing quality (SECOM)</a>
   <a href="{GITHUB}/machining-tool-wear-doe" target="_blank" rel="noopener">Milling tool wear DOE</a>
   <a href="{GITHUB}/amr-condition-monitoring-lstm" target="_blank" rel="noopener">Robot condition monitoring (FYP)</a>
   <a href="{GITHUB}" target="_blank" rel="noopener">All repositories &rarr;</a>
  </div></li>
<li><a class="item" href="{p}index.html#experience">Experience</a></li>
<li><a class="btn small primary" href="{p}{RESUME}" target="_blank" rel="noopener">Resume</a></li>
</ul></div></header>'''


def page(path, title, body, active="", desc="", extra_head=""):
    depth = path.count("/")
    p = "../" * depth
    doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc or 'Vihaan Khurana: mechanical engineer (NTU, 2025). Design, manufacturing and data projects.')}">
<link rel="stylesheet" href="{p}assets/site.css">{extra_head}
</head><body>
{nav(depth, active)}
<main>{body}</main>
<footer><div class="wrap"><span>&copy; 2026 Vihaan Khurana &middot; Mechanical engineer, NTU Singapore</span>
<span><a href="mailto:{EMAIL}">Email</a> &middot; <a href="{LINKEDIN}">LinkedIn</a> &middot; <a href="{GITHUB}">GitHub</a></span></div></footer>
</body></html>'''
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)


ORBIT = {"cycloidal-gearbox": "-30deg 40deg auto", "bracket": "-35deg 65deg auto", "snap-cover": "-35deg 60deg auto"}


def cad_card(slug, title, blurb, p=""):
    glb = {"cycloidal-gearbox": "cycloidal-gearbox", "bracket": "bracket", "snap-fit-cover": "snap-cover"}[slug]
    orbit = ORBIT[glb]
    return f'''<a class="card" href="{p}projects/{slug}.html" style="color:inherit;text-decoration:none">
<div class="media"><model-viewer src="{p}files/{glb}/{glb}.glb" auto-rotate rotation-per-second="18deg" interaction-prompt="none" disable-zoom disable-pan disable-tap shadow-intensity="0.6" exposure="1.05" camera-orbit="{orbit}"></model-viewer></div>
<div class="body"><div><span class="tag">CAD</span></div>
<h3 style="margin-top:8px">{title}</h3><p>{blurb}</p><span class="more">View project &rarr;</span></div></a>'''


def eng_card(href, title, blurb, tool, p=""):
    href2 = href if href.startswith("http") else p + href
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'''<a class="card" href="{href2}"{ext} style="color:inherit;text-decoration:none">
<div class="body"><div><span class="tag blue">{tool}</span></div>
<h3 style="margin-top:8px">{title}</h3><p>{blurb}</p><span class="more">{'Code on GitHub' if ext else 'View project'} &rarr;</span></div></a>'''


# ------------------------------------------------------------------ home
EXPERIENCE = [
    ("ASM International", "Manufacturing Intern", "Jan 2024 – Jun 2024", "Singapore · semiconductor equipment",
     ["Wrote assembly manuals, working from engineering drawings, that technicians follow to build the machines, with cleanroom visits.",
      "Set up Excel lookup formulas so supervisors could check part quantities without manual counts."]),
    ("NTU Mecatron (autonomous underwater vehicle team)", "Hardware Team Member", "Aug 2023 – Dec 2023", "Singapore · SAUVC competition",
     ["Drew the wiring schematic in EasyEDA (Arduino Mega, 8 thruster ESCs, I2C depth sensor, Jetson TX2, 3S/4S LiPo power) and owned the external cabling and component housings.", "Sourced and budgeted the sonar and other hardware; pool-tested the hardware."]),
    ("MAJU Robotics", "Research Hardware Intern", "May 2023 – Jul 2023", "Singapore",
     ["Designed and prototyped a phone case with perovskite solar cells to extend battery life.",
      "Worked on image detection with a TurtleBot and hexapod robots."]),
    ("HP (Hewlett-Packard)", "Data Science Intern (team of 4 selected from the cohort)", "Sep 2022 – Oct 2022", "Singapore",
     ["Cleaned and explored telemetry and support-call data from 200 HP printers in Python (pandas), and selected features for the team's models, to find what usage patterns lead to service calls."]),
    ("Inno Schools (EdTech startup)", "Founder (part-time, alongside NTU)", "Jun 2024 – Aug 2026", "India",
     ["Won a state seed grant of about S$14,000; ran the budget and a team of 15–20 people."]),
]


def home():
    tl = "".join(f'''<div class="it"><div class="top"><span class="org">{o}</span><span class="when">{w}</span></div>
<div class="role">{r} &middot; <span style="font-style:normal;color:var(--muted)">{loc}</span></div>
<ul>{''.join(f'<li>{b}</li>' for b in bs)}</ul></div>''' for o, r, w, loc, bs in EXPERIENCE)
    body = f'''
<div class="wrap hero">
 <div class="eyebrow">Mechanical engineer &middot; NTU Singapore, 2025</div>
 <h1>Vihaan Khurana</h1>
 <p class="lead">I design mechanical parts and assemblies, and use data to make manufacturing better. Internships in manufacturing at ASM and data science at HP; projects in CAD, machining, quality and robot condition monitoring.</p>
 <div class="actions">
  <a class="btn primary" href="{RESUME}" target="_blank" rel="noopener">Download resume (PDF)</a>
  <a class="btn" href="projects.html">See projects</a>
  <a class="btn" href="mailto:{EMAIL}">Email me</a>
 </div>
 <div class="facts">
  <span class="chip">B.Eng. Mechanical Engineering (Hons), NTU</span>
  <span class="chip">Design specialisation</span>
  <span class="chip">Relocating to Singapore &middot; available immediately</span>
  <span class="chip">Requires EP / S Pass</span>
 </div>
</div>

<section><div class="wrap">
 <h2>Projects</h2><p class="sub-h">CAD models, data projects with code, and hands-on builds from NTU, all in one place with a filter.</p>
 <p><a class="btn" href="projects.html">See all projects &rarr;</a></p>
</div></section>

<section id="education"><div class="wrap">
 <h2>Education</h2>
 <div class="tl" style="margin-top:16px"><div class="it">
  <div class="top"><span class="org">Nanyang Technological University (NTU), Singapore</span><span class="when">Jan 2022 – Dec 2025</span></div>
  <div class="role">B.Eng. Mechanical Engineering with Honours (Design specialisation) &middot; Second Major in Entrepreneurship</div>
  <ul>
   <li>Final-year project: condition monitoring for autonomous mobile robots, Schaeffler-NTU Joint Lab.</li>
   <li>i-CAPS international design capstone with a South Korean partner university: posture-sensing chair, Bronze Prize (Aug 2024). My part: ergonomic design and electronics.</li>
   <li>URECA undergraduate research: compared NSGA-II and SPEA2 multi-objective optimisation for logistics.</li>
   <li>Relevant modules: Engineering Graphics, Machine Element Design, Fluid Mechanics, Thermodynamics.</li>
  </ul></div></div>
</div></section>

<section id="experience"><div class="wrap">
 <h2>Experience</h2>
 <div class="tl" style="margin-top:16px">{tl}</div>
</div></section>

<section id="skills"><div class="wrap">
 <h2>Skills</h2>
 <dl class="skills" style="margin-top:14px">
  <dt>CAD &amp; design</dt><dd>SolidWorks, Fusion 360, reading drawings and GD&amp;T, design for manufacture (moulding, machining), 3D printing</dd>
  <dt>Analysis</dt><dd>ANSYS, MATLAB, Python (pandas, scikit-learn, statsmodels), SQL, Excel</dd>
  <dt>Methods</dt><dd>Design of experiments, ANOVA, SPC, tolerance stack-up, Bayesian optimisation, cross-validation</dd>
  <dt>Languages</dt><dd>English, Hindi</dd>
  <dt>Outside work</dt><dd>Badminton (university mixed doubles gold), trekking and skiing, guitar</dd>
 </dl>
</div></section>

<section id="contact"><div class="wrap">
 <h2>Contact</h2>
 <p class="sub-h">Open to mechanical design, manufacturing, process and quality engineering roles in Singapore.</p>
 <div class="actions" style="display:flex;gap:10px;flex-wrap:wrap">
  <a class="btn primary" href="mailto:{EMAIL}">{EMAIL}</a>
  <a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
  <a class="btn" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>
 </div>
</div></section>'''
    page("index.html", "Vihaan Khurana · Mechanical Engineer", body, "home", extra_head=MV)


FILTERS = [("all", "All"), ("data", "Data &amp; code"), ("build", "Design &amp; build"), ("robotics", "Robotics"), ("machining", "Machining"), ("cad", "CAD")]
FILTER_JS = """<script>
(function(){
 function apply(k){
  var bars=document.querySelectorAll('.filters');
  bars.forEach(function(bar){
   var grid=document.getElementById(bar.dataset.grid);
   var keys=[].map.call(bar.querySelectorAll('button'),function(b){return b.dataset.f;});
   var f=keys.indexOf(k)>=0?k:'all';
   bar.querySelectorAll('button').forEach(function(b){b.classList.toggle('on',b.dataset.f===f);});
   grid.querySelectorAll('[data-cats]').forEach(function(el){
    el.style.display=(f==='all'||el.dataset.cats.split(' ').indexOf(f)>=0)?'':'none';});
  });
 }
 document.addEventListener('click',function(e){var b=e.target.closest('.filters button');if(!b)return;
  history.replaceState(null,'','#'+b.dataset.f);apply(b.dataset.f);});
 window.addEventListener('hashchange',function(){apply(location.hash.slice(1));});
 apply(location.hash.slice(1)||'all');
})();
</script>"""


def filter_bar(grid_id, items):
    return f'<div class="filters" data-grid="{grid_id}">' + "".join(f'<button type="button" data-f="{k}">{n}</button>' for k, n in items) + "</div>"


def pcard(cats, href, title, blurb, tag, media, tagcls=""):
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    more = "Code on GitHub" if "github.com" in href else ("Watch and see more" if "design-and-build" in href else "View project")
    return f"""<a class="card" data-cats="{cats}" href="{href}"{ext} style="color:inherit;text-decoration:none">
<div class="media">{media}</div>
<div class="body"><div><span class="tag {tagcls}">{tag}</span></div>
<h3 style="margin-top:8px">{title}</h3><p>{blurb}</p><span class="more">{more} &rarr;</span></div></a>"""


def img(src, alt):
    return f'<img loading="lazy" src="{src}" alt="{html.escape(alt)}">'


def mv(glb):
    return f'<model-viewer src="files/{glb}/{glb}.glb" auto-rotate rotation-per-second="18deg" interaction-prompt="none" disable-zoom disable-pan disable-tap shadow-intensity="0.6" exposure="1.05" camera-orbit="{ORBIT[glb]}"></model-viewer>'


DB = "projects/design-and-build.html"
PROJECTS = [
    ("cad build", "projects/injection-mould.html", "Injection mould design and cooling study",
     "A mould for my own 3D-printed box, modelled in Fusion 360. Watch 8 cooling designs make the same part.",
     "CAD", img("assets/mould/machines_still.png?v=2", "Moulding machine with the mould cut open"), ""),
    ("build machining", DB + "#videos", "Machined brass gyroscope",
     "Made in NTU's workshop (MA2071 lab): lathe turning, milling, drilling and CNC machining, then deburred and assembled.",
     "Machining", img("assets/old/poster_a3f63adad848410ba02e0642380f789a.jpg", "Machined brass gyroscope"), "grey"),
    ("data robotics", "projects/fyp-condition-monitoring.html", "Robot condition monitoring (final-year project)", ENG[0][2], "MATLAB",
     img("https://raw.githubusercontent.com/vihaankhurana2002-beep/amr-condition-monitoring-lstm/e895e0c4c5d669ef84312b9d5a2c3fd1e835286a/figures/01-baseline-all-features.png", "LSTM torque prediction plot"), "blue"),
    ("data machining", ENG[1][0], ENG[1][1], ENG[1][2], "Python", img("https://raw.githubusercontent.com/vihaankhurana2002-beep/machining-tool-wear-doe/b17b07e09c5e722aafe1114e660a9a8c008f8b36/results/doe_effects.png", "Milling DOE effects plot"), "blue"),
    ("data", ENG[2][0], ENG[2][1], ENG[2][2], "Python", img("https://raw.githubusercontent.com/vihaankhurana2002-beep/manufacturing-quality-secom/59d3e95f3669c2821ed80d342d84253bc70cdf72/results/spc_top_sensors.png", "SPC charts of top sensors"), "blue"),
    ("build", DB + "#icaps", "i-CAPS posture-sensing chair (Bronze Prize)",
     "International capstone in Korea with a Jeju National University team; my part was ergonomic design and electronics.",
     "Team design", img("assets/icaps/chair_cutout.jpg", "Posture-sensing chair"), "grey"),
    ("robotics", DB + "#robotics", "Underwater robot hardware (NTU Mecatron)",
     "Wiring schematic, cabling and housings for an autonomous underwater vehicle; pool-tested.",
     "Robotics", img("assets/mecatron/auv_build_poster.png", "Underwater vehicle build"), "grey"),
    ("cad robotics", "projects/shuttlecock-gripper.html", "Robot gripper for shuttlecocks",
     "3D-printable fingers for an open-source robot arm, modelled in Fusion 360, that hold a shuttlecock by its cork.",
     "CAD", img("assets/gripper/card.png", "Robot gripper holding a shuttlecock"), ""),
    ("cad build", "projects/swing-sensor-case.html", "Clip-on case for a badminton swing sensor",
     "A 12.5 g case and clip for a motion sensor on a racket: snap-fits, a hinged strap and a costed parts list.",
     "CAD", img("assets/sensor-case/on_racket.png", "Sensor case clipped on a racket shaft"), ""),
    ("robotics data", f"{GITHUB}/box-sorting-line-plc", "Box-sorting line (PLC)",
     "A ladder program that sorts tall and short boxes on a conveyor, with an emergency stop, jam alarm and counters. Tested in OpenPLC.",
     "PLC", img("assets/sorting/ladder.jpg", "Ladder program running in OpenPLC"), "blue"),
    ("robotics build", DB + "#videos", "Autonomous plant-watering rover",
     "I.R.I.S., a small four-wheeled rover that follows a line and carries its own water tank to water plants. Made for the Engineering Innovation &amp; Design (EID) project at NTU.",
     "Robotics", img("assets/old/poster_26cc4bcdcfec4e53ba0ecc819f663317.jpg", "Plant-watering rover with its water tank and electronics"), "grey"),
    ("robotics", DB + "#robotics", "Image detection on mobile robots (MAJU Robotics)",
     "Image detection on TurtleBot and hexapod robots; perovskite solar-cell phone case prototype.",
     "Robotics", img("assets/old/img_03.jpg", "Image detection testing"), "grey"),
    ("build", DB + "#videos", "Tabletop football game mechanism",
     "A mechanical tabletop game built and tested in the workshop.",
     "Prototype", img("assets/old/poster_d8ba899fb68e49f8baa485d0aff10440.jpg", "Tabletop football game mechanism"), "grey"),
    ("build", DB + "#photos", "Ergonomic foam models",
     "Game-controller and handheld form studies shaped in foam and checked against real products.",
     "Product design", img("assets/old/img_07.jpg", "Foam controller model"), "grey"),
    ("build", DB + "#photos", "Sculpture: Time Flies at the Seaside",
     "A sculpture made from watch parts and coins.",
     "Art &amp; making", img("assets/old/img_05.jpg", "Finished sculpture"), "grey"),
    ("cad", "projects/cycloidal-gearbox.html", "Cycloidal gearbox, 11:1", CAD[0][2], "CAD", mv("cycloidal-gearbox"), ""),
    ("cad", "projects/bracket.html", "Machined bearing bracket", CAD[1][2], "CAD", mv("bracket"), ""),
    ("cad", "projects/snap-fit-cover.html", "Snap-fit moulded battery cover", CAD[2][2], "CAD", mv("snap-cover"), ""),
]


def projects():
    cards = "".join(pcard(*x) for x in PROJECTS)
    body = f"""<div class="wrap"><div class="crumb">Projects</div>
<div class="phead"><h1>Projects</h1><p class="lead">CAD models you can rotate and download, data projects with code, and hands-on builds from NTU. Pick a filter.</p></div>
{filter_bar("pgrid", FILTERS)}
<div class="grid g3" id="pgrid" style="margin-top:18px">{cards}</div></div>
{FILTER_JS}"""
    page("projects.html", "Projects · Vihaan Khurana", body, "projects", extra_head=MV)


# ------------------------------------------------------------ CAD pages
def cad_page(slug, title, lead, glb, imgs, spec_rows, design_html, gdt_rows, files, status_note):
    spec = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in spec_rows)
    gdt = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in gdt_rows)
    fl = "".join(f'<a href="../files/{f}" download>{n} <span>{d}</span></a>' for f, n, d in files)
    orbit = ORBIT[glb]
    figs = "".join(f'<img src="../assets/cad/{i}" alt="{title} preview">' for i in imgs)
    body = f'''<div class="wrap">
<div class="crumb"><a href="../projects.html">Projects</a> / CAD</div>
<div class="phead"><span class="tag">CAD</span><h1>{title}</h1><p class="lead">{lead}</p></div>
<div class="viewer"><model-viewer src="../files/{glb}/{glb}.glb" camera-controls auto-rotate rotation-per-second="14deg" shadow-intensity="0.7" exposure="1.05" camera-orbit="{orbit}" alt="{title} 3D model"></model-viewer></div>
<p class="hint">Drag to rotate, scroll to zoom.</p>
{status_note}
<div class="figrow two"><a href="../files/{glb}/{DWG[glb]}.pdf" target="_blank" rel="noopener"><img src="../assets/cad/{glb}-drawing.png" alt="{title} drawing"><span>Drawing (PDF)</span></a><img src="../assets/cad/{glb}-render.png" alt="{title} render"></div>
<div class="cols">
 <div>{design_html}
  <h3 style="margin-top:22px">Tolerance plan (GD&amp;T)</h3>
  <p>The drawing gives the main dimensions. These are the tolerances planned for the next revision; they are not on the drawing yet.</p>
  <table class="spec"><tr><th>Feature</th><th>Callout</th><th>Why</th></tr>{gdt}</table>
 </div>
 <div>
  <div class="box"><h3>Specification</h3><table class="spec">{spec}</table></div>
  <div class="box files" style="margin-top:16px"><h3>Files</h3>{fl}</div>
 </div>
</div>
<div class="figrow">{figs}</div>
</div>'''
    page(f"projects/{slug}.html", f"{title} · Vihaan Khurana", body, "projects", desc=lead, extra_head=MV)


WIP = ''
DWG = {"cycloidal-gearbox": "cycloidal_gearbox_drawing", "bracket": "bearing_bracket_drawing", "snap-cover": "battery_cover_drawing"}


def gearbox_page():
    design = '''<h3>What it is</h3>
<p>A cycloidal drive turns a fast input into a slow, high-torque output in a short, stiff package, which is why robot arms use them in their joints. An eccentric cam on the input shaft makes a lobed disc wobble around a ring of 12 pins. Each turn of the input moves the disc back by one lobe, so the output turns 1/11 of a turn the other way: an 11:1 reduction in a gearbox 41.5 mm long, including the shafts.</p>
<h3>Design decisions</h3>
<ul>
<li><b>Profile from the equation, not by eye.</b> The 11-lobe disc is generated from the cycloid equations (pin circle radius R = 40 mm, pin radius 3 mm, eccentricity e = 1.5 mm, 12 pins), with the pin radius offset by 0.15 mm so the disc does not bind.</li>
<li><b>Two discs, 180&deg; apart.</b> One disc alone shakes the shaft. The second disc sits on a cam on the opposite side and its lobes are turned half a lobe (180&deg;/11) so both mesh with the same pins and the forces balance.</li>
<li><b>Output holes = pin + 2e.</b> The six 6 mm output pins pass through 9 mm holes (6 + 2 &times; 1.5), so the disc can wobble while still turning the output plate.</li>
<li><b>Standard bearings drive the sizes.</b> Each disc runs on a 6804 bearing (20 &times; 32 &times; 7 mm), so the disc is 7 mm thick and the cams are 20 mm in diameter.</li>
<li><b>Checked for clashes.</b> Every pair of parts in the assembly was checked for overlap (zero interference volume).</li>
</ul>'''
    spec = [("Ratio", "11 : 1 (output turns opposite to input)"), ("Ring pins", "12 &times; &Oslash;6 mm on &Oslash;80 mm"),
            ("Eccentricity", "1.5 mm"), ("Discs", "2 &times; 7 mm, 11 lobes, 180&deg; apart"),
            ("Bearings", "6804 (20 &times; 32 &times; 7) on each cam"), ("Output", "6 &times; &Oslash;6 pins through &Oslash;9 holes on &Oslash;52"),
            ("Envelope", "&Oslash;112 &times; 41.5 mm, including shafts"), ("Material", "Discs and pins: steel or PETG for a printed prototype")]
    gdt = [("Disc bearing bore &Oslash;32", "&Oslash;32 H7; datum A", "Press fit for the 6804 outer ring"),
           ("Cam &Oslash;20", "&Oslash;20 k6", "Light interference with the bearing inner ring"),
           ("6&times; output holes &Oslash;9", "Position &Oslash;0.03 to A", "Uneven holes would load one pin"),
           ("12&times; pin holes in ring", "Position &Oslash;0.02 to the housing bore", "Pin circle sets backlash"),
           ("Disc faces", "Parallelism 0.02", "Stops the two discs rubbing")]
    files = [("cycloidal-gearbox/cycloidal_gearbox_drawing.pdf", "Assembly drawing (PDF)", "760 KB"),
             ("cycloidal-gearbox/cycloidal_gearbox_assembly.step", "Full assembly, all parts (STEP)", "2.4 MB")]
    cad_page("cycloidal-gearbox", "Cycloidal gearbox, 11:1",
             "A compact two-disc cycloidal reducer for a robot joint, designed from the cycloid equation and checked for clashes.",
             "cycloidal-gearbox", ["cycloidal-gearbox-disc.png"], spec, design, gdt, files, WIP)


def bracket_page():
    design = '''<h3>What it is</h3>
<p>An L-shaped aluminium bracket that holds a 608 bearing for a shaft, bolted to a plate with four M6 screws. Simple on purpose: the point is choosing the right fits, clearances and datums.</p>
<h3>Design decisions</h3>
<ul>
<li><b>Datums follow how it is held and used.</b> A = the bolted base face, B = the back of the upright, C = one side face. The bore is located from the faces that locate the part in the machine.</li>
<li><b>Bore at H7 for the bearing.</b> The 608 bearing (22 mm OD) needs a controlled fit, so the bore gets H7 and Ra 1.6; everything else is ISO 2768-m general tolerance.</li>
<li><b>Gussets for stiffness.</b> Two 6 mm triangular gussets stop the upright bending when the shaft is loaded.</li>
<li><b>Clearance holes, not tight holes.</b> M6 bolts go through 6.6 mm holes with a position tolerance of &Oslash;0.2, which still assembles in the worst case.</li>
<li><b>Machinable in two set-ups</b> on a 3-axis mill, with no undercuts.</li>
</ul>'''
    spec = [("Material", "6061-T6 aluminium, clear anodised"), ("Size", "80 &times; 50 &times; 62 mm, 8 mm walls"),
            ("Bearing", "608 (8 &times; 22 &times; 7) in &Oslash;22 H7 bore"), ("Mounting", "4 &times; M6 on a 64 &times; 24 pattern"),
            ("Cover holes", "4 &times; M4 on a 32 mm square"), ("General tolerance", "ISO 2768-m"), ("Process", "3-axis CNC milling")]
    gdt = [("Base face", "Datum A; flatness 0.02", "Sits flat on the mounting plate"),
           ("Upright back face", "Datum B; perpendicularity 0.03 to A", "Keeps the shaft parallel to the base"),
           ("&Oslash;22 bore", "&Oslash;22 H7, position &Oslash;0.02 to A|B|C, Ra 1.6", "Bearing fit and shaft location"),
           ("4&times; &Oslash;6.6 thru", "Position &Oslash;0.2 to A|B|C", "Bolts always fit"),
           ("4&times; M4-6H", "Position &Oslash;0.1 to A|B|C", "Bearing cover lines up")]
    files = [("bracket/bearing_bracket_drawing.pdf", "Drawing (PDF)", "750 KB"), ("bracket/bearing_bracket.step", "Bracket (STEP)", "35 KB")]
    cad_page("bracket", "Machined bearing bracket",
             "A 6061 aluminium bracket for a 608 bearing, designed for 3-axis CNC milling, with a dimensioned drawing.",
             "bracket", [], spec, design, gdt, files, WIP)


def cover_page():
    design = '''<h3>What it is</h3>
<p>A battery-compartment door in ABS, the kind on a remote or a handheld meter. Two tabs hook in at one end and a cantilever snap-fit latches at the other. Small, but it has every moulding rule in it.</p>
<h3>Design decisions</h3>
<ul>
<li><b>Even walls.</b> 1.8 mm plate and 1.5 mm skirt; ribs are 1.0 mm (about 55% of the wall) so they don't leave sink marks on the top face.</li>
<li><b>1&deg; draft</b> on the skirt so the part releases from the mould; rounded corners for flow.</li>
<li><b>Snap-fit sized by strain.</b> Cantilever beam 11 mm long, 1.4 mm thick, with a 1.0 mm hook. To pass the opening the beam bends y = 0.75 mm (1.0 hook minus 0.25 clearance). Strain &epsilon; = 1.5&middot;y&middot;t / L&sup2; = 1.5 &times; 0.75 &times; 1.4 / 11&sup2; = 1.3% (1.7% even if it bent the full 1.0 mm), under the roughly 2.5% design guides allow for ABS. A 9 mm beam would reach 2.6%, so the beam was lengthened.</li>
<li><b>Latch stack-up.</b> The hook's catch face sits 8.4 mm below the cover; the deck is 8.2 mm thick. Nominal play 0.20 mm. With &plusmn;0.10 mm on each: worst case 0 to 0.40 mm (always latches, never rattles more than 0.4 mm); statistical (RSS) 0.06 to 0.34 mm.</li>
<li><b>Side clearance.</b> The opening is the skirt size + 0.25 mm per side, so the cover drops in even at the tolerance limits.</li>
</ul>'''
    spec = [("Material", "ABS, injection moulded"), ("Size", "62 &times; 34 mm, plate 1.8 mm"),
            ("Skirt", "1.5 mm wall, 4 mm deep, 1&deg; draft"), ("Ribs", "1.0 mm (~55% of wall)"),
            ("Snap-fit", "Beam 11 &times; 1.4 &times; 8 mm, hook 1.0 mm, strain 1.3%"),
            ("Latch play", "0.20 nominal; 0–0.40 worst case"), ("Mating part", "8.2 mm deck, 0.25 mm clearance per side")]
    gdt = [("Plate underside", "Datum A; flatness 0.15", "Seals evenly on the deck"),
           ("Hinge tabs", "Datum B", "The cover pivots on them"),
           ("Hook catch face", "8.4 &plusmn;0.10 from A", "Sets the latch play (stack-up)"),
           ("Skirt outline", "Profile 0.20 to A|B", "Drop-in fit in the opening"),
           ("Snap beam", "1.4 &plusmn;0.05 thick", "Thickness drives strain and force")]
    files = [("snap-cover/battery_cover_drawing.pdf", "Assembly drawing (PDF)", "720 KB"),
             ("snap-cover/cover_assembly.step", "Cover + deck assembly (STEP)", "125 KB")]
    cad_page("snap-fit-cover", "Snap-fit moulded battery cover",
             "An ABS battery door designed for injection moulding: draft, even walls, ribs, a cantilever snap-fit sized by strain, and a latch tolerance stack-up.",
             "snap-cover", ["snap-cover-underside.png"], spec, design, gdt, files, WIP)


def mould_page():
    repo = f"{GITHUB}/injection-mould-cooling-study"
    body = f'''<div class="wrap">
<div class="crumb"><a href="../projects.html">Projects</a> / CAD</div>
<div class="phead"><span class="tag">CAD</span><h1>Injection mould design and cooling study</h1>
<p class="lead">I had 3D-printed a box for a posture-sensing chair. Here I modelled a mould to make a version of it by injection moulding, then compared 8 ways of cooling it.</p></div>
<h2 style="margin-top:26px">Which design makes boxes fastest?</h2>
<p>Eight machines make the same box. Only the cooling design changes. The mould can open only once the box is cool enough.</p>
<iframe id="sim" src="../files/injection-mould/machines.html?embed&amp;v=2" title="Animation of moulding machines with different cooling designs" style="width:100%;height:1150px;border:0;display:block"></iframe>
<p class="hint">The temperatures and times come from a 3D heat simulation. The machine is only an illustration, shown at 4 times real speed, and no mould was made. The dashed feed channel leads to the gate on the long side of the box, which this cut does not pass through.</p>
<h2 style="margin-top:34px">See the designs in 3D</h2>
<p>Turn the parts yourself: whole, see-through and cut in half. It shows the core with no water, the 3D-printed loop, the drilled holes, and the suggested changes.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:16px">
<a href="../files/injection-mould/designs_3d.html" style="color:inherit"><img src="../assets/mould/cut_loop.png" alt="Mould cut in half, with a water loop under the box" style="width:100%;height:auto;display:block;border-radius:8px"><b style="display:block;margin-top:8px">3D-printed loop</b>24.5 s to cool</a>
<a href="../files/injection-mould/designs_3d.html" style="color:inherit"><img src="../assets/mould/cut_drilled.png" alt="Mould cut in half, with three upright water holes" style="width:100%;height:auto;display:block;border-radius:8px"><b style="display:block;margin-top:8px">Drilled holes, first design</b>22.8 s to cool</a>
<a href="../files/injection-mould/designs_3d.html" style="color:inherit"><img src="../assets/mould/cut_suggested.png" alt="Mould cut in half, with the water holes closer to the box" style="width:100%;height:auto;display:block;border-radius:8px"><b style="display:block;margin-top:8px">Drilled holes, suggested changes</b>18.1 s to cool</a>
</div>
<p style="margin-top:12px"><a class="btn small" href="../files/injection-mould/designs_3d.html">Open the 3D view</a></p>
<div class="cols" style="margin-top:24px"><div>
<h3>What I found</h3>
<ul>
<li><b>In this study, drilled water holes beat the 3D-printed loop</b> (22.8 s against 24.5 s), because printed steel carries heat less well. In the same steel as the drilled core, the loop was slightly faster (21.0 s), but it could not be drilled.</li>
<li><b>The four screw posts are the slowest part to cool,</b> not the walls.</li>
<li><b>Suggested changes:</b> thinner posts (5 to 4.5 mm) and water holes 6.5 mm deeper cut the simulated cooling time by 21%.</li>
<li><b>Copper alloy pins were faster still,</b> but they cost more and wear faster than steel.</li>
</ul>
<h3>Who did what</h3>
<p>I modelled the box, the mould and the drawing in Fusion 360, and chose thinner screw posts as the main fix. The heat simulator and the animation were developed by AI.</p>
<h3>Limits</h3>
<p>It covers heat only, not plastic flow, warping or strength. Thinner posts are weaker, so they would need a screw test. The CAD files and drawing show the first design, before the suggested changes.</p>
</div><div>
<div class="box"><h3>Time until the box is cool enough</h3><table class="spec">
<tr><th>No water in the core</th><td>39.5 s</td></tr>
<tr><th>3D-printed loop</th><td>24.5 s</td></tr>
<tr><th>Drilled holes (first design)</th><td>22.8 s</td></tr>
<tr><th>Drilled + suggested changes</th><td><b>18.1 s</b></td></tr></table></div>
<div class="box files" style="margin-top:16px"><h3>Files</h3><a href="../files/injection-mould/core_insert_drawing.pdf" target="_blank" rel="noopener">Core insert drawing <span>PDF</span></a><a href="{repo}" target="_blank" rel="noopener">CAD files and code <span>GitHub</span></a></div>
</div></div>
<div class="figrow two" style="margin-top:24px"><img src="../assets/mould/box_and_mould.png" alt="The box, and the mould core and cavity"><img src="../assets/mould/two_ways_to_cool.png" alt="Drilled water holes and a loop channel, cut open"></div>
</div>
<script>
(function(){{var f=document.getElementById('sim');function fit(){{try{{var d=f.contentDocument.querySelector('main');new ResizeObserver(function(){{f.style.height=Math.ceil(d.getBoundingClientRect().height)+8+'px'}}).observe(d)}}catch(e){{}}}}
f.addEventListener('load',fit);if(f.contentDocument&&f.contentDocument.readyState==='complete')fit();}})();
</script>'''
    page("projects/injection-mould.html", "Injection mould design and cooling study · Vihaan Khurana", body, "projects", desc="An injection mould modelled in Fusion 360, with 8 cooling designs compared in a 3D heat simulation.")


def gripper_page():
    repo = f"{GITHUB}/shuttlecock-gripper"
    body = f'''<div class="wrap">
<div class="crumb"><a href="../projects.html">Projects</a> / CAD</div>
<div class="phead"><span class="tag">CAD</span><h1>Robot gripper for shuttlecocks</h1>
<p class="lead">I play badminton, and picking up shuttles after practice is a chore. So I designed new fingers for an open-source robot arm, the SO-101, that hold a shuttlecock by its cork and stay clear of the feathers.</p></div>
<div class="figrow two" style="margin-top:24px"><img src="../assets/gripper/holding.png" alt="Gripper holding a shuttlecock by its cork"><img src="../assets/gripper/closeup.png" alt="Cork seated in two V-shaped pads"></div>
<div class="cols" style="margin-top:24px"><div>
<h3>The problem</h3>
<p>A shuttlecock weighs about 5 g and needs only about 0.1 N of grip. The arm's motor can push with far more than that. The fingers have to be gentle on the shuttle and still survive the motor.</p>
<h3>What I chose</h3>
<ul>
<li><b>Two V-shapes, not a curve.</b> A curve fits one cork size. The V's hold any cork from 25 to 28 mm on four lines.</li>
<li><b>A 14.7&deg; tilt,</b> because the jaw swings in an arc. It keeps both V's seated on small and large corks.</li>
<li><b>Soft 1.5 mm pads</b> on the cork, with the feathers 2 mm clear.</li>
<li><b>The arm's original mounts,</b> so nothing else on the robot changes.</li>
</ul>
<h3>Limits</h3>
<p>This is a design. It has not been printed or tested on a robot yet. The strength check covers the new fingers only, not the original mounts or the joint between them. The motor force would need a limit in software, or it could crush the cork.</p>
</div><div>
<div class="box"><h3>Peak stress at full motor torque</h3><table class="spec">
<tr><th>Moving finger, 4 mm thick</th><td>35.6 MPa, fails</td></tr>
<tr><th>Moving finger, 8 mm thick</th><td><b>10.6 MPa, passes</b></td></tr>
<tr><th>Fixed finger, 8 mm thick</th><td>6.5 MPa, passes</td></tr>
<tr><th>Limit used for printed plastic</th><td>25 MPa</td></tr></table></div>
<div class="box files" style="margin-top:16px"><h3>Files</h3><a href="../files/shuttlecock-gripper/shuttlecock_gripper_fingers.pdf" target="_blank" rel="noopener">Drawing <span>PDF</span></a><a href="../files/shuttlecock-gripper/shuttlecock_gripper_assembly.step">Assembly <span>STEP</span></a><a href="{repo}" target="_blank" rel="noopener">All CAD files <span>GitHub</span></a></div>
</div></div>
<h2 style="margin-top:34px">Does it fit every cork?</h2>
<p>Shuttle corks are 25 to 28 mm wide. The red dots show where the pads touch.</p>
<img src="../assets/gripper/fit.png" alt="Fit check on 25 and 28 mm corks" style="width:100%;height:auto;display:block;border-radius:8px">
<h2 style="margin-top:34px">Is it strong enough?</h2>
<p>I compared 4 mm and 8 mm fingers with a 2D finite element calculation, at full motor torque.</p>
<img src="../assets/gripper/strength.png" alt="Stress in 4 mm and 8 mm fingers" style="width:100%;height:auto;display:block;border-radius:8px">
<p class="hint">Based on the SO-101 arm by TheRobotStudio (Apache 2.0). The original mounting parts are theirs; the fingers and pads are mine.</p>
</div>'''
    page("projects/shuttlecock-gripper.html", "Robot gripper for shuttlecocks · Vihaan Khurana", body, "projects", desc="3D-printable gripper fingers for the open-source SO-101 robot arm, modelled in Fusion 360 to hold a shuttlecock by its cork.")


def sensor_page():
    repo = f"{GITHUB}/badminton-swing-sensor-case"
    body = f'''<div class="wrap">
<div class="crumb"><a href="../projects.html">Projects</a> / CAD</div>
<div class="phead"><span class="tag">CAD</span><h1>Clip-on case for a badminton swing sensor</h1>
<p class="lead">A sensor on a racket has to be light, stay put with sweaty hands and open for charging. This case and clip hold a small motion-sensor board and battery, for an estimated 12.5 g in total.</p></div>
<div class="figrow two" style="margin-top:24px"><img src="../assets/sensor-case/on_racket.png" alt="Case clipped on the racket shaft, just above the cone"><img src="../assets/sensor-case/exploded.png" alt="Exploded view of the lid, board, battery, base, pads and strap"></div>
<div class="cols" style="margin-top:24px"><div>
<h3>The main decision: which clip?</h3>
<p>A push-on C-clip is simpler, but by calculation it turns on the shaft with sweaty hands. A hinged strap with a latch needs two more parts, and it holds. Twisting is harder to stop than sliding, because the weight sits about 10 mm off the shaft.</p>
<h3>How it goes together</h3>
<ul>
<li><b>Lid:</b> two tongues and two snap-fits, so it opens without tools.</li>
<li><b>Base:</b> holds the battery under the board, with a USB-C opening for charging.</li>
<li><b>Strap:</b> hinges on a steel pin and clicks shut over soft silicone pads.</li>
</ul>
<h3>What I would change next</h3>
<ul>
<li><b>A stronger sensor.</b> This board reads up to 16 g, and a hard swing goes well past that.</li>
<li><b>More room in the snap-fits.</b> They pass by a small margin and need a print test first.</li>
</ul>
<h3>Limits</h3>
<p>This is a design. It has not been printed or tested. The checks are hand calculations with assumed friction, pad stiffness and plastic limits.</p>
</div><div>
<div class="box"><h3>Checks</h3><table class="spec">
<tr><th>Weight (target under 15 g)</th><td><b>12.5 g</b></td></tr>
<tr><th>Snap-fit strain (limit 2.4%)</th><td>2.1%</td></tr>
<tr><th>C-clip, twist factor</th><td>0.6, turns</td></tr>
<tr><th>Hinged strap, twist factor</th><td><b>2.2, holds</b></td></tr>
<tr><th>Pull it is checked for</th><td>6 N</td></tr></table></div>
<div class="box files" style="margin-top:16px"><h3>Files</h3><a href="../files/swing-sensor-case/Drawing_base.pdf" target="_blank" rel="noopener">Drawing of the base <span>PDF</span></a><a href="../files/swing-sensor-case/RacketSensorCase_assembly.step">Assembly <span>STEP</span></a><a href="{repo}" target="_blank" rel="noopener">Parts list, build plan and CAD <span>GitHub</span></a></div>
</div></div>
<h2 style="margin-top:34px">Inside the case</h2>
<img src="../assets/sensor-case/sections.png" alt="Cross-sections through the clip, the lid catches and the USB end" style="width:100%;height:auto;display:block;border-radius:8px">
<p class="hint">Racket sensors are not a new idea: see the University of Virginia and Volante projects credited on GitHub. This case and clip are a new design.</p>
</div>'''
    page("projects/swing-sensor-case.html", "Clip-on case for a badminton swing sensor · Vihaan Khurana", body, "projects", desc="A 12.5 g snap-fit case and racket clip for a badminton swing sensor, with weight, snap-fit and clip checks.")


def fyp_page():
    body = f'''<div class="wrap">
<div class="crumb"><a href="../projects.html">Projects</a> / Engineering &amp; data</div>
<div class="phead"><span class="tag blue">MATLAB</span><h1>Condition monitoring for autonomous mobile robots</h1>
<p class="lead">Final-year project, Schaeffler-NTU Joint Lab (AY2024/25). An LSTM model that predicts a robot's motor torque from its drivetrain signals, as a base for spotting faults.</p></div>
<div class="cols" style="margin-top:20px"><div>
<h3>What I did</h3>
<ul>
<li>Trained an LSTM in MATLAB on 18,960 telemetry samples from the lab's omnidirectional robot (force, wheel acceleration, brake torque, motor speed, current, voltage), with a chronological 60/20/20 split.</li>
<li>Added a physics-derived torque input from earlier lab work: test R&sup2; rose from 0.941 to 0.983.</li>
<li>Ran 7 experiments: baseline, without the physics input, noisy labels, drop-one-feature ablation, leave-one-speed-out, fault injection on voltage and speed, and a CNN-LSTM hybrid (R&sup2; 0.911, worse than the plain LSTM).</li>
<li>Built a MATLAB GUI for live RS485 telemetry and plots on the lab platform.</li>
</ul>
<h3>What I learned</h3>
<ul>
<li>The model failed on an unseen high-speed regime, so it needs training data across the full speed range before it can be trusted.</li>
<li>Residuals shifted when faults were injected, but the alarm thresholds need tuning before this works as a detector.</li>
</ul></div>
<div><div class="box"><h3>Numbers</h3><table class="spec">
<tr><th>Test R&sup2;</th><td>0.983 (RMSE 0.028)</td></tr>
<tr><th>Without physics input</th><td>0.941</td></tr>
<tr><th>Samples</th><td>18,960</td></tr>
<tr><th>Model</th><td>LSTM (96 units) &rarr; FC 64 &rarr; FC 1</td></tr>
<tr><th>Tools</th><td>MATLAB Deep Learning Toolbox</td></tr></table>
<a class="btn small" href="{GITHUB}/amr-condition-monitoring-lstm" target="_blank" rel="noopener">Code and report on GitHub</a></div></div></div></div>'''
    page("projects/fyp-condition-monitoring.html", "Robot condition monitoring · Vihaan Khurana", body, "projects")


OLD_CAPTIONS = {
    "img_07": "Game controller ergonomic study, shaped in foam",
    "img_01": "Foam form study for a handheld product",
    "img_06": "Arduino electronics prototype",
    "img_08": "Mechanism prototypes in the workshop",
    "img_02": "Underwater vehicle hardware",
    "img_03": "Image detection testing",
    "img_09": "Plant-watering rover: project showcase (NTU EID)",
    "img_04": "Sculpture work in progress: watch parts and coins",
    "img_05": "&ldquo;Time Flies at the Seaside&rdquo;, finished sculpture",
    "img_11": "Painted foam controller model",
    "img_14": "Foam model checked against a real controller",
    "img_12": "White form models of product concepts",
    "img_15": "Curved form model",
    "img_10": "Plant-watering rover with its electronics",
    "img_13": "Sculpture work in progress",
}
VID_CAPTIONS = {
    "d8ba899fb68e49f8baa485d0aff10440": "Tabletop football game mechanism",
    "26cc4bcdcfec4e53ba0ecc819f663317": "Autonomous plant-watering rover (NTU EID project)",
    "b459de23ef654a2c81b53e3a103e7d0b": "Plant-watering rover on the test track",
    "598c18b4668843ed9e6ef8de6cdf0040": "Plant-watering rover outdoor run",
    "a3f63adad848410ba02e0642380f789a": "Machined brass gyroscope (MA2071 lab): lathe, milling, drilling, CNC",
    "c7061dbeed8d4e739df7faea1127bea4": "Building a prototype in the workshop",
    "7ee2293d3d9e4bf588ef8ed8705e1e12": "Workshop session",
}


GAL_CATS = {
    "img_07": "models", "img_01": "models", "img_11": "models", "img_14": "models", "img_12": "models", "img_15": "models",
    "img_06": "electronics", "img_08": "prototypes", "img_02": "robotics", "img_03": "robotics", "img_09": "robotics",
    "img_10": "robotics electronics", "img_04": "sculpture", "img_05": "sculpture", "img_13": "sculpture",
    "d8ba899fb68e49f8baa485d0aff10440": "prototypes", "26cc4bcdcfec4e53ba0ecc819f663317": "robotics",
    "b459de23ef654a2c81b53e3a103e7d0b": "robotics", "598c18b4668843ed9e6ef8de6cdf0040": "robotics",
    "a3f63adad848410ba02e0642380f789a": "machining", "c7061dbeed8d4e739df7faea1127bea4": "prototypes",
    "7ee2293d3d9e4bf588ef8ed8705e1e12": "prototypes",
}
GAL_FILTERS = [("all", "All"), ("machining", "Machining"), ("robotics", "Robotics"), ("models", "Product models"),
               ("electronics", "Electronics"), ("prototypes", "Prototypes"), ("sculpture", "Sculpture")]


def design_build():
    olddir = os.path.join(ROOT, "assets", "old")
    imgs = sorted(f for f in os.listdir(olddir) if f.startswith("img_") and f.endswith((".jpg", ".png")))
    vids = sorted(f for f in os.listdir(olddir) if f.startswith("vid_") and f.endswith(".mp4") and os.path.getsize(os.path.join(olddir, f)) > 10000)
    order = [k for k in OLD_CAPTIONS] + [os.path.splitext(f)[0] for f in imgs if os.path.splitext(f)[0] not in OLD_CAPTIONS]
    figs = []
    for k in order:
        f = next((x for x in imgs if x.startswith(k + ".")), None)
        if not f:
            continue
        figs.append(f'<figure data-cats="{GAL_CATS.get(k, "prototypes")}"><img loading="lazy" src="../assets/old/{f}" alt="{OLD_CAPTIONS.get(k, "NTU design work")}"><figcaption>{OLD_CAPTIONS.get(k, "NTU design work")}</figcaption></figure>')
    vids = sorted(vids, key=lambda v: list(VID_CAPTIONS).index(v[4:-4]) if v[4:-4] in VID_CAPTIONS else 99)
    vfigs = []
    for v in vids:
        poster = v.replace("vid_", "poster_").replace(".mp4", ".jpg")
        vfigs.append(f'<figure data-cats="{GAL_CATS.get(v[4:-4], "prototypes")}"><video controls preload="none" playsinline poster="../assets/old/{poster}" src="../assets/old/{v}"></video><figcaption>{VID_CAPTIONS.get(v[4:-4], "Prototype video")}</figcaption></figure>')
    body = f'''<div class="wrap">
<div class="crumb">Prototypes &amp; Photos</div>
<div class="phead"><span class="tag grey">Hands-on</span><h1>Prototypes &amp; Photos</h1>
<p class="lead">Physical design work from NTU: foam and clay ergonomic models, electronics prototypes, robotics hardware and sculpture.</p></div>
<h2 id="icaps" style="margin-top:26px">i-CAPS posture-sensing chair &middot; Bronze Prize</h2>
<p>11th International Students Joint Capstone Design Project (i-CAPS) Competition, Korea, August 2024. A team of three NTU students and two from Jeju National University built a chair that senses how you sit: four flat pressure sensors on the seat and four on the backrest feed small controller boards, with a 3D-printed enclosure for the power switch and display on the front leg. My part was the ergonomic design and the electronics.</p>
<div class="figrow"><img src="../assets/icaps/chair_cutout.jpg" alt="Posture-sensing chair with pressure sensors on seat and backrest"><img src="../assets/icaps/chair_korea.jpg" alt="The chair at the i-CAPS competition in Korea"></div>
<h2 id="robotics" style="margin-top:22px">Robotics</h2>
<p><b>NTU Mecatron, autonomous underwater vehicle (2023).</b> I drew the vehicle's wiring schematic in EasyEDA: an Arduino Mega 2560 driving eight thruster ESCs, an I2C depth sensor through a 3.3/5 V logic-level converter, an NVIDIA Jetson TX2 for vision, and separate 3S and 4S LiPo supplies for electronics and thrusters. I also owned the external cabling and component housings, and pool-tested the hardware. <a href="../assets/mecatron/mecatron_wiring_schematic_2023.pdf" target="_blank" rel="noopener">View the schematic (PDF)</a></p>
<div class="figrow"><video controls preload="none" playsinline poster="../assets/mecatron/auv_build_poster.png" src="../assets/mecatron/auv_build.mp4" style="width:100%;border:1px solid var(--line);border-radius:10px;background:#f4f5f7"></video><img src="../assets/old/img_02.jpg" alt="Underwater vehicle hardware"></div>
<p><b>MAJU Robotics (2023):</b> a perovskite solar-cell phone case prototype, and image detection on TurtleBot and hexapod robots.</p>
<h2 id="videos" style="margin-top:22px">Videos and photos</h2>
<p class="sub-h" id="photos">Pick a filter. <a href="../projects.html#cad">CAD models are on the Projects page &rarr;</a></p>
{filter_bar("dgal", GAL_FILTERS)}
<div class="gallery" id="dgal" style="margin-top:12px">{''.join(vfigs)}{''.join(figs)}</div>
</div>
{FILTER_JS}'''
    page("projects/design-and-build.html", "Prototypes & Photos · Vihaan Khurana", body, "protos")


if __name__ == "__main__":
    home(); projects(); gearbox_page(); bracket_page(); cover_page(); mould_page(); gripper_page(); sensor_page(); fyp_page(); design_build()
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print("built")
