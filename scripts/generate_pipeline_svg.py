"""Generate self-contained animated SVG hero visuals for davidsr21/davidsr21.

Outputs:
  - assets/emc-pipeline-dark.svg
  - assets/emc-pipeline-light.svg

Pipeline depicted: Python -> EM Simulation (3 m SAC) -> EMC / SI-PI / RF Results.
Uses pure CSS @keyframes (zero JS, GitHub-safe, < 30 KB, XML-validated).
"""

import math
import os
import xml.etree.ElementTree as ET

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(REPO_ROOT, "assets")
os.makedirs(OUT_DIR, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "card": "#131922",
        "inset": "#0f141c",
        "border": "#263041",
        "divider": "#1e2736",
        "text_primary": "#e6edf3",
        "text_secondary": "#8b949e",
        "text_muted": "#6e7681",
        "accent": "#38bdf8",
        "accent_soft": "#172a3d",
        "accent_border": "#264d6d",
        "code_kw": "#79c0ff",
        "code_fn": "#d2a8ff",
        "code_txt": "#c9d1d9",
        "code_cm": "#6e7681",
        "code_hl": "#1b2838",
        "absorber": "#1f2937",
        "absorber_stroke": "#334155",
        "floor": "#18212d",
        "floor_line": "#475569",
        "eut_fill": "#142438",
        "antenna": "#cbd5e1",
        "limit": "#f87171",
        "pass_bg": "#0d2818",
        "pass_border": "#238636",
        "pass_text": "#3fb950",
        "si_color": "#60a5fa",
        "rf_color": "#a78bfa",
        "track": "#2d3a4d",
        "pill_bg": "#16202e",
        "pill_text": "#7dd3fc",
        "grid_line": "#1d2633",
        "bar_bg": "#1c2533",
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "inset": "#ffffff",
        "border": "#d0d7de",
        "divider": "#e5e9f0",
        "text_primary": "#1f2328",
        "text_secondary": "#57606a",
        "text_muted": "#6e7781",
        "accent": "#0284c7",
        "accent_soft": "#e0f2fe",
        "accent_border": "#bae6fd",
        "code_kw": "#0550ae",
        "code_fn": "#6639ba",
        "code_txt": "#24292f",
        "code_cm": "#6e7781",
        "code_hl": "#e8f3fc",
        "absorber": "#e2e8f0",
        "absorber_stroke": "#cbd5e1",
        "floor": "#e8edf3",
        "floor_line": "#94a3b8",
        "eut_fill": "#e0f2fe",
        "antenna": "#334155",
        "limit": "#dc2626",
        "pass_bg": "#dafbe1",
        "pass_border": "#2da44e",
        "pass_text": "#1a7f37",
        "si_color": "#2563eb",
        "rf_color": "#7c3aed",
        "track": "#cbd5e1",
        "pill_bg": "#e0f2fe",
        "pill_text": "#0369a1",
        "grid_line": "#e6ebf1",
        "bar_bg": "#e2e8f0",
    },
}


def build_chamber_elements(t: dict, mode: str) -> str:
    # Inset chamber: x=294..534 (w=240), y=98..214 (h=116), floor at y=198
    cx, cy, cw, ch = 294, 98, 240, 116
    floor_y = 198
    cones = []

    top_n = 14
    tw = (cw - 20) / top_n
    th = 10
    for i in range(top_n):
        x0 = cx + 10 + i * tw
        xm = x0 + tw / 2
        x1 = x0 + tw
        cones.append(
            f'<polygon points="{x0:.1f},{cy} {xm:.1f},{cy+th} {x1:.1f},{cy}" fill="{t["absorber"]}" stroke="{t["absorber_stroke"]}" stroke-width="0.5"/>'
        )

    side_n = 6
    sh = (floor_y - (cy + th)) / side_n
    sw = 9
    for i in range(side_n):
        y0 = cy + th + i * sh
        ym = y0 + sh / 2
        y1 = y0 + sh
        cones.append(
            f'<polygon points="{cx},{y0:.1f} {cx+sw},{ym:.1f} {cx},{y1:.1f}" fill="{t["absorber"]}" stroke="{t["absorber_stroke"]}" stroke-width="0.5"/>'
        )
        rx = cx + cw
        cones.append(
            f'<polygon points="{rx},{y0:.1f} {rx-sw},{ym:.1f} {rx},{y1:.1f}" fill="{t["absorber"]}" stroke="{t["absorber_stroke"]}" stroke-width="0.5"/>'
        )

    # 4 staggered pulsing EM wave arcs propagating EUT -> antenna
    wcx, wcy = 368, 166
    arcs = []
    for idx, r in enumerate([22, 42, 62, 82]):
        a1, a2 = math.radians(-26), math.radians(26)
        x1 = wcx + r * math.cos(a1)
        y1 = wcy + r * math.sin(a1)
        x2 = wcx + r * math.cos(a2)
        y2 = wcy + r * math.sin(a2)
        arcs.append(
            f'<path class="wave w{idx+1}" d="M {x1:.1f},{y1:.1f} A {r},{r} 0 0,1 {x2:.1f},{y2:.1f}" fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-linecap="round"/>'
        )

    # Log-periodic receiving antenna at mast x=492
    mx, by = 492, 166
    ant = [
        f'<line x1="{mx}" y1="{floor_y}" x2="{mx}" y2="128" stroke="{t["antenna"]}" stroke-width="1.8" stroke-linecap="round"/>',
        f'<rect x="{mx-6}" y="{floor_y-4}" width="12" height="4" rx="1" fill="{t["antenna"]}" opacity="0.8"/>',
        f'<line x1="{mx-28}" y1="{by}" x2="{mx+3}" y2="{by}" stroke="{t["antenna"]}" stroke-width="1.5" stroke-linecap="round"/>',
    ]
    for dx, hh in [(-24, 5), (-18, 8), (-12, 11.5), (-6, 15)]:
        ant.append(
            f'<line x1="{mx+dx}" y1="{by-hh}" x2="{mx+dx}" y2="{by+hh}" stroke="{t["antenna"]}" stroke-width="1.3" stroke-linecap="round"/>'
        )

    return f'''
  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="7" fill="{t['inset']}" stroke="{t['border']}"/>
  <g clip-path="url(#sacClip-{mode})">
    {"".join(cones)}
    <rect x="{cx}" y="{floor_y}" width="{cw}" height="{cy+ch-floor_y}" fill="{t['floor']}"/>
    <line x1="{cx}" y1="{floor_y}" x2="{cx+cw}" y2="{floor_y}" stroke="{t['floor_line']}" stroke-width="1.3"/>
    {"".join(arcs)}
    <!-- Test table & turntable -->
    <rect x="331" y="{floor_y-5}" width="40" height="5" rx="1" fill="{t['antenna']}" opacity="0.45"/>
    <rect x="335" y="178" width="32" height="3.2" rx="1" fill="{t['antenna']}" opacity="0.65"/>
    <line x1="339" y1="181" x2="339" y2="{floor_y-5}" stroke="{t['antenna']}" stroke-width="1.1" opacity="0.5"/>
    <line x1="363" y1="181" x2="363" y2="{floor_y-5}" stroke="{t['antenna']}" stroke-width="1.1" opacity="0.5"/>
    <!-- EUT -->
    <rect x="337" y="155" width="28" height="22" rx="2.5" fill="{t['eut_fill']}" stroke="{t['accent']}" stroke-width="1.4"/>
    <text x="351" y="169" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="8" font-weight="700" fill="{t['text_primary']}">EUT</text>
    <!-- Receiving antenna -->
    {"".join(ant)}
    <!-- 3 m label on ground plane -->
    <line x1="354" y1="206" x2="489" y2="206" stroke="{t['text_muted']}" stroke-width="0.9"/>
    <polyline points="358,203.8 353,206 358,208.2" fill="none" stroke="{t['text_muted']}" stroke-width="0.9"/>
    <polyline points="485,203.8 490,206 485,208.2" fill="none" stroke="{t['text_muted']}" stroke-width="0.9"/>
    <rect x="409" y="200" width="24" height="11" rx="2" fill="{t['floor']}"/>
    <text x="421" y="208.5" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="7.6" font-weight="600" fill="{t['text_secondary']}">3 m</text>
    <!-- Chamber micro tag -->
    <text x="306" y="119" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="7.3" font-weight="600" letter-spacing="0.4" fill="{t['text_muted']}">3 m SAC</text>
  </g>'''


def generate_svg(mode: str) -> str:
    t = THEMES[mode]
    W, H = 860, 300

    # Mini EMC CISPR 32 curve (inside x=598..814, y=121..141)
    emc_pts = [
        (598, 138), (610, 136), (620, 137), (628, 130), (636, 136),
        (648, 135), (656, 127), (664, 134), (674, 136), (684, 129),
        (692, 135), (705, 133), (715, 136), (726, 126), (735, 134),
        (748, 136), (760, 129), (770, 135), (784, 137), (796, 132), (812, 137),
    ]
    emc_d = "M " + " L ".join(f"{x},{y}" for x, y in emc_pts)
    emc_limit = "M 598,125 L 706,125 L 706,121 L 812,121"

    # Mini SI/PI open eye diagram (centered x=705, y=187, span x=606..804, y=177..197)
    eye_top_d = (
        "M 604,196 C 626,196 636,178 656,178 C 676,178 686,196 706,196 "
        "C 726,196 736,178 756,178 C 776,178 786,196 806,196"
    )
    eye_bot_d = (
        "M 604,178 C 626,178 636,196 656,196 C 676,196 686,178 706,178 "
        "C 726,178 736,196 756,196 C 776,196 786,178 806,178"
    )

    # Mini RF S11 return loss curve (resonance dip below -15 dB dashed line at y=240)
    rf_d = (
        "M 598,233 L 642,233 C 668,233 684,234 694,242 "
        "C 700,247 704,253 708,253 C 712,253 716,247 722,242 "
        "C 732,234 748,233 774,233 L 812,233"
    )

    chamber = build_chamber_elements(t, mode)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Automated Python to EM Simulation to EMC SI-PI RF Results Pipeline">
  <title>Automated EMC, SI/PI and RF Simulation Pipeline</title>
  <desc>Animated engineering workflow showing Python scripting driving a 3 m semi-anechoic chamber simulation and producing passing EMC CISPR 32, open SI/PI eye diagram, and matched RF S11 results.</desc>

  <defs>
    <clipPath id="sacClip-{mode}">
      <rect x="294" y="98" width="240" height="116" rx="7"/>
    </clipPath>
    <linearGradient id="barGrad-{mode}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{t['accent']}"/>
      <stop offset="100%" stop-color="{t['pass_text']}"/>
    </linearGradient>
  </defs>

  <style>
    .sans {{ font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}

    .pulse-dot {{
      animation: livePulse 2.4s ease-in-out infinite;
    }}
    .cursor {{
      animation: blink 1s step-end infinite;
    }}
    .code-hl {{
      animation: lineSweep 6s ease-in-out infinite;
    }}
    .packet-1 {{
      animation: travel 6s linear infinite;
    }}
    .packet-2 {{
      animation: travel 6s linear infinite;
      animation-delay: 2s;
    }}
    .wave {{
      opacity: 0.14;
      animation: wavePulse 2.2s ease-out infinite;
    }}
    .w1 {{ animation-delay: 0.0s; }}
    .w2 {{ animation-delay: 0.35s; }}
    .w3 {{ animation-delay: 0.70s; }}
    .w4 {{ animation-delay: 1.05s; }}

    .solve-fill {{
      transform-origin: 296px 230px;
      animation: solveBar 6s cubic-bezier(0.22, 1, 0.36, 1) infinite;
    }}
    .draw {{
      stroke-dasharray: 100;
      stroke-dashoffset: 0;
      animation: drawTrace 6s ease-in-out infinite;
    }}
    .draw-si {{
      animation-delay: 0.25s;
    }}
    .draw-rf {{
      animation-delay: 0.45s;
    }}
    .badge-glow {{
      animation: badgePop 6s ease-in-out infinite;
    }}

    @keyframes livePulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes blink {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes lineSweep {{
      0%, 4% {{ transform: translateY(0px); opacity: 0.9; }}
      10%, 16% {{ transform: translateY(20px); opacity: 0.9; }}
      20%, 26% {{ transform: translateY(40px); opacity: 0.9; }}
      30%, 38% {{ transform: translateY(60px); opacity: 0.9; }}
      42%, 52% {{ transform: translateY(80px); opacity: 0.9; }}
      58%, 96% {{ transform: translateY(118px); opacity: 0.5; }}
      100% {{ transform: translateY(0px); opacity: 0.9; }}
    }}
    @keyframes travel {{
      0% {{ transform: translateX(0px); opacity: 0; }}
      5% {{ opacity: 1; }}
      24% {{ opacity: 1; }}
      30% {{ transform: translateX(22px); opacity: 0; }}
      100% {{ transform: translateX(22px); opacity: 0; }}
    }}
    @keyframes wavePulse {{
      0% {{ opacity: 0.85; stroke-width: 1.9; }}
      60% {{ opacity: 0.22; stroke-width: 1.4; }}
      100% {{ opacity: 0.08; stroke-width: 1.1; }}
    }}
    @keyframes solveBar {{
      0%, 18% {{ transform: scaleX(0.08); }}
      52%, 94% {{ transform: scaleX(1); }}
      100% {{ transform: scaleX(0.08); }}
    }}
    @keyframes drawTrace {{
      0% {{ stroke-dashoffset: 0; opacity: 1; }}
      4% {{ opacity: 0.2; }}
      8% {{ stroke-dashoffset: 100; opacity: 1; }}
      46% {{ stroke-dashoffset: 100; }}
      68%, 96% {{ stroke-dashoffset: 0; }}
      100% {{ stroke-dashoffset: 0; }}
    }}
    @keyframes badgePop {{
      0%, 62% {{ opacity: 0.72; }}
      70%, 95% {{ opacity: 1; }}
      100% {{ opacity: 0.72; }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      .pulse-dot, .cursor, .code-hl, .packet-1, .packet-2, .wave, .solve-fill, .draw, .badge-glow {{
        animation: none !important;
      }}
      .wave {{ opacity: 0.45 !important; }}
      .solve-fill {{ transform: scaleX(1) !important; }}
      .draw {{ stroke-dashoffset: 0 !important; }}
      .badge-glow {{ opacity: 1 !important; }}
    }}
  </style>

  <!-- Outer container -->
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{t['bg']}" stroke="{t['border']}"/>

  <!-- Header -->
  <circle class="pulse-dot" cx="28" cy="25" r="4" fill="{t['accent']}"/>
  <text class="sans" x="42" y="29" font-size="11.5" font-weight="600" letter-spacing="0.7" fill="{t['text_primary']}">EMC &#183; SI/PI &#183; RF &#8212; AUTOMATED SIMULATION PIPELINE</text>

  <rect x="660" y="14" width="176" height="22" rx="11" fill="{t['pill_bg']}" stroke="{t['accent_border']}"/>
  <text class="mono" x="748" y="28.5" text-anchor="middle" font-size="9.2" font-weight="600" letter-spacing="0.4" fill="{t['pill_text']}">PYTHON &#8594; SOLVER &#8594; PASS</text>

  <line x1="0.5" y1="46" x2="{W-0.5}" y2="46" stroke="{t['divider']}"/>

  <!-- ========== STAGE 1: PYTHON SCRIPTING ========== -->
  <rect x="24" y="60" width="228" height="204" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <rect x="24" y="60" width="228" height="3" rx="1.5" fill="{t['accent']}"/>
  <text class="mono" x="38" y="83" font-size="9.5" font-weight="700" letter-spacing="0.7" fill="{t['accent']}">01 &#183; PYTHON</text>
  <circle cx="218" cy="79" r="2.6" fill="#f87171" opacity="0.75"/>
  <circle cx="227" cy="79" r="2.6" fill="#fbbf24" opacity="0.75"/>
  <circle cx="236" cy="79" r="2.6" fill="#3fb950" opacity="0.75"/>

  <rect x="36" y="98" width="204" height="154" rx="7" fill="{t['inset']}" stroke="{t['border']}"/>
  <!-- Moving active line highlight -->
  <rect class="code-hl" x="40" y="109" width="196" height="17" rx="3" fill="{t['code_hl']}"/>

  <text class="mono" x="48" y="121" font-size="9.8" fill="{t['code_kw']}">import <tspan fill="{t['code_txt']}">pyaedt</tspan></text>
  <text class="mono" x="48" y="141" font-size="9.8" fill="{t['code_txt']}">sim = <tspan fill="{t['code_fn']}">setup_model</tspan>()</text>
  <text class="mono" x="48" y="161" font-size="9.8" fill="{t['code_txt']}">sim.<tspan fill="{t['code_fn']}">setup_sweep</tspan>()</text>
  <text class="mono" x="48" y="181" font-size="9.8" fill="{t['code_txt']}">res = sim.<tspan fill="{t['code_fn']}">solve</tspan>()</text>
  <text class="mono" x="48" y="201" font-size="9.8" fill="{t['code_fn']}">check_limits<tspan fill="{t['code_txt']}">(res)</tspan></text>
  <text class="mono" x="48" y="220" font-size="9" fill="{t['code_cm']}"># EMC &#183; SI/PI &#183; RF</text>
  <text class="mono" x="48" y="239" font-size="9.6" font-weight="600" fill="{t['pass_text']}">&gt;&gt;&gt; 0 violations</text>
  <rect class="cursor" x="146" y="230.5" width="5.5" height="10" rx="1" fill="{t['pass_text']}"/>

  <!-- ========== CONNECTOR 1 -> 2 ========== -->
  <line x1="254" y1="162" x2="278" y2="162" stroke="{t['track']}" stroke-width="1.6" stroke-dasharray="3 2"/>
  <polyline points="274,158 279,162 274,166" fill="none" stroke="{t['track']}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  <circle class="packet-1" cx="255" cy="162" r="3.4" fill="{t['accent']}"/>

  <!-- ========== STAGE 2: EM SIMULATION ========== -->
  <rect x="282" y="60" width="264" height="204" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <rect x="282" y="60" width="264" height="3" rx="1.5" fill="{t['si_color']}"/>
  <text class="mono" x="296" y="83" font-size="9.5" font-weight="700" letter-spacing="0.7" fill="{t['si_color']}">02 &#183; EM SIMULATION</text>
  <circle class="pulse-dot" cx="468" cy="79.5" r="2.6" fill="{t['accent']}"/>
  <text class="mono" x="475" y="83" font-size="8.2" fill="{t['text_muted']}">FULL-WAVE</text>

  {chamber}

  <!-- Progress bar -->
  <rect x="296" y="226" width="236" height="7" rx="3.5" fill="{t['bar_bg']}"/>
  <rect class="solve-fill" x="296" y="226" width="236" height="7" rx="3.5" fill="url(#barGrad-{mode})"/>
  <text class="mono" x="296" y="249" font-size="8.5" fill="{t['text_muted']}">Ansys HFSS / SIwave</text>
  <text class="mono badge-glow" x="532" y="249" text-anchor="end" font-size="8.5" font-weight="700" fill="{t['pass_text']}">CONVERGED</text>

  <!-- ========== CONNECTOR 2 -> 3 ========== -->
  <line x1="548" y1="162" x2="572" y2="162" stroke="{t['track']}" stroke-width="1.6" stroke-dasharray="3 2"/>
  <polyline points="568,158 573,162 568,166" fill="none" stroke="{t['track']}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  <circle class="packet-2" cx="549" cy="162" r="3.4" fill="{t['pass_text']}"/>

  <!-- ========== STAGE 3: RESULTS ========== -->
  <rect x="576" y="60" width="260" height="204" rx="10" fill="{t['card']}" stroke="{t['border']}"/>
  <rect x="576" y="60" width="260" height="3" rx="1.5" fill="{t['pass_text']}"/>
  <text class="mono" x="590" y="83" font-size="9.5" font-weight="700" letter-spacing="0.7" fill="{t['pass_text']}">03 &#183; RESULTS</text>
  <text class="mono badge-glow" x="822" y="83" text-anchor="end" font-size="8.2" font-weight="700" fill="{t['pass_text']}">ALL PASS</text>

  <!-- Mini Card 1: EMC / CISPR 32 -->
  <rect x="588" y="98" width="236" height="48" rx="7" fill="{t['inset']}" stroke="{t['border']}"/>
  <text class="mono" x="598" y="113" font-size="8.6" font-weight="600" fill="{t['text_primary']}">EMC &#183; CISPR 32</text>
  <g class="badge-glow">
    <rect x="772" y="103" width="42" height="14" rx="7" fill="{t['pass_bg']}" stroke="{t['pass_border']}" stroke-width="0.8"/>
    <text class="mono" x="793" y="112.8" text-anchor="middle" font-size="7.4" font-weight="700" fill="{t['pass_text']}">PASS</text>
  </g>
  <path d="{emc_limit}" fill="none" stroke="{t['limit']}" stroke-width="1" stroke-dasharray="3.5 2.5" opacity="0.85"/>
  <path class="draw" pathLength="100" d="{emc_d}" fill="none" stroke="{t['accent']}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/>

  <!-- Mini Card 2: SI / PI Eye Diagram -->
  <rect x="588" y="154" width="236" height="48" rx="7" fill="{t['inset']}" stroke="{t['border']}"/>
  <text class="mono" x="598" y="169" font-size="8.6" font-weight="600" fill="{t['text_primary']}">SI / PI &#183; EYE</text>
  <g class="badge-glow">
    <rect x="772" y="159" width="42" height="14" rx="7" fill="{t['pass_bg']}" stroke="{t['pass_border']}" stroke-width="0.8"/>
    <text class="mono" x="793" y="168.8" text-anchor="middle" font-size="7.4" font-weight="700" fill="{t['pass_text']}">OPEN</text>
  </g>
  <line x1="598" y1="187" x2="812" y2="187" stroke="{t['grid_line']}" stroke-width="0.8"/>
  <path class="draw draw-si" pathLength="100" d="{eye_top_d}" fill="none" stroke="{t['si_color']}" stroke-width="1.5" stroke-linecap="round"/>
  <path class="draw draw-si" pathLength="100" d="{eye_bot_d}" fill="none" stroke="{t['si_color']}" stroke-width="1.5" stroke-linecap="round" opacity="0.85"/>
  <!-- Small center eye mask diamond -->
  <polygon points="656,183 662,187 656,191 650,187" fill="{t['pass_text']}" opacity="0.28" stroke="{t['pass_text']}" stroke-width="0.7"/>
  <polygon points="756,183 762,187 756,191 750,187" fill="{t['pass_text']}" opacity="0.28" stroke="{t['pass_text']}" stroke-width="0.7"/>

  <!-- Mini Card 3: RF S11 Return Loss -->
  <rect x="588" y="210" width="236" height="48" rx="7" fill="{t['inset']}" stroke="{t['border']}"/>
  <text class="mono" x="598" y="225" font-size="8.6" font-weight="600" fill="{t['text_primary']}">RF &#183; S11</text>
  <g class="badge-glow">
    <rect x="758" y="215" width="56" height="14" rx="7" fill="{t['pass_bg']}" stroke="{t['pass_border']}" stroke-width="0.8"/>
    <text class="mono" x="786" y="224.8" text-anchor="middle" font-size="7.2" font-weight="700" fill="{t['pass_text']}">MATCHED</text>
  </g>
  <line x1="598" y1="240" x2="812" y2="240" stroke="{t['limit']}" stroke-width="0.9" stroke-dasharray="3.5 2.5" opacity="0.8"/>
  <path class="draw draw-rf" pathLength="100" d="{rf_d}" fill="none" stroke="{t['rf_color']}" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/>

  <!-- Footer -->
  <text class="mono" x="24" y="285" font-size="9.2" fill="{t['text_muted']}">Illustrative automated workflow</text>
  <text class="mono" x="836" y="285" text-anchor="end" font-size="9.2" fill="{t['text_muted']}">PyAEDT &#183; Full-Wave EM &#183; Pre-Compliance</text>
</svg>
'''


def main() -> None:
    for mode in ("dark", "light"):
        out_path = os.path.join(OUT_DIR, f"emc-pipeline-{mode}.svg")
        svg = generate_svg(mode)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(svg)
        ET.parse(out_path)
        size = os.path.getsize(out_path)
        if size > 50_000:
            raise RuntimeError(f"{out_path} exceeds 50 KB ({size} bytes)")
        print(f"Generated & validated: {out_path} ({size} bytes)")


if __name__ == "__main__":
    main()
