import os
from PIL import Image, ImageDraw, ImageFont

# Create assets directory
os.makedirs('assets', exist_ok=True)

# 1. Create SVG version with SVG vector icons inside circles
svg_content = '''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1000" height="380" viewBox="0 0 1000 380" fill="none">
  <defs>
    <!-- Exact matching background gradient from header.svg and about-me.svg -->
    <linearGradient id="bg-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070a1d"/>
      <stop offset="50%" stop-color="#0a0e28"/>
      <stop offset="100%" stop-color="#040614"/>
    </linearGradient>

    <!-- Card Glow Filter -->
    <filter id="glow-cyan" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <!-- Card Container -->
  <rect width="1000" height="380" rx="22" fill="url(#bg-grad)" stroke="#1e293b" stroke-width="1.5"/>

  <!-- Star Field Particles -->
  <g fill="#ffffff">
    <circle cx="50" cy="40" r="1.2" opacity="0.6"/>
    <circle cx="180" cy="80" r="1.6" opacity="0.9"/>
    <circle cx="320" cy="35" r="1.2" opacity="0.7"/>
    <circle cx="480" cy="70" r="2.0" opacity="0.8"/>
    <circle cx="620" cy="45" r="1.5" opacity="0.5"/>
    <circle cx="780" cy="80" r="1.2" opacity="0.7"/>
    <circle cx="920" cy="30" r="1.6" opacity="0.9"/>

    <circle cx="90" cy="180" r="1.3" opacity="0.8"/>
    <circle cx="250" cy="220" r="1.0" opacity="0.4"/>
    <circle cx="410" cy="190" r="1.5" opacity="0.6"/>
    <circle cx="570" cy="240" r="2.2" opacity="0.9"/>
    <circle cx="730" cy="200" r="1.3" opacity="0.7"/>
    <circle cx="890" cy="220" r="1.1" opacity="0.5"/>

    <circle cx="70" cy="310" r="1.5" opacity="0.7"/>
    <circle cx="220" cy="340" r="1.8" opacity="0.9"/>
    <circle cx="380" cy="320" r="1.0" opacity="0.5"/>
    <circle cx="530" cy="350" r="1.6" opacity="0.8"/>
    <circle cx="690" cy="310" r="1.2" opacity="0.6"/>
    <circle cx="850" cy="340" r="1.7" opacity="0.7"/>

    <!-- Accent Stars -->
    <circle cx="140" cy="130" r="1.2" fill="#38bdf8" opacity="0.8"/>
    <circle cx="520" cy="280" r="1.4" fill="#38bdf8" opacity="0.9"/>
    <circle cx="830" cy="140" r="1.2" fill="#fbbf24" opacity="0.8"/>
  </g>

  <!-- Section Title -->
  <g transform="translate(60, 58)">
    <!-- Brain Icon -->
    <path d="M-15 -5 Q-20 -15 -10 -20 Q0 -25 5 -15 Q15 -25 25 -15 Q30 -5 20 5 Q10 15 -5 10 Z" fill="none" opacity="0"/>
    <text fill="#facc15" font-family="system-ui, -apple-system, sans-serif" font-size="28" font-weight="900" letter-spacing="1">🧠 Soft Skills</text>
  </g>

  <!-- Skill Grid Cards (3 columns x 2 rows) -->
  <g font-family="system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="16" font-weight="800">

    <!-- Row 1, Col 1: Problem Solving (Puzzle Icon) -->
    <g transform="translate(60, 95)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#38bdf8" stroke-width="2" opacity="0.9"/>
      <circle cx="45" cy="50" r="22" fill="#38bdf8" fill-opacity="0.15"/>
      <!-- Puzzle Piece Path -->
      <path d="M37 40 H45 V43 A4 4 0 0 0 53 43 V40 H53 V48 H50 A4 4 0 0 0 50 56 H53 V60 H45 V57 A4 4 0 0 0 37 57 V60 H37 V52 H40 A4 4 0 0 0 40 44 H37 Z" fill="#38bdf8"/>
      <text x="82" y="45" fill="#ffffff" font-size="16">Problem Solving</text>
      <text x="82" y="68" fill="#38bdf8" font-size="12" font-weight="600">Analytical &amp; Logical</text>
    </g>

    <!-- Row 1, Col 2: Teamwork (People/Handshake Icon) -->
    <g transform="translate(365, 95)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#22c55e" stroke-width="2" opacity="0.9"/>
      <circle cx="45" cy="50" r="22" fill="#22c55e" fill-opacity="0.15"/>
      <!-- Teamwork Icon Path -->
      <circle cx="40" cy="44" r="4" fill="#22c55e"/>
      <circle cx="50" cy="44" r="4" fill="#22c55e"/>
      <path d="M33 58 C33 51 47 51 47 58 M43 58 C43 51 57 51 57 58" fill="none" stroke="#22c55e" stroke-width="2.5" stroke-linecap="round"/>
      <text x="82" y="45" fill="#ffffff" font-size="16">Teamwork</text>
      <text x="82" y="68" fill="#22c55e" font-size="12" font-weight="600">Collaborative &amp; Supportive</text>
    </g>

    <!-- Row 1, Col 3: Communication (Speech Bubble Icon) -->
    <g transform="translate(670, 95)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#60a5fa" stroke-width="2" opacity="0.9"/>
      <circle cx="45" cy="50" r="22" fill="#60a5fa" fill-opacity="0.15"/>
      <!-- Speech Bubble Icon Path -->
      <path d="M33 42 H57 V56 H43 L37 60 V56 H33 Z" fill="none" stroke="#60a5fa" stroke-width="2.5" stroke-linejoin="round"/>
      <circle cx="40" cy="49" r="1.5" fill="#60a5fa"/>
      <circle cx="45" cy="49" r="1.5" fill="#60a5fa"/>
      <circle cx="50" cy="49" r="1.5" fill="#60a5fa"/>
      <text x="82" y="45" fill="#ffffff" font-size="16">Communication</text>
      <text x="82" y="68" fill="#60a5fa" font-size="12" font-weight="600">Clear &amp; Expressive</text>
    </g>

    <!-- Row 2, Col 1: Creativity (Palette/Brush Icon) -->
    <g transform="translate(60, 225)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#f472b6" stroke-width="2" opacity="0.9"/>
      <circle cx="45" cy="50" r="22" fill="#f472b6" fill-opacity="0.15"/>
      <!-- Palette Icon Path -->
      <path d="M45 38 C37 38 32 44 32 50 C32 56 37 62 45 62 C48 62 50 60 50 57 C50 55 49 54 50 53 C51 52 53 52 55 52 C58 52 60 48 57 42 C54 39 50 38 45 38 Z" fill="none" stroke="#f472b6" stroke-width="2.2"/>
      <circle cx="39" cy="45" r="1.5" fill="#f472b6"/>
      <circle cx="46" cy="43" r="1.5" fill="#f472b6"/>
      <circle cx="52" cy="47" r="1.5" fill="#f472b6"/>
      <text x="82" y="45" fill="#ffffff" font-size="16">Creativity</text>
      <text x="82" y="68" fill="#f472b6" font-size="12" font-weight="600">Innovative &amp; Unique</text>
    </g>

    <!-- Row 2, Col 2: Time Management (Hourglass/Clock Icon) -->
    <g transform="translate(365, 225)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#facc15" stroke-width="2" opacity="0.9"/>
      <circle cx="45" cy="50" r="22" fill="#facc15" fill-opacity="0.15"/>
      <!-- Hourglass / Clock Icon Path -->
      <circle cx="45" cy="50" r="11" fill="none" stroke="#facc15" stroke-width="2.5"/>
      <path d="M45 44 V50 L49 53" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round"/>
      <text x="82" y="45" fill="#ffffff" font-size="16">Time Management</text>
      <text x="82" y="68" fill="#facc15" font-size="12" font-weight="600">Punctual &amp; Organized</text>
    </g>

    <!-- Row 2, Col 3: Adaptability (Rocket Icon) -->
    <g transform="translate(670, 225)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#a78bfa" stroke-width="2" opacity="0.9"/>
      <circle cx="45" cy="50" r="22" fill="#a78bfa" fill-opacity="0.15"/>
      <!-- Rocket Icon Path -->
      <path d="M45 37 C51 37 54 42 54 48 C54 53 50 58 45 61 C40 58 36 53 36 48 C36 42 39 37 45 37 Z" fill="none" stroke="#a78bfa" stroke-width="2.2"/>
      <circle cx="45" cy="46" r="2" fill="#a78bfa"/>
      <path d="M40 57 L36 62 M50 57 L54 62" stroke="#a78bfa" stroke-width="2" stroke-linecap="round"/>
      <text x="82" y="45" fill="#ffffff" font-size="16">Adaptability</text>
      <text x="82" y="68" fill="#a78bfa" font-size="12" font-weight="600">Flexible &amp; Fast Learner</text>
    </g>
  </g>
</svg>'''

open('assets/soft-skills.svg', 'w', encoding='utf-8').write(svg_content)
print('Successfully wrote assets/soft-skills.svg with vector icons')

# 2. Create PNG version using PIL
width, height = 1000, 380
img = Image.new('RGB', (width, height), color='#070a1d')
draw = ImageDraw.Draw(img)

# Exact dark background lines matching header.svg
for y in range(height):
    r = int(7 + (y / height) * 5)
    g = int(10 + (y / height) * 6)
    b = int(29 - (y / height) * 9)
    draw.line([(0, y), (width, y)], fill=(r, g, b))

# Outer rounded border
draw.rounded_rectangle([2, 2, width-3, height-3], radius=22, outline='#1e293b', width=2)

# Load fonts
try:
    font_title = ImageFont.truetype("arial.ttf", 28)
    font_bold = ImageFont.truetype("arial.ttf", 16)
    font_sub = ImageFont.truetype("arial.ttf", 12)
except:
    font_title = ImageFont.load_default()
    font_bold = ImageFont.load_default()
    font_sub = ImageFont.load_default()

# Title
draw.text((60, 38), "🧠 Soft Skills", fill='#facc15', font=font_title)

# Grid cards data
cards = [
    (60, 95, "Problem Solving", "Analytical & Logical", '#38bdf8'),
    (365, 95, "Teamwork", "Collaborative & Supportive", '#22c55e'),
    (670, 95, "Communication", "Clear & Expressive", '#60a5fa'),
    (60, 225, "Creativity", "Innovative & Unique", '#f472b6'),
    (365, 225, "Time Management", "Punctual & Organized", '#facc15'),
    (670, 225, "Adaptability", "Flexible & Fast Learner", '#a78bfa')
]

for x, y, title, sub, stroke in cards:
    draw.rounded_rectangle([x, y, x+270, y+100], radius=16, fill='#0b132b', outline=stroke, width=2)
    draw.ellipse([x+20, y+28, x+64, y+72], fill='#070a1d', outline=stroke, width=2)
    draw.text((x+82, y+28), title, fill='#ffffff', font=font_bold)
    draw.text((x+82, y+52), sub, fill=stroke, font=font_sub)

img.save('assets/soft-skills.png')
print('Successfully saved assets/soft-skills.png')
