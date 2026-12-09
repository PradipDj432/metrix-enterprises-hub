"""Metrix product illustrations. Drawn by Claude for Metrix (no third-party images).
Style = brand icon system scaled up: square caps, mitre joins, one stroke weight, Navy line + Bright Blue accent.
viewBox 0 0 160 100. Stroke 3."""
import math
NAVY, BLUE = '#0A2D6B', '#007BFF'

def _c(cx, cy, r, cls='n'): return f'<circle class="{cls}" cx="{cx}" cy="{cy}" r="{r}"/>'
def _r(x, y, w, h, cls='n'): return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def _p(d, cls='n'): return f'<path class="{cls}" d="{d}"/>'
def _hex(cx, cy, r, cls='n', rot=0):
    pts = ' '.join(f'{cx + r*math.cos(math.radians(60*i+rot)):.2f},{cy + r*math.sin(math.radians(60*i+rot)):.2f}' for i in range(6))
    return f'<polygon class="{cls}" points="{pts}"/>'

D = {}
# hose: S-curve hose (double line) with hex fittings at both ends
D['hoses'] = (_p('M34 30 C70 30 60 70 96 70 L112 70', 'n') + _p('M34 42 C58 42 48 82 96 82 L112 82', 'n') +
              _r(18, 27, 16, 18) + _hex(12, 36, 7) + _r(112, 67, 16, 18) + _hex(134, 76, 7) +
              _p('M40 30 L40 42 M104 70 L104 82', 'b'))
# pipes: straight pipe + 90 elbow + tee
D['pipes'] = (_r(10, 58, 52, 18) + _p('M18 54 L18 80 M54 54 L54 80', 'b') +
              _p('M72 80 L72 58 A28 28 0 0 1 100 30 L108 30 L108 48 L100 48 A10 10 0 0 0 90 58 L90 80 Z') + _p('M72 74 L90 74', 'b') +
              _p('M118 60 L118 42 L152 42 L152 60 L144 60 L144 80 L126 80 L126 60 Z'))
# valve: gate valve, flanges, bonnet, handwheel
D['valves'] = (_r(30, 58, 8, 30) + _r(122, 58, 8, 30) + _p('M38 64 L60 64 L66 54 L94 54 L100 64 L122 64 L122 82 L38 82 Z') +
               _r(72, 30, 16, 24) + _p('M80 30 L80 14', 'n') + _p('M54 14 L106 14', 'b') + _c(80, 14, 3, 'bf'))
# pneumatic: cylinder with rod + push-in elbow + tube
D['pneumatic'] = (_r(18, 40, 70, 26) + _r(10, 44, 8, 18) + _r(88, 44, 6, 18) + _p('M94 53 L132 53', 'n') + _r(132, 47, 10, 12, 'bf') +
                  _p('M34 32 L34 18 L70 18', 'b') + _r(28, 32, 12, 8) + _p('M28 66 L28 74 M78 66 L78 74'))
# hydraulic: gear pump block with two gears + ports
D['hydraulic'] = (_r(30, 24, 100, 60) + _c(64, 54, 16) + _c(96, 54, 16) + _c(64, 54, 4, 'bf') + _c(96, 54, 4, 'bf') +
                  _p('M30 54 L14 54 M130 54 L146 54') + _p('M80 24 L80 10', 'b'))
# rubber: O-rings and a seal
D['rubber'] = (_c(52, 52, 30) + _c(52, 52, 22) + _c(112, 40, 18, 'b') + _c(112, 40, 12, 'b') + _c(118, 78, 12) + _c(118, 78, 6))
# gaskets: flange gasket with bolt holes
D['gaskets'] = (_c(80, 50, 40) + _c(80, 50, 20) +
                ''.join(_c(80 + 30*math.cos(math.radians(a)), 50 + 30*math.sin(math.radians(a)), 4, 'bf') for a in range(0, 360, 45)))
# ptfe: rod, bush, tape roll
D['ptfe'] = (_r(12, 30, 70, 16) + _p('M70 30 L70 46', 'b') + _r(12, 58, 42, 26) + _p('M24 58 L24 84 M42 58 L42 84', 'b') +
             _c(118, 56, 28) + _c(118, 56, 12, 'b'))
# power transmission: two pulleys + belt
D['power'] = (_c(44, 50, 26) + _c(44, 50, 8, 'bf') + _c(122, 50, 16) + _c(122, 50, 5, 'bf') +
              _p('M44 24 L122 34 M44 76 L122 66', 'b'))
# bearing: outer, inner, balls
D['bearings'] = (_c(80, 50, 42) + _c(80, 50, 18) +
                 ''.join(_c(80 + 30*math.cos(math.radians(a)), 50 + 30*math.sin(math.radians(a)), 8, 'b') for a in range(0, 360, 36)))
# fasteners: hex bolt side view + nut + washer
D['fasteners'] = (_r(14, 36, 20, 30) + _r(34, 44, 66, 14) +
                  _p('M42 44 L46 58 M50 44 L54 58 M58 44 L62 58 M66 44 L70 58 M74 44 L78 58 M82 44 L86 58 M90 44 L94 58', 'b') +
                  _hex(126, 34, 14) + _c(126, 34, 6) + _c(126, 76, 13) + _c(126, 76, 6, 'b'))
# lifting: hook + shackle
D['lifting'] = (_c(42, 16, 8) + _p('M42 24 L42 56 A16 16 0 0 1 10 56') + _p('M10 56 L10 46 L18 40', 'b') +
                _p('M96 84 L96 46 A20 20 0 0 1 136 46 L136 84') + _p('M88 84 L144 84', 'b'))
# castor: top plate, fork, wheel
D['castors'] = (_r(46, 10, 68, 10) + _p('M64 20 L64 34 L96 34 L96 20') + _p('M60 34 L60 54 M100 34 L100 54') +
                _c(80, 62, 26) + _c(80, 62, 8, 'bf') + _p('M80 34 L80 54', 'b'))
# hand tools: combination spanner + grinding disc
D['handtools'] = (_p('M18 70 L86 30') + _p('M22 78 L90 38') + _c(16, 78, 10) + _p('M90 20 L104 28 L100 42 L86 46 L82 34 Z', 'n') +
                  _c(126, 64, 24) + _c(126, 64, 7, 'bf'))
# cutting: twist drill + tap
D['cutting'] = (_r(12, 30, 40, 12) + _p('M52 30 L120 30 L136 36 L120 42 L52 42') +
                _p('M60 30 L68 42 M76 30 L84 42 M92 30 L100 42 M108 30 L116 42', 'b') +
                _r(12, 62, 34, 12) + _p('M46 62 L120 62 L120 74 L46 74') + _p('M56 62 L56 74 M68 62 L68 74 M80 62 L80 74 M92 62 L92 74 M104 62 L104 74', 'b'))
# power tools: pistol drill
D['powertools'] = (_p('M30 24 L100 24 L100 50 L30 50 Z') + _r(100, 32, 14, 10) + _p('M114 37 L148 37', 'b') +
                   _p('M44 50 L40 80 L60 80 L64 50') + _r(32, 80, 40, 10) + _p('M68 50 L68 60', 'b'))
# welding: machine box + electrode holder
D['welding'] = (_r(14, 28, 64, 52) + _r(22, 36, 24, 14, 'b') + _c(60, 43, 6) + _c(30, 66, 4) + _c(62, 66, 4) +
                _p('M88 70 L124 34') + _p('M124 34 L148 10', 'b') + _r(84, 66, 10, 10))
# safety: helmet
D['safety'] = (_p('M30 70 A50 46 0 0 1 130 70') + _p('M18 70 L142 70 L142 78 L18 78 Z') + _p('M80 24 L80 46', 'b') +
               _p('M62 28 L68 48 M98 28 L92 48', 'b'))
# measuring: pressure gauge + caliper
D['measuring'] = (_c(52, 48, 32) + _c(52, 48, 3, 'bf') + _p('M52 48 L70 30', 'b') +
                  _p('M30 48 L36 48 M52 26 L52 32 M74 48 L68 48') + _r(46, 80, 12, 10) +
                  _p('M100 14 L100 86 L112 86 L112 14 Z') + _p('M112 22 L144 22 L144 30 L112 30') + _p('M112 50 L140 50 L140 58 L112 58', 'b'))
# lubricants: oil can + grease gun
D['lubricants'] = (_p('M18 46 L60 46 L60 86 L18 86 Z') + _p('M28 46 L28 36 L50 36 L50 46') + _p('M60 56 L92 28', 'b') +
                   _r(104, 40, 44, 18) + _p('M104 49 L84 49', 'n') + _p('M126 58 L126 84', 'b'))

def svg(key, w_mm, h_mm, bg=None, stroke=3):
    st = (f'<style>.n{{fill:none;stroke:{NAVY};stroke-width:{stroke};stroke-linecap:square;stroke-linejoin:miter}}'
          f'.b{{fill:none;stroke:{BLUE};stroke-width:{stroke};stroke-linecap:square;stroke-linejoin:miter}}'
          f'.bf{{fill:{BLUE};stroke:none}}</style>')
    return (f'<svg viewBox="0 0 160 100" preserveAspectRatio="xMidYMid meet" style="width:{w_mm}mm;height:{h_mm}mm;display:block">'
            f'{st}{D[key]}</svg>')
