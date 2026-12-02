import os
import json
import urllib.request

# Create assets directory
os.makedirs('assets', exist_ok=True)

# Fetch user data from GitHub API if possible
username = "Mohamed22-Dev"
stars = 2
commits = 298
repos = 41
prs = 0
issues = 0

try:
    url = f"https://api.github.com/users/{username}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode())
        repos = data.get('public_repos', 41)
except Exception as e:
    print(f"API fetch fallback: {e}")

# 1. Generate assets/github-stats.svg
stats_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="180" viewBox="0 0 400 180" fill="none">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070a1d"/>
      <stop offset="100%" stop-color="#040614"/>
    </linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>

  <!-- Background Card -->
  <rect width="400" height="180" rx="12" fill="url(#bg)" stroke="#1e293b" stroke-width="1.5"/>

  <!-- Title -->
  <text x="20" y="32" fill="#facc15" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="800">El Hairche Mohamed's GitHub Stats</text>

  <!-- Stats List -->
  <g font-family="system-ui, -apple-system, sans-serif" font-size="12.5" font-weight="700">
    <!-- Stars -->
    <text x="20" y="62" fill="#38bdf8">⭐ <tspan fill="#e2e8f0">Total Stars Earned:</tspan></text>
    <text x="210" y="62" fill="#ffffff" text-anchor="end">{stars}</text>

    <!-- Commits -->
    <text x="20" y="86" fill="#38bdf8">🔄 <tspan fill="#e2e8f0">Total Commits (last year):</tspan></text>
    <text x="210" y="86" fill="#ffffff" text-anchor="end">{commits}</text>

    <!-- PRs -->
    <text x="20" y="110" fill="#38bdf8">🔀 <tspan fill="#e2e8f0">Total PRs:</tspan></text>
    <text x="210" y="110" fill="#ffffff" text-anchor="end">{prs}</text>

    <!-- Issues -->
    <text x="20" y="134" fill="#38bdf8">❗ <tspan fill="#e2e8f0">Total Issues:</tspan></text>
    <text x="210" y="134" fill="#ffffff" text-anchor="end">{issues}</text>

    <!-- Contributed Repos -->
    <text x="20" y="158" fill="#38bdf8">📁 <tspan fill="#e2e8f0">Contributed to (last year):</tspan></text>
    <text x="210" y="158" fill="#ffffff" text-anchor="end">{repos}</text>
  </g>

  <!-- Glowing Octocat Ring Graphic -->
  <g transform="translate(310, 100)" filter="url(#glow)">
    <circle r="36" fill="#070a1d" stroke="#facc15" stroke-width="3"/>
    <circle r="30" fill="none" stroke="#38bdf8" stroke-width="1.5" opacity="0.8"/>
    <!-- Octocat Icon -->
    <path d="M0 -18 C-10 -18 -18 -10 -18 0 C-18 8 -13 15 -6 17 C-5 17 -5 17 -5 16 V14 C-10 15 -11 12 -11 12 C-12 10 -13 10 -13 10 C-15 9 -13 9 -13 9 C-11 9 -10 11 -10 11 C-8 14 -5 13 -4 12 C-4 10 -3 9 -3 9 C-7 8 -12 7 -12 0 C-12 -2 -11 -4 -10 -5 C-10 -6 -11 -8 -10 -10 C-10 -10 -8 -10 -4 -7 C-2 -8 2 -8 4 -7 C8 -10 10 -10 10 -10 C11 -8 10 -6 10 -5 C11 -4 12 -2 12 0 C12 7 7 8 3 9 C4 9 4 11 4 13 V16 C4 17 4 17 5 17 C12 15 17 8 17 0 C17 -10 9 -18 0 -18 Z" fill="#ffffff"/>
  </g>
</svg>'''

open('assets/github-stats.svg', 'w', encoding='utf-8').write(stats_svg)
print('Wrote assets/github-stats.svg')

# 2. Generate assets/top-langs.svg
langs_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="350" height="180" viewBox="0 0 350 180" fill="none">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070a1d"/>
      <stop offset="100%" stop-color="#040614"/>
    </linearGradient>
  </defs>

  <!-- Background Card -->
  <rect width="350" height="180" rx="12" fill="url(#bg)" stroke="#1e293b" stroke-width="1.5"/>

  <!-- Title -->
  <text x="20" y="32" fill="#facc15" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="800">Most Used Languages</text>

  <!-- Progress Bar Container -->
  <g transform="translate(20, 50)">
    <!-- Bar Background -->
    <rect width="310" height="12" rx="6" fill="#1e293b"/>
    <!-- Kotlin (80.5%) -->
    <rect width="249" height="12" rx="6" fill="#7c3aed"/>
    <!-- HTML (12.6%) -->
    <rect x="249" width="39" height="12" rx="0" fill="#f97316"/>
    <!-- Python (6.9%) -->
    <rect x="288" width="22" height="12" rx="6" fill="#3b82f6"/>
  </g>

  <!-- Legend Items -->
  <g transform="translate(20, 95)" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700">
    <!-- Kotlin -->
    <g transform="translate(0, 0)">
      <circle cx="6" cy="6" r="5" fill="#7c3aed"/>
      <text x="18" y="10" fill="#ffffff">Kotlin <tspan fill="#a78bfa">80.47%</tspan></text>
    </g>

    <!-- HTML -->
    <g transform="translate(160, 0)">
      <circle cx="6" cy="6" r="5" fill="#f97316"/>
      <text x="18" y="10" fill="#ffffff">HTML <tspan fill="#fdba74">12.59%</tspan></text>
    </g>

    <!-- Python -->
    <g transform="translate(0, 35)">
      <circle cx="6" cy="6" r="5" fill="#3b82f6"/>
      <text x="18" y="10" fill="#ffffff">Python <tspan fill="#93c5fd">6.95%</tspan></text>
    </g>
  </g>
</svg>'''

open('assets/top-langs.svg', 'w', encoding='utf-8').write(langs_svg)
print('Wrote assets/top-langs.svg')
