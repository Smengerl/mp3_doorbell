#!/usr/bin/env python3
"""Draws the three schematics as SVG. Needs only Python 3. Run it after a change: python3 schematics/draw_schematics.py"""
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
RED, BLUE, BLACK, GREEN, ORANGE, MAINS_L, MAINS_N = '#c62828', '#37474f', '#212121', '#2e7d32', '#e65100', '#6d4c41', '#1565c0'


class Sheet:
    def __init__(self, width, height, title):
        self.w, self.h, self.back, self.front = width, height, [], []
        self.text(30, 42, title, 24, bold=True)

    def add(self, s, back=False):
        (self.back if back else self.front).append(s)

    def text(self, x, y, s, size=15, anchor='start', bold=False, color=BLACK, italic=False):
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}"'
                 f'{" font-weight=\"bold\"" if bold else ""}{" font-style=\"italic\"" if italic else ""}>{escape(s)}</text>')

    def wire(self, *points, color=BLACK):
        p = ' '.join(f'{x},{y}' for x, y in points)
        self.add(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2.5"/>', back=True)

    def dot(self, x, y, color=BLACK):
        self.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')

    def box(self, x, y, w, h, fill='#ffffff', stroke=BLACK, dash='', width=2, back=False):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{d}/>', back)

    def zone(self, x, y, w, h, label):
        """The case: everything in this area is inside."""
        self.back.insert(0, f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#e8f1fb" stroke="#1565c0" stroke-width="4" stroke-dasharray="14 8"/>')
        self.text(x + w / 2, y + 28, label, 17, 'middle', True, '#1565c0')

    def outside(self, x, y, label='OUTSIDE THE CASE'):
        self.text(x, y, label, 17, 'middle', True, '#8d5a00')

    def ground(self, x, y):
        self.wire((x, y), (x, y + 12))
        self.add(f'<path d="M{x-13},{y+12} h26 M{x-8},{y+18} h16 M{x-3},{y+24} h6" stroke="{BLACK}" stroke-width="2.5" fill="none"/>')

    def resistor(self, x, y, label, value, vertical=False):
        w, h = (16, 46) if vertical else (46, 16)
        self.box(x - w / 2, y - h / 2, w, h)
        if vertical:
            self.text(x + 16, y - 3, label, 14, bold=True), self.text(x + 16, y + 14, value, 14)
        else:
            self.text(x, y - 14, f'{label}  {value}', 14, 'middle')

    def terminal(self, x, ys, name, labels, outside_left=True, w=50):
        """Screw terminal in the wall of the case. labels: text next to the screw on the outside"""
        self.box(x, ys[0] - 26, w, ys[-1] - ys[0] + 52, '#c8e6c9', GREEN)
        self.text(x + 8 if outside_left else x + w - 8, ys[0] - 34, name, 14, 'start' if outside_left else 'end', True)
        for i, (y, s) in enumerate(zip(ys, labels), 1):
            self.add(f'<circle cx="{x + w/2}" cy="{y}" r="11" fill="#ffffff" stroke="{GREEN}" stroke-width="2"/>')
            self.text(x + w / 2, y + 5, str(i), 13, 'middle', True)
            if s:
                self.text(x - 10 if outside_left else x + w + 10, y - 8, s, 14, 'end' if outside_left else 'start', True, '#8d5a00')

    def module(self, x, y, w, h, title, left=(), right=(), notes=()):
        self.box(x, y, w, h)
        for i, s in enumerate(title):
            self.text(x + w / 2, y + 26 + 19 * i, s, 16 if not i else 13, 'middle', not i)
        for py, s in left:
            self.text(x + 9, py + 5, s, 14)
        for py, s in right:
            self.text(x + w - 9, py + 5, s, 14, 'end')
        for i, s in enumerate(notes):
            self.text(x + w / 2, y + h - 12 - 17 * (len(notes) - 1 - i), s, 12, 'middle', italic=True)

    def led(self, x, y0, y1, label):
        """LED between two horizontal wires, plus at the top"""
        m = (y0 + y1) / 2
        self.wire((x, y0), (x, y1))
        self.add(f'<path d="M{x-12},{m-10} h24 l-12,20 z M{x-12},{m+10} h24" fill="#ffffff" stroke="{BLACK}" stroke-width="2.2"/>')
        self.add(f'<path d="M{x-16},{m-2} l-14,9 m6,-9 l-6,9 l9,1 M{x-16},{m+9} l-14,9 m6,-9 l-6,9 l9,1" fill="none" stroke="{BLACK}" stroke-width="1.8"/>')
        self.text(x - 38, m + 5, label, 15, 'end')

    def save(self, name):
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
             f'font-family="Helvetica, Arial, sans-serif">\n<rect width="100%" height="100%" fill="#ffffff"/>\n'
             + '\n'.join(self.back + self.front) + '\n</svg>\n')
        f = HERE / name
        f.parent.mkdir(exist_ok=True)
        f.write_text(s, encoding='utf-8')
        print(f)


def doorbell(sd):
    s = Sheet(1460, 1010, 'ESP doorbell I: SD card, DF Player' if sd else 'ESP doorbell II: no SD card, MAX98357A')
    x0, x1 = 330, 1150  # walls of the case
    s.zone(x0, 70, x1 - x0, 590, 'INSIDE THE CASE')
    s.outside(165, 98), s.outside(1305, 98)
    t = [190, 240, 340, 390, 490, 540]
    s.terminal(x0, t, 'J1 (top)', ['+5V', '−', '+LED', '−', '+Sw', '−'])
    esp, mod = 590, 880

    # 5V supply and ground
    s.box(40, 165, 150, 100), s.text(115, 208, '5V DC supply', 15, 'middle', True), s.text(115, 230, '(power supply or', 13, 'middle'), s.text(115, 247, 'any other)', 13, 'middle')
    s.wire((190, t[0]), (x0, t[0]), color=RED), s.wire((190, t[1]), (x0, t[1]))
    s.wire((x0 + 50, t[0]), (esp, t[0]), color=RED), s.wire((x0 + 50, t[1]), (esp, t[1]))
    s.dot(470, t[1]), s.ground(470, t[1])
    s.dot(540, t[0], RED), s.wire((540, t[0]), (540, 128), (820, 128), (820, 215), (mod, 215), color=RED)

    # LED and button
    s.led(150, t[2], t[3], 'Doorbell LED'), s.wire((150, t[2]), (x0, t[2]), color=ORANGE), s.wire((150, t[3]), (x0, t[3]))
    s.wire((x0 + 50, t[2]), (esp, t[2]), color=ORANGE), s.resistor(485, t[2], 'R1', '330 Ω')
    s.wire((x0 + 50, t[3]), (420, t[3])), s.ground(420, t[3])
    s.wire((x0, t[4]), (150, t[4]), (150, 500)), s.wire((x0, t[5]), (150, t[5]), (150, 530))
    s.wire((150, 530), (134, 503)), s.dot(150, 500), s.dot(150, 530), s.text(112, 520, 'Doorbell button', 15, 'end')
    s.wire((x0 + 50, t[4]), (esp, t[4])), s.wire((x0 + 50, t[5]), (420, t[5])), s.ground(420, t[5])

    # modules
    s.module(esp, 150, 170, 430, (), [(t[0], '5V / VIN'), (t[1], 'GND'), (t[2], 'GPIO32'), (t[4], 'GPIO33')],
             [(300, 'GPIO26'), (350, 'GPIO27')] + ([] if sd else [(400, 'GPIO25')]), ('GPIO33: internal pull-up',))
    s.text(esp + 85, 440, 'ESP32', 17, 'middle', True), s.text(esp + 85, 460, 'Dev Module', 14, 'middle')
    if sd:
        s.module(mod, 150, 150, 350, ('DF Player mini',), [(215, 'VCC'), (300, 'RX'), (350, 'TX'), (450, 'GND')], [(300, 'SPK1'), (350, 'SPK2')], ('micro SD card',))
    else:
        s.module(mod, 150, 150, 350, ('MAX98357A',), [(215, 'VIN'), (300, 'LRC'), (350, 'BCLK'), (400, 'DIN'), (450, 'GND')], [(300, '+'), (350, '−')], ('GAIN, SD: open',))
    for y in (300, 350) if sd else (300, 350, 400):
        s.wire((esp + 170, y), (mod, y), color=BLUE)
    s.wire((mod, 450), (840, 450)), s.ground(840, 450)

    # speaker
    u = [300, 350, 400, 450, 500, 550]
    s.terminal(x1 - 50, u, 'J2 (bottom)', ['Spk1', 'Spk1', '', '', '', ''], False)
    for y in u[:2]:
        s.wire((mod + 150, y), (x1 - 50, y), color=GREEN), s.wire((x1, y), (1290, y), color=GREEN)
    s.add(f'<path d="M1290,285 h26 v80 h-26 z M1316,300 l32,-28 v106 l-32,-28" fill="#ffffff" stroke="{BLACK}" stroke-width="2.2"/>')
    s.text(1320, 408, 'Speaker 8 Ω', 15, 'middle', True)
    s.text(x1 + 12, 480, '3 to 6: free', 14, italic=True)

    # variant with transistor
    s.text(30, 704, 'Alternative for R1: several LEDs, or a button with 5V lighting', 19, bold=True)
    s.zone(x0, 725, x1 - x0, 215, 'INSIDE THE CASE')
    s.outside(165, 753)
    v = [800, 860]
    s.box(x0, v[0] - 26, 50, 112, '#c8e6c9', GREEN), s.text(x0 + 25, 766, 'J1', 14, 'middle', True)
    for y, n, l in ((v[0], '3', '+LED'), (v[1], '4', '−')):
        s.add(f'<circle cx="{x0+25}" cy="{y}" r="11" fill="#ffffff" stroke="{GREEN}" stroke-width="2"/>'), s.text(x0 + 25, y + 5, n, 13, 'middle', True), s.text(x0 - 10, y - 8, l, 14, 'end', True, '#8d5a00')
    s.led(150, v[0], v[1], 'LED 5V'), s.text(30, 890, 'A plain LED needs its own 330 Ω.', 13, italic=True)
    s.wire((150, v[0]), (x0, v[0]), color=RED), s.wire((150, v[1]), (x0, v[1]), color=ORANGE)
    s.wire((x0 + 50, v[0]), (560, v[0]), color=RED), s.text(568, v[0] + 5, '+5V (terminal 1)', 14)
    tx, ty = 480, 888
    s.wire((x0 + 50, v[1]), (tx - 6, v[1]), (tx - 6, ty - 12), color=ORANGE)
    s.add(f'<circle cx="{tx}" cy="{ty}" r="26" fill="#ffffff" stroke="{BLACK}" stroke-width="2"/>')
    s.add(f'<path d="M{tx+8},{ty-15} v30 M{tx+8},{ty-6} L{tx-6},{ty-16} V{ty-28} M{tx+8},{ty+6} L{tx-6},{ty+16} V{ty+26} M{tx+8},{ty} H{tx+30}" fill="none" stroke="{BLACK}" stroke-width="2.4"/>')
    s.add(f'<path d="M{tx-6},{ty+16} l4,-9 l6,7 z" fill="{BLACK}"/>')
    s.ground(tx - 6, ty + 24), s.text(tx + 40, ty + 34, 'T1: NPN, for example BC337 (collector at the LED, emitter to ground)', 14)
    s.wire((tx + 28, ty), (760, ty), color=ORANGE), s.resistor(620, ty, 'R2', '1 kΩ'), s.text(768, ty + 5, 'GPIO32 of the ESP32', 14)
    s.text(30, 975, 'Ground symbols are all connected with each other. Supply the ESP32 either through terminal 1 and 2 or through its USB socket, never through both at once.', 15)
    s.save(('sd_card' if sd else 'no_sd_card') + '/schematics.svg')


def power_supply():
    s = Sheet(1460, 800, '5V power supply')
    x0, x1 = 330, 1150
    s.zone(x0, 70, x1 - x0, 590, 'INSIDE THE CASE')
    s.outside(165, 98), s.outside(1305, 98)
    L, N = 250, 400
    # mains side
    s.wire((60, L), (x0, L), color=MAINS_L), s.wire((60, N), (x0, N), color=MAINS_N)
    s.text(52, L + 5, 'L', 17, 'end', True, MAINS_L), s.text(52, N + 5, 'N', 17, 'end', True, MAINS_N), s.text(60, 330, '230V AC', 17, bold=True)
    s.box(130, L - 24, 110, 48), s.text(185, L - 3, 'Circuit', 14, 'middle', True), s.text(185, L + 14, 'breaker', 14, 'middle', True), s.text(185, L + 44, 'in the distribution box', 13, 'middle', italic=True)
    s.terminal(x0, [L, N], 'J1 (top)', ['', ''])
    s.wire((x0 + 50, L), (690, L), color=MAINS_L), s.wire((x0 + 50, N), (690, N), color=MAINS_N)
    s.box(425, L - 12, 70, 24), s.wire((425, L), (495, L)), s.add(f'<path d="M425,{L} h70" stroke="{BLACK}" stroke-width="2"/>')
    s.text(460, L - 40, 'F1  0.5 A, 250V AC', 14, 'middle', True), s.text(460, L - 22, 'slow blow', 14, 'middle')
    s.wire((580, L), (580, N)), s.dot(580, L), s.dot(580, N), s.box(570, 300, 20, 50)
    s.add(f'<path d="M556,358 h10 L594,292" fill="none" stroke="{BLACK}" stroke-width="2"/>')
    s.text(562, 322, 'RV1', 14, 'end', True), s.text(552, 340, '10D561K', 14, 'end')
    s.module(690, 170, 150, 280, ('5V module', '230V AC to 5V DC', '700 mA'), [(L, 'AC'), (N, 'AC')], [(300, '+5V'), (350, 'GND')])
    s.add(f'<path d="M765,275 V435" stroke="{RED}" stroke-width="2" stroke-dasharray="6 5"/>')
    # mains area
    s.box(395, 185, 285, 265, 'none', RED, '5 5', 2, True), s.text(405, 478, 'Mains voltage: keep apart from the', 14, color=RED, bold=True), s.text(405, 496, '5V wires, insulate all solder joints', 14, color=RED, bold=True)
    # 5V side
    s.wire((840, 300), (1100, 300), color=RED), s.wire((840, 350), (1100, 350))
    s.terminal(x1 - 50, [300, 350], 'J2 (bottom)', ['+5V', '−'], False)
    s.wire((1150, 300), (1250, 300), color=RED), s.wire((1150, 350), (1250, 350))
    s.box(1250, 275, 160, 100), s.text(1330, 320, 'Doorbell or other', 14, 'middle', True), s.text(1330, 338, '5V device', 14, 'middle', True)
    for i, y in enumerate((470, 570)):
        a, b = 880, 920
        s.wire((a, 300 if not i else 470), (a, y), (1040, y), color=RED), s.wire((b, 350 if not i else 510), (b, y + 40), (1040, y + 40))
        s.dot(a, 300 if not i else 470, RED), s.dot(b, 350 if not i else 510)
        s.box(1040, y - 22, 110, 84), s.text(1050, y + 5, 'VBUS', 14), s.text(1050, y + 45, 'GND', 14)
        s.add(f'<rect x="1126" y="{y-4}" width="24" height="48" rx="11" fill="#cfd8dc" stroke="{BLACK}" stroke-width="2"/>')
        s.text(1166, y + 16, f'USB-C socket {i+1}', 15, bold=True), s.text(1166, y + 34, '(front)', 13)
    s.text(30, 700, 'F1 may only be left out if the module has its own fuse. The circuit breaker does not replace it.', 15)
    s.text(30, 724, '700 mA is the limit for everything connected together: both USB-C sockets and J2.', 15)
    s.text(30, 748, 'USB-C: CC1 and CC2 of each socket need 56 kΩ to VBUS each, on the socket board or added. Otherwise many devices do not charge with a USB-C to USB-C cable.', 15)
    s.text(30, 772, 'L and N are not marked at J1: the case has no polarity there. F1 belongs into the wire that you connect to L.', 15)
    s.save('power_supply/schematics.svg')


doorbell(True), doorbell(False), power_supply()
