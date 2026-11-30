import os

os.makedirs('assets', exist_ok=True)

projects = [
    {
        "id": "moon-01",
        "label": "MOON 01",
        "name": "TintVision",
        "desc": "A project in progress.",
        "lang": "Kotlin",
        "color": "#7c3aed",
        "planet_color": "#a78bfa"
    },
    {
        "id": "moon-02",
        "label": "MOON 02",
        "name": "VYORA",
        "desc": "A project in progress.",
        "lang": "Kotlin",
        "color": "#38bdf8",
        "planet_color": "#38bdf8"
    },
    {
        "id": "moon-03",
        "label": "MOON 03",
        "name": "AquaTrack",
        "desc": "A project in progress.",
        "lang": "Kotlin",
        "color": "#06b6d4",
        "planet_color": "#22d3ee"
    },
    {
        "id": "moon-04",
        "label": "MOON 04",
        "name": "Suiverliverson",
        "desc": "A project in progress.",
        "lang": "Kotlin",
        "color": "#facc15",
        "planet_color": "#fbbf24"
    }
]

for p in projects:
    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" width="580" height="230" viewBox="0 0 580 230" fill="none">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#060919"/>
      <stop offset="50%" stop-color="#090d24"/>
      <stop offset="100%" stop-color="#030510"/>
    </linearGradient>

    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <!-- Background Card Container -->
  <rect width="580" height="230" rx="20" fill="url(#bg)" stroke="#111827" stroke-width="2"/>

  <!-- Star Field Particles (Crosses, dots, and glowing stars exactly like reference image) -->
  <g fill="#ffffff" opacity="0.85">
    <!-- Star Dots -->
    <circle cx="25" cy="20" r="1.2"/>
    <circle cx="120" cy="45" r="1.8"/>
    <circle cx="180" cy="25" r="1.0"/>
    <circle cx="260" cy="70" r="1.5"/>
    <circle cx="340" cy="30" r="1.2"/>
    <circle cx="410" cy="80" r="1.6"/>
    <circle cx="490" cy="25" r="1.0"/>
    <circle cx="530" cy="65" r="1.5"/>

    <circle cx="45" cy="115" r="1.5"/>
    <circle cx="150" cy="165" r="1.2"/>
    <circle cx="230" cy="120" r="1.8"/>
    <circle cx="310" cy="175" r="1.0"/>
    <circle cx="430" cy="125" r="2.0"/>
    <circle cx="510" cy="160" r="1.3"/>

    <circle cx="30" cy="200" r="1.2"/>
    <circle cx="110" cy="210" r="1.6"/>
    <circle cx="200" cy="195" r="1.0"/>
    <circle cx="300" cy="215" r="1.5"/>
    <circle cx="390" cy="190" r="1.2"/>
    <circle cx="520" cy="205" r="1.4"/>

    <!-- Star Crosses (+) -->
    <path d="M70 40 V44 M68 42 H72" stroke="#ffffff" stroke-width="1" opacity="0.7"/>
    <path d="M290 110 V114 M288 112 H292" stroke="#ffffff" stroke-width="1" opacity="0.8"/>
    <path d="M470 170 V174 M468 172 H472" stroke="#ffffff" stroke-width="1" opacity="0.7"/>
    <path d="M160" y="200" d="M160 198 V202 M158 200 H162" stroke="#ffffff" stroke-width="1" opacity="0.6"/>

    <!-- Cyan & Gold Glow Stars -->
    <circle cx="85" cy="85" r="1.3" fill="#38bdf8"/>
    <circle cx="360" cy="140" r="1.5" fill="#facc15"/>
    <circle cx="440" cy="50" r="1.2" fill="#a78bfa"/>
  </g>

  <!-- Top Right Saturn Planet with Glow Ring -->
  <g transform="translate(515, 45)" filter="url(#glow)">
    <circle cx="0" cy="0" r="13" fill="{p['planet_color']}"/>
    <ellipse cx="0" cy="0" rx="22" ry="5" transform="rotate(-20)" fill="none" stroke="#ffffff" stroke-width="2.2" opacity="0.9"/>
  </g>

  <!-- MOON Tag -->
  <text x="35" y="42" fill="#facc15" font-family="'Press Start 2P', 'Courier New', monospace" font-size="13" font-weight="bold" letter-spacing="2">{p['label']}</text>

  <!-- Project Name -->
  <text x="35" y="90" fill="#ffffff" font-family="system-ui, -apple-system, sans-serif" font-size="22" font-weight="900" letter-spacing="0.5">{p['name']}</text>

  <!-- Description -->
  <text x="35" y="125" fill="#cbd5e1" font-family="system-ui, -apple-system, sans-serif" font-size="13.5" font-weight="600">{p['desc']}</text>

  <!-- Footer (Stars, Forks, Language) -->
  <g transform="translate(35, 185)" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700">
    <text x="0" y="0" fill="#facc15">★ <tspan fill="#ffffff">0</tspan></text>
    <text x="50" y="0" fill="#38bdf8">⑂ <tspan fill="#ffffff">0</tspan></text>

    <!-- Language Pill -->
    <g transform="translate(105, -14)">
      <rect width="85" height="22" rx="6" fill="{p['color']}" fill-opacity="0.3" stroke="{p['color']}" stroke-width="1.2"/>
      <rect x="10" y="6" width="10" height="10" rx="2" fill="{p['color']}"/>
      <text x="26" y="15" fill="#ffffff" font-size="11.5" font-weight="800">{p['lang']}</text>
    </g>
  </g>
</svg>'''

    filepath = f"assets/{p['id']}.svg"
    open(filepath, 'w', encoding='utf-8').write(svg_content)
    print(f'Wrote {filepath}')

print('Generated starry moon project cards!')
