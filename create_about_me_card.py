import os
from PIL import Image, ImageDraw, ImageFont

# Create directory
os.makedirs('assets', exist_ok=True)

# 1. Create SVG version with exact header.svg colors and clickable mailto link
svg_content = '''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1000" height="570" viewBox="0 0 1000 570" fill="none">
  <defs>
    <!-- Exact matching background gradient from header.svg -->
    <linearGradient id="bg-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070a1d"/>
      <stop offset="50%" stop-color="#0a0e28"/>
      <stop offset="100%" stop-color="#040614"/>
    </linearGradient>

    <!-- Avatar / Card Glow Filter -->
    <filter id="gold-glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="5" result="blur" />
      <feComponentTransfer in="blur" result="glow1">
        <feFuncA type="linear" slope="0.9"/>
      </feComponentTransfer>
      <feMerge>
        <feMergeNode in="glow1"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <!-- Card Container -->
  <rect width="1000" height="570" rx="20" fill="url(#bg-grad)" stroke="#1e293b" stroke-width="1.5"/>

  <!-- Star Field Particles -->
  <g fill="#ffffff">
    <circle cx="50" cy="40" r="1.2" opacity="0.6"/>
    <circle cx="150" cy="90" r="1.6" opacity="0.9"/>
    <circle cx="280" cy="35" r="1.2" opacity="0.7"/>
    <circle cx="420" cy="70" r="2.0" opacity="0.8"/>
    <circle cx="580" cy="45" r="1.5" opacity="0.5"/>
    <circle cx="730" cy="80" r="1.2" opacity="0.7"/>
    <circle cx="880" cy="30" r="1.6" opacity="0.9"/>

    <circle cx="90" cy="180" r="1.3" opacity="0.8"/>
    <circle cx="230" cy="240" r="1.0" opacity="0.4"/>
    <circle cx="390" cy="190" r="1.5" opacity="0.6"/>
    <circle cx="550" cy="260" r="2.2" opacity="0.9"/>
    <circle cx="710" cy="200" r="1.3" opacity="0.7"/>
    <circle cx="860" cy="230" r="1.1" opacity="0.5"/>

    <circle cx="60" cy="340" r="1.5" opacity="0.7"/>
    <circle cx="210" cy="390" r="1.8" opacity="0.9"/>
    <circle cx="350" cy="440" r="1.0" opacity="0.5"/>
    <circle cx="510" cy="370" r="1.6" opacity="0.8"/>
    <circle cx="680" cy="420" r="1.2" opacity="0.6"/>
    <circle cx="840" cy="380" r="1.7" opacity="0.7"/>
    <circle cx="940" cy="460" r="1.3" opacity="0.8"/>

    <!-- Additional Cyan & Amber Accent Stars -->
    <circle cx="120" cy="130" r="1.2" fill="#38bdf8" opacity="0.8"/>
    <circle cx="480" cy="320" r="1.4" fill="#38bdf8" opacity="0.9"/>
    <circle cx="810" cy="140" r="1.2" fill="#fbbf24" opacity="0.8"/>
    <circle cx="910" cy="310" r="1.0" fill="#38bdf8" opacity="0.7"/>
  </g>

  <!-- Section Title -->
  <text x="60" y="65" fill="#facc15" font-family="system-ui, -apple-system, sans-serif" font-size="28" font-weight="900" letter-spacing="1">🚀 About Me</text>

  <!-- Items Content -->
  <g font-family="system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif" font-size="17" font-weight="700">
    <!-- Item 1 -->
    <text x="60" y="118">
      <tspan fill="#ffffff">👨‍💻   Digital Development Student</tspan>
    </text>

    <!-- Item 2 -->
    <text x="60" y="166">
      <tspan fill="#ffffff">📱   Interested in Android App Development</tspan>
    </text>

    <!-- Item 3 -->
    <text x="60" y="214">
      <tspan fill="#ffffff">🌐   Exploring Web Development</tspan>
    </text>

    <!-- Item 4 -->
    <text x="60" y="262">
      <tspan fill="#ffffff">⚡   Working with Kotlin &amp; Jetpack Compose</tspan>
    </text>

    <!-- Item 5 -->
    <text x="60" y="310">
      <tspan fill="#ffffff">🔥   Exploring Firebase, SQL &amp; Backend Technologies</tspan>
    </text>

    <!-- Item 6 -->
    <text x="60" y="358">
      <tspan fill="#ffffff">🚀   Building and developing multiple personal projects</tspan>
    </text>

    <!-- Item 7 -->
    <text x="60" y="406">
      <tspan fill="#ffffff">🧠   Always learning new technologies and improving my skills</tspan>
    </text>

    <!-- Item 8 -->
    <text x="60" y="454">
      <tspan fill="#ffffff">🇲🇦   Based in Morocco</tspan>
    </text>

    <!-- Item 9: Clickable Mailto Link -->
    <a href="mailto:elhaircheemohamed@gmail.com" target="_blank">
      <text x="60" y="502" cursor="pointer">
        <tspan fill="#38bdf8">📩   Contact Me: </tspan><tspan fill="#facc15" text-decoration="underline">"elhaircheemohamed@gmail.com"</tspan>
      </text>
    </a>
  </g>
</svg>'''

open('assets/about-me.svg', 'w', encoding='utf-8').write(svg_content)
print('Successfully wrote assets/about-me.svg')

# 2. Create PNG version using PIL with exact dark background color
width, height = 1000, 570
img = Image.new('RGB', (width, height), color='#070a1d')
draw = ImageDraw.Draw(img)

# Exact dark background lines matching header.svg
for y in range(height):
    r = int(7 + (y / height) * 5)
    g = int(10 + (y / height) * 6)
    b = int(29 - (y / height) * 9)
    draw.line([(0, y), (width, y)], fill=(r, g, b))

# Outer rounded border
draw.rounded_rectangle([2, 2, width-3, height-3], radius=20, outline='#1e293b', width=2)

# Load default font
try:
    font_title = ImageFont.truetype("arial.ttf", 28)
    font_body = ImageFont.truetype("arial.ttf", 17)
except:
    font_title = ImageFont.load_default()
    font_body = ImageFont.load_default()

# Title
draw.text((60, 45), "🚀 About Me", fill='#facc15', font=font_title)

# Content items
items = [
    ("👨‍💻   Digital Development Student", '#ffffff'),
    ("📱   Interested in Android App Development", '#ffffff'),
    ("🌐   Exploring Web Development", '#ffffff'),
    ("⚡   Working with Kotlin & Jetpack Compose", '#ffffff'),
    ("🔥   Exploring Firebase, SQL & Backend Technologies", '#ffffff'),
    ("🚀   Building and developing multiple personal projects", '#ffffff'),
    ("🧠   Always learning new technologies and improving my skills", '#ffffff'),
    ("🇲🇦   Based in Morocco", '#ffffff'),
    ('📩   Contact Me: "elhaircheemohamed@gmail.com"', '#facc15')
]

y_pos = 105
for text, color in items:
    draw.text((60, y_pos), text, fill=color, font=font_body)
    y_pos += 48

img.save('assets/about-me.png')
print('Successfully saved assets/about-me.png')
