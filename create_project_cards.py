import os

# Create assets directory
os.makedirs('assets', exist_ok=True)

projects = [
    {
        "id": "moon-01",
        "label": "MOON 01",
        "name": "TintVision",
        "desc": "Modern Android Vision & Image Processing Application",
        "lang": "Kotlin",
        "color": "#7c3aed",
        "repo": "TintVision",
        "planet_color": "#a78bfa"
    },
    {
        "id": "moon-02",
        "label": "MOON 02",
        "name": "VYORA",
        "desc": "Next-Gen Android Mobile Application & UI",
        "lang": "Kotlin",
        "color": "#38bdf8",
        "repo": "VYORA",
        "planet_color": "#38bdf8"
    },
    {
        "id": "moon-03",
        "label": "MOON 03",
        "name": "AquaTrack",
        "desc": "Smart Hydration & Health Tracker App for Android",
        "lang": "Kotlin",
        "color": "#06b6d4",
        "repo": "AquaTrack",
        "planet_color": "#22d3ee"
    },
    {
        "id": "moon-04",
        "label": "MOON 04",
        "name": "Suiverliverson",
        "desc": "Delivery & Logistics Tracking System",
        "lang": "Kotlin",
        "color": "#facc15",
        "repo": "Suiverliverson",
        "planet_color": "#fbbf24"
    }
]

for p in projects:
    svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="580" height="230" viewBox="0 0 580 230" fill="none">
  <defs>
    <linearGradient id="bg-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070a1d"/>
      <stop offset="50%" stop-color="#0a0e28"/>
      <stop offset="100%" stop-color="#040614"/>
    </linearGradient>

    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <!-- Background Card -->
  <rect width="580" height="230" rx="20" fill="url(#bg-grad)" stroke="#1e293b" stroke-width="2"/>
  <rect x="3" y="3" width="574" height="224" rx="18" fill="none" stroke="{p['planet_color']}" stroke-width="1" opacity="0.3"/>

  <!-- Star Field Particles (Space background) -->
  <g fill="#ffffff">
    <circle cx="30" cy="25" r="1.2" opacity="0.8"/>
    <circle cx="90" cy="70" r="1.6" opacity="0.9"/>
    <circle cx="160" cy="30" r="1.2" opacity="0.6"/>
    <circle cx="240" cy="85" r="2.0" opacity="0.8"/>
    <circle cx="310" cy="40" r="1.5" opacity="0.5"/>
    <circle cx="390" cy="75" r="1.2" opacity="0.7"/>
    <circle cx="480" cy="35" r="1.6" opacity="0.9"/>
    <circle cx="540" cy="80" r="1.4" opacity="0.6"/>

    <circle cx="50" cy="130" r="1.5" opacity="0.7"/>
    <circle cx="130" cy="180" r="1.0" opacity="0.4"/>
    <circle cx="220" cy="140" r="1.8" opacity="0.8"/>
    <circle cx="320" cy="190" r="1.3" opacity="0.6"/>
    <circle cx="420" cy="135" r="2.1" opacity="0.9"/>
    <circle cx="510" cy="170" r="1.2" opacity="0.5"/>

    <circle cx="80" cy="200" r="1.7" opacity="0.8"/>
    <circle cx="180" cy="215" r="1.2" opacity="0.6"/>
    <circle cx="280" cy="210" r="1.5" opacity="0.7"/>
    <circle cx="370" cy="215" r="1.8" opacity="0.9"/>
    <circle cx="460" cy="205" r="1.2" opacity="0.5"/>

    <!-- Accent Cyan & Amber Stars -->
    <circle cx="70" cy="95" r="1.4" fill="#38bdf8" opacity="0.9"/>
    <circle cx="290" cy="120" r="1.6" fill="#facc15" opacity="0.8"/>
    <circle cx="450" cy="90" r="1.3" fill="#38bdf8" opacity="0.8"/>
    <circle cx="530" cy="145" r="1.5" fill="#a78bfa" opacity="0.9"/>
  </g>

  <!-- Decorative Planet in Top Right Corner -->
  <g transform="translate(510, 40)" filter="url(#glow)">
    <circle cx="0" cy="0" r="16" fill="{p['planet_color']}" opacity="0.85"/>
    <ellipse cx="0" cy="0" rx="26" ry="6" transform="rotate(-20)" fill="none" stroke="#ffffff" stroke-width="2.5" opacity="0.9"/>
  </g>

  <!-- MOON Tag -->
  <text x="35" y="42" fill="#facc15" font-family="'Courier New', Courier, monospace" font-size="14" font-weight="bold" letter-spacing="2">🪐 {p['label']}</text>

  <!-- Project Title -->
  <text x="35" y="90" fill="#ffffff" font-family="system-ui, -apple-system, sans-serif" font-size="24" font-weight="900" letter-spacing="0.5">{p['name']}</text>

  <!-- Project Description -->
  <text x="35" y="128" fill="#cbd5e1" font-family="system-ui, -apple-system, sans-serif" font-size="13.5" font-weight="600">{p['desc']}</text>

  <!-- Footer Stats (Stars, Forks, Language Badge) -->
  <g transform="translate(35, 185)" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700">
    <!-- Stars -->
    <text x="0" y="0" fill="#facc15">⭐ <tspan fill="#ffffff">0</tspan></text>

    <!-- Forks -->
    <text x="65" y="0" fill="#38bdf8">🍴 <tspan fill="#ffffff">0</tspan></text>

    <!-- Language Pill Badge -->
    <g transform="translate(130, -14)">
      <rect width="90" height="22" rx="11" fill="{p['color']}" fill-opacity="0.25" stroke="{p['color']}" stroke-width="1.5"/>
      <circle cx="15" cy="11" r="4" fill="{p['color']}"/>
      <text x="26" y="15" fill="#ffffff" font-size="11.5" font-weight="800">{p['lang']}</text>
    </g>
  </g>
</svg>'''

    filepath = f"assets/{p['id']}.svg"
    open(filepath, 'w', encoding='utf-8').write(svg_content)
    print(f'Wrote {filepath}')

print('All 4 Project Moon SVG cards created successfully!')
