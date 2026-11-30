import os
from PIL import Image, ImageDraw, ImageFont

# Create assets directory
os.makedirs('assets', exist_ok=True)

# 1. Create SVG version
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
  <text x="60" y="58" fill="#facc15" font-family="system-ui, -apple-system, sans-serif" font-size="28" font-weight="900" letter-spacing="1">🧠 Soft Skills</text>

  <!-- Skill Grid Cards (3 columns x 2 rows) -->
  <g font-family="system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="16" font-weight="800">
    <!-- Row 1, Col 1: Problem Solving -->
    <g transform="translate(60, 95)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#38bdf8" stroke-width="2" opacity="0.9"/>
      <circle cx="35" cy="50" r="20" fill="#38bdf8" fill-opacity="0.15"/>
      <text x="35" y="56" font-size="20" text-anchor="middle">🧩</text>
      <text x="70" y="45" fill="#ffffff" font-size="16">Problem Solving</text>
      <text x="70" y="68" fill="#38bdf8" font-size="12" font-weight="600">Analytical &amp; Logical</text>
    </g>

    <!-- Row 1, Col 2: Teamwork -->
    <g transform="translate(365, 95)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#22c55e" stroke-width="2" opacity="0.9"/>
      <circle cx="35" cy="50" r="20" fill="#22c55e" fill-opacity="0.15"/>
      <text x="35" y="56" font-size="20" text-anchor="middle">🤝</text>
      <text x="70" y="45" fill="#ffffff" font-size="16">Teamwork</text>
      <text x="70" y="68" fill="#22c55e" font-size="12" font-weight="600">Collaborative &amp; Supportive</text>
    </g>

    <!-- Row 1, Col 3: Communication -->
    <g transform="translate(670, 95)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#60a5fa" stroke-width="2" opacity="0.9"/>
      <circle cx="35" cy="50" r="20" fill="#60a5fa" fill-opacity="0.15"/>
      <text x="35" y="56" font-size="20" text-anchor="middle">💬</text>
      <text x="70" y="45" fill="#ffffff" font-size="16">Communication</text>
      <text x="70" y="68" fill="#60a5fa" font-size="12" font-weight="600">Clear &amp; Expressive</text>
    </g>

    <!-- Row 2, Col 1: Creativity -->
    <g transform="translate(60, 225)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#f472b6" stroke-width="2" opacity="0.9"/>
      <circle cx="35" cy="50" r="20" fill="#f472b6" fill-opacity="0.15"/>
      <text x="35" y="56" font-size="20" text-anchor="middle">🎨</text>
      <text x="70" y="45" fill="#ffffff" font-size="16">Creativity</text>
      <text x="70" y="68" fill="#f472b6" font-size="12" font-weight="600">Innovative &amp; Unique</text>
    </g>

    <!-- Row 2, Col 2: Time Management -->
    <g transform="translate(365, 225)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#facc15" stroke-width="2" opacity="0.9"/>
      <circle cx="35" cy="50" r="20" fill="#facc15" fill-opacity="0.15"/>
      <text x="35" y="56" font-size="20" text-anchor="middle">⏳</text>
      <text x="70" y="45" fill="#ffffff" font-size="16">Time Management</text>
      <text x="70" y="68" fill="#facc15" font-size="12" font-weight="600">Punctual &amp; Organized</text>
    </g>

    <!-- Row 2, Col 3: Adaptability -->
    <g transform="translate(670, 225)">
      <rect width="270" height="100" rx="16" fill="#0b132b" stroke="#a78bfa" stroke-width="2" opacity="0.9"/>
      <circle cx="35" cy="50" r="20" fill="#a78bfa" fill-opacity="0.15"/>
      <text x="35" y="56" font-size="20" text-anchor="middle">🚀</text>
      <text x="70" y="45" fill="#ffffff" font-size="16">Adaptability</text>
      <text x="70" y="68" fill="#a78bfa" font-size="12" font-weight="600">Flexible &amp; Fast Learner</text>
    </g>
  </g>
</svg>'''

open('assets/soft-skills.svg', 'w', encoding='utf-8').write(svg_content)
print('Successfully wrote assets/soft-skills.svg')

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

# Grid cards data: (x, y, emoji, title, sub, stroke_color)
cards = [
    (60, 95, "🧩", "Problem Solving", "Analytical & Logical", '#38bdf8'),
    (365, 95, "🤝", "Teamwork", "Collaborative & Supportive", '#22c55e'),
    (670, 95, "💬", "Communication", "Clear & Expressive", '#60a5fa'),
    (60, 225, "🎨", "Creativity", "Innovative & Unique", '#f472b6'),
    (365, 225, "⏳", "Time Management", "Punctual & Organized", '#facc15'),
    (670, 225, "🚀", "Adaptability", "Flexible & Fast Learner", '#a78bfa')
]

for x, y, emoji, title, sub, stroke in cards:
    draw.rounded_rectangle([x, y, x+270, y+100], radius=16, fill='#0b132b', outline=stroke, width=2)
    draw.text((x+20, y+35), emoji, fill='#ffffff', font=font_title)
    draw.text((x+65, y+28), title, fill='#ffffff', font=font_bold)
    draw.text((x+65, y+52), sub, fill=stroke, font=font_sub)

img.save('assets/soft-skills.png')
print('Successfully saved assets/soft-skills.png')
