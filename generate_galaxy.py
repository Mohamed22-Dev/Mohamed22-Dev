import base64

b64 = base64.b64encode(open('image/mohamed.jpg', 'rb').read()).decode()

svg_content = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1400" height="1050" viewBox="0 0 1400 1050" role="img" aria-labelledby="title desc">
  <title id="title">Mohamed22-Dev Tech Universe</title>
  <desc id="desc">Futuristic interactive solar system scene with central developer avatar and perfectly circular orbiting technology planets.</desc>
  <defs>
    <radialGradient id="bg"><stop offset="0" stop-color="#0f172a"/><stop offset=".5" stop-color="#070b19"/><stop offset="1" stop-color="#02040a"/></radialGradient>
    <radialGradient id="core"><stop offset="0" stop-color="#38bdf8" stop-opacity=".55"/><stop offset="1" stop-color="#1e1b4b" stop-opacity="0"/></radialGradient>
    <linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#38bdf8"/><stop offset=".5" stop-color="#a78bfa"/><stop offset="1" stop-color="#f43f5e"/></linearGradient>
    <filter id="glow"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <clipPath id="avatarClip"><circle cx="700" cy="570" r="100"/></clipPath>
  </defs>

  <style>
    @keyframes orbit1 {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes orbit2 {{
      from {{ transform: rotate(360deg); }}
      to {{ transform: rotate(0deg); }}
    }}
    @keyframes orbit3 {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    .orbit-group-1 {{
      transform-origin: 700px 570px;
      animation: orbit1 35s linear infinite;
    }}
    .orbit-group-2 {{
      transform-origin: 700px 570px;
      animation: orbit2 50s linear infinite;
    }}
    .orbit-group-3 {{
      transform-origin: 700px 570px;
      animation: orbit3 65s linear infinite;
    }}
    .planet-node:hover {{
      transform: scale(1.18);
      cursor: pointer;
    }}
  </style>

  <rect width="1400" height="1050" rx="35" fill="url(#bg)" stroke="#1e293b" stroke-width="2.5"/>

  <!-- Background Twinkling Stars -->
  <g fill="#fff" opacity=".85">
    <circle cx="120" cy="90" r="1.5"/><circle cx="250" cy="180" r="1.2"/><circle cx="400" cy="80" r="1.8"/><circle cx="600" cy="120" r="1.2"/><circle cx="850" cy="100" r="1.5"/><circle cx="1050" cy="140" r="1.2"/><circle cx="1220" cy="95" r="1.8"/><circle cx="1320" cy="220" r="1.2"/><circle cx="1300" cy="500" r="1.5"/><circle cx="1350" cy="780" r="1.8"/><circle cx="1100" cy="950" r="1.2"/><circle cx="900" cy="920" r="1.5"/><circle cx="650" cy="990" r="1.2"/><circle cx="350" cy="950" r="1.8"/><circle cx="140" cy="820" r="1.2"/><circle cx="80" cy="600" r="1.5"/><circle cx="180" cy="420" r="1.2"/><circle cx="1150" cy="350" r="1.5"/><circle cx="950" cy="800" r="1.2"/><circle cx="450" cy="850" r="1.5"/>
  </g>

  <!-- Title Header inside SVG (Safely at top y=40 & y=68, well above the orbits at y=160) -->
  <text x="700" y="42" fill="#facc15" font-family="system-ui, -apple-system, sans-serif" font-size="26" font-weight="900" letter-spacing="7" text-anchor="middle">MY TECH UNIVERSE</text>
  <text x="700" y="68" fill="#94a3b8" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-style="italic" letter-spacing="1" text-anchor="middle">"Exploring the technologies that power my creativity."</text>

  <!-- Perfect Concentric Circular Orbit Paths ("الخيوط") centered at (700, 570) -->
  <circle cx="700" cy="570" r="210" fill="none" stroke="#38bdf8" stroke-opacity=".4" stroke-width="2" stroke-dasharray="8 8"/>
  <circle cx="700" cy="570" r="310" fill="none" stroke="#a78bfa" stroke-opacity=".35" stroke-width="2" stroke-dasharray="6 6"/>
  <circle cx="700" cy="570" r="410" fill="none" stroke="#f43f5e" stroke-opacity=".4" stroke-width="2"/>

  <!-- Central Avatar Core with Larger Base64 Embedded Photo at (700, 570) -->
  <circle cx="700" cy="570" r="190" fill="url(#core)"/>
  <circle cx="700" cy="570" r="102" fill="#070b19" stroke="url(#ring)" stroke-width="4" filter="url(#glow)"/>
  <image href="data:image/jpeg;base64,{b64}" xlink:href="data:image/jpeg;base64,{b64}" x="600" y="470" width="200" height="200" preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>
  <circle cx="700" cy="570" r="92" fill="none" stroke="#facc15" stroke-opacity=".95" stroke-width="3"/>
  <text x="700" y="700" fill="#e2e8f0" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="800" letter-spacing="1.5" text-anchor="middle">MOHAMED EL HAIRCHE</text>

  <!-- Orbiting Ring 1 (Radius = 210, Center = 700, 570) -->
  <g class="orbit-group-1" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" text-anchor="middle" filter="url(#glow)">
    <!-- Kotlin (910, 570) -->
    <g class="planet-node" transform="translate(910, 570)">
      <circle r="27" fill="#7c3aed" stroke="#c084fc" stroke-width="2.5"/>
      <path d="M-10 -12 L6 -12 L-10 4 Z" fill="#ffffff"/>
      <path d="M-10 12 L6 12 L-10 -4 Z" fill="#ffffff"/>
      <text y="44" fill="#ddd6fe" font-size="11" font-weight="700">Kotlin</text>
    </g>
    <!-- Compose (700, 780) -->
    <g class="planet-node" transform="translate(700, 780)">
      <circle r="27" fill="#1d4ed8" stroke="#60a5fa" stroke-width="2.5"/>
      <path d="M-8 -8 Q0 -14 8 -8 Q14 0 8 8 Q0 14 -8 8 Q-14 0 -8 -8" fill="none" stroke="#ffffff" stroke-width="3"/>
      <text y="44" fill="#bfdbfe" font-size="11" font-weight="700">Compose</text>
    </g>
    <!-- Git (490, 570) -->
    <g class="planet-node" transform="translate(490, 570)">
      <circle r="26" fill="#c2410c" stroke="#fb923c" stroke-width="2.5"/>
      <path d="M-6 -10 L-6 10 M-6 0 L6 -10 M-6 2 L6 10" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>
      <text y="43" fill="#fed7aa" font-size="11" font-weight="700">Git</text>
    </g>
    <!-- Android Studio (700, 360) -->
    <g class="planet-node" transform="translate(700, 360)">
      <circle r="27" fill="#15803d" stroke="#4ade80" stroke-width="2.5"/>
      <path d="M-8 -6 L-12 -14 M8 -6 L12 -14 M-10 0 L10 0" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round"/>
      <circle cx="-4" cy="-2" r="1.5" fill="#ffffff"/><circle cx="4" cy="-2" r="1.5" fill="#ffffff"/>
      <text y="44" fill="#bbf7d0" font-size="11" font-weight="700">Android St.</text>
    </g>
  </g>

  <!-- Orbiting Ring 2 (Radius = 310, Center = 700, 570) -->
  <g class="orbit-group-2" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" text-anchor="middle" filter="url(#glow)">
    <!-- XML (968, 725) -->
    <g class="planet-node" transform="translate(968, 725)">
      <circle r="27" fill="#b91c1c" stroke="#f87171" stroke-width="2.5"/>
      <text y="5" fill="white" font-size="11" font-weight="900">&lt;/&gt;</text>
      <text y="44" fill="#fecaca" font-size="11" font-weight="700">XML</text>
    </g>
    <!-- Java (700, 880) -->
    <g class="planet-node" transform="translate(700, 880)">
      <circle r="27" fill="#c2410c" stroke="#fb923c" stroke-width="2.5"/>
      <path d="M-6 -6 Q0 -12 6 -6 Q8 4 0 10 Q-8 4 -6 -6" fill="none" stroke="#ffffff" stroke-width="2.5"/>
      <text y="44" fill="#ffedd5" font-size="11" font-weight="700">Java</text>
    </g>
    <!-- HTML5 (431, 725) -->
    <g class="planet-node" transform="translate(431, 725)">
      <circle r="26" fill="#c2410c" stroke="#fdba74" stroke-width="2.5"/>
      <text y="5" fill="white" font-size="11" font-weight="900">HTML</text>
      <text y="43" fill="#fed7aa" font-size="11" font-weight="700">HTML5</text>
    </g>
    <!-- CSS3 (431, 415) -->
    <g class="planet-node" transform="translate(431, 415)">
      <circle r="26" fill="#1d4ed8" stroke="#93c5fd" stroke-width="2.5"/>
      <text y="5" fill="white" font-size="11" font-weight="900">CSS</text>
      <text y="43" fill="#bfdbfe" font-size="11" font-weight="700">CSS3</text>
    </g>
    <!-- JavaScript (700, 260) -->
    <g class="planet-node" transform="translate(700, 260)">
      <circle r="27" fill="#a16207" stroke="#fde047" stroke-width="2.5"/>
      <text y="5" fill="white" font-size="12" font-weight="900">JS</text>
      <text y="44" fill="#fef08a" font-size="11" font-weight="700">JavaScript</text>
    </g>
    <!-- Bootstrap (968, 415) -->
    <g class="planet-node" transform="translate(968, 415)">
      <circle r="26" fill="#6b21a8" stroke="#d8b4fe" stroke-width="2.5"/>
      <text y="5" fill="white" font-size="12" font-weight="900">BS</text>
      <text y="43" fill="#e9d5ff" font-size="11" font-weight="700">Bootstrap</text>
    </g>
  </g>

  <!-- Orbiting Ring 3 (Radius = 410, Center = 700, 570) -->
  <g class="orbit-group-3" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" text-anchor="middle" filter="url(#glow)">
    <!-- PHP (1110, 570) -->
    <g class="planet-node" transform="translate(1110, 570)">
      <circle r="26" fill="#334155" stroke="#94a3b8" stroke-width="2.5"/>
      <text y="5" fill="white" font-size="12" font-weight="900">PHP</text>
      <text y="43" fill="#cbd5e1" font-size="11" font-weight="700">PHP</text>
    </g>
    <!-- Firebase (973, 884) -->
    <g class="planet-node" transform="translate(973, 884)">
      <circle r="27" fill="#b45309" stroke="#fcd34d" stroke-width="2.5"/>
      <path d="M-6 8 L0 -10 L6 8 Z" fill="#ffffff"/>
      <text y="44" fill="#fde68a" font-size="11" font-weight="700">Firebase</text>
    </g>
    <!-- SQL (628, 980) -->
    <g class="planet-node" transform="translate(628, 980)">
      <circle r="26" fill="#0e7490" stroke="#67e8f9" stroke-width="2.5"/>
      <ellipse cx="0" cy="-4" rx="8" ry="4" fill="none" stroke="#ffffff" stroke-width="2"/>
      <path d="M-8 -4 L-8 4 Q0 8 8 4 L8 -4" fill="none" stroke="#ffffff" stroke-width="2"/>
      <text y="43" fill="#cffafe" font-size="11" font-weight="700">SQL</text>
    </g>
    <!-- MySQL (355, 875) -->
    <g class="planet-node" transform="translate(355, 875)">
      <circle r="27" fill="#155e75" stroke="#22d3ee" stroke-width="2.5"/>
      <text y="5" fill="white" font-size="10" font-weight="900">MySQL</text>
      <text y="44" fill="#a5f3fc" font-size="11" font-weight="700">MySQL</text>
    </g>
    <!-- GitHub (315, 710) -->
    <g class="planet-node" transform="translate(315, 710)">
      <circle r="27" fill="#1e293b" stroke="#ffffff" stroke-width="2.5"/>
      <circle cx="0" cy="-2" r="8" fill="none" stroke="#ffffff" stroke-width="2.5"/>
      <text y="44" fill="#e2e8f0" font-size="11" font-weight="700">GitHub</text>
    </g>
    <!-- Arduino (495, 925) -->
    <g class="planet-node" transform="translate(495, 925)">
      <circle r="26" fill="#0f766e" stroke="#5eead4" stroke-width="2.5"/>
      <circle cx="0" cy="0" r="9" fill="none" stroke="#ffffff" stroke-width="2"/>
      <text y="43" fill="#99f6e4" font-size="11" font-weight="700">Arduino</text>
    </g>
    <!-- Discord (700, 980) -->
    <g class="planet-node" transform="translate(700, 980)">
      <circle r="26" fill="#5865F2" stroke="#a5b4fc" stroke-width="2.5"/>
      <text y="5" fill="white" font-size="11" font-weight="900">Disc</text>
      <text y="43" fill="#e0e7ff" font-size="11" font-weight="700">Discord</text>
    </g>
    <!-- C (1013, 833) -> C instead of C++ -->
    <g class="planet-node" transform="translate(1013, 833)">
      <circle r="27" fill="#0284c7" stroke="#7dd3fc" stroke-width="2.5"/>
      <text y="5" fill="white" font-size="14" font-weight="900">C</text>
      <text y="44" fill="#bae6fd" font-size="11" font-weight="700">C</text>
    </g>
    <!-- OOP (1104, 641) -->
    <g class="planet-node" transform="translate(1104, 641)">
      <circle r="26" fill="#be185d" stroke="#f472b6" stroke-width="2.5"/>
      <rect x="-6" y="-6" width="12" height="12" fill="none" stroke="#ffffff" stroke-width="2"/>
      <text y="43" fill="#fbcfe8" font-size="11" font-weight="700">OOP</text>
    </g>
  </g>
</svg>'''

open('developer-galaxy.svg', 'w', encoding='utf-8').write(svg_content)
print('Successfully generated developer-galaxy.svg with C, Discord, larger avatar, and title spacing')
