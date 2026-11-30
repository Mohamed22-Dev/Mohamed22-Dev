import os
from PIL import Image, ImageDraw, ImageFont

# Create directory
os.makedirs('assets', exist_ok=True)

# 1. Create SVG version
svg_content = '''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="570" viewBox="0 0 1000 570" fill="none">
  <defs>
    <radialGradient id="bg" cx="50%" cy="50%" r="75%">
      <stop offset="0%" stop-color="#1e1b4b"/>
      <stop offset="60%" stop-color="#090d24"/>
      <stop offset="100%" stop-color="#040614"/>
    </radialGradient>

    <filter id="card-glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="6" result="blur" />
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <!-- Background Card -->
  <rect width="1000" height="570" rx="24" fill="url(#bg)" stroke="#38bdf8" stroke-width="2" filter="url(#card-glow)"/>
  <rect x="3" y="3" width="994" height="564" rx="22" fill="none" stroke="#a78bfa" stroke-width="1.5" opacity="0.6"/>

  <!-- Star Field Particles -->
  <g fill="#ffffff">
    <circle cx="50" cy="40" r="1.2" opacity="0.7"/>
    <circle cx="150" cy="90" r="1.8" opacity="0.9"/>
    <circle cx="280" cy="35" r="1.5" opacity="0.6"/>
    <circle cx="420" cy="70" r="2.0" opacity="0.8"/>
    <circle cx="580" cy="45" r="1.2" opacity="0.5"/>
    <circle cx="730" cy="80" r="1.6" opacity="0.9"/>
    <circle cx="880" cy="30" r="1.4" opacity="0.7"/>

    <circle cx="90" cy="180" r="1.5" opacity="0.5"/>
    <circle cx="230" cy="240" r="1.2" opacity="0.8"/>
    <circle cx="390" cy="190" r="1.8" opacity="0.6"/>
    <circle cx="550" cy="260" r="1.4" opacity="0.7"/>
    <circle cx="710" cy="200" r="2.0" opacity="0.9"/>
    <circle cx="860" cy="230" r="1.2" opacity="0.5"/>

    <circle cx="60" cy="340" r="1.8" opacity="0.8"/>
    <circle cx="210" cy="390" r="1.2" opacity="0.6"/>
    <circle cx="350" cy="440" r="1.6" opacity="0.7"/>
    <circle cx="510" cy="370" r="2.0" opacity="0.9"/>
    <circle cx="680" cy="420" r="1.3" opacity="0.5"/>
    <circle cx="840" cy="380" r="1.7" opacity="0.8"/>
    <circle cx="940" cy="460" r="1.5" opacity="0.6"/>

    <!-- Accent Cyan Stars -->
    <circle cx="120" cy="130" r="1.5" fill="#38bdf8" opacity="0.9"/>
    <circle cx="480" cy="320" r="1.8" fill="#38bdf8" opacity="0.8"/>
    <circle cx="810" cy="140" r="1.6" fill="#a78bfa" opacity="0.9"/>
    <circle cx="910" cy="310" r="1.4" fill="#38bdf8" opacity="0.7"/>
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

    <!-- Item 9 -->
    <text x="60" y="502">
      <tspan fill="#38bdf8">📩   Contact Me: </tspan><tspan fill="#facc15">"elhaircheemohamed@gmail.com"</tspan>
    </text>
  </g>
</svg>'''

open('assets/about-me.svg', 'w', encoding='utf-8').write(svg_content)
print('Successfully wrote assets/about-me.svg')

# 2. Create PNG version using PIL
width, height = 1000, 570
img = Image.new('RGB', (width, height), color='#040614')
draw = ImageDraw.Draw(img)

# Simple dark space background with gradient-like rectangles
for y in range(height):
    r = int(15 + (height - y) * 0.02)
    g = int(20 + (height - y) * 0.02)
    b = int(45 + (height - y) * 0.03)
    draw.line([(0, y), (width, y)], fill=(r, g, b))

# Outer rounded border
draw.rounded_rectangle([2, 2, width-3, height-3], radius=24, outline='#38bdf8', width=3)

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
    "👨‍💻   Digital Development Student",
    "📱   Interested in Android App Development",
    "🌐   Exploring Web Development",
    "⚡   Working with Kotlin & Jetpack Compose",
    "🔥   Exploring Firebase, SQL & Backend Technologies",
    "🚀   Building and developing multiple personal projects",
    "🧠   Always learning new technologies and improving my skills",
    "🇲🇦   Based in Morocco",
    '📩   Contact Me: "elhaircheemohamed@gmail.com"'
]

y_pos = 105
for item in items:
    draw.text((60, y_pos), item, fill='#ffffff', font=font_body)
    y_pos += 48

img.save('assets/about-me.png')
print('Successfully saved assets/about-me.png')
