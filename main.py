import os
import struct
import zlib

W = 1024
H = 1024
INK = (24, 28, 38)
PAPER = (247, 243, 232)
RED = (190, 38, 44)
NAVY = (18, 48, 84)
TEAL = (0, 112, 112)
GOLD = (214, 145, 28)
SKY = (174, 205, 220)
LAND = (86, 132, 96)
SAND = (226, 205, 160)
GREY = (96, 102, 112)
WHITE = (255, 255, 255)

FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110",
    "D": "11100 10010 10001 10001 10001 10010 11100",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110",
    "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 11011 10001",
    "X": "10001 01010 00100 00100 00100 01010 10001",
    "Y": "10001 01010 00100 00100 00100 00100 00100",
    "Z": "11111 00001 00010 00100 01000 10000 11111",
    "0": "01110 10001 10011 10101 11001 10001 01110",
    "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00110 01000 10000 11111",
    "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "00010 00110 01010 10010 11111 00010 00010",
    "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "00110 01000 10000 11110 10001 10001 01110",
    "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110",
    "9": "01110 10001 10001 01111 00001 00010 01100",
    " ": "00000 00000 00000 00000 00000 00000 00000",
    ".": "00000 00000 00000 00000 00000 01100 01100",
    ",": "00000 00000 00000 00000 01100 00100 01000",
    ":": "00000 01100 01100 00000 01100 01100 00000",
    ";": "00000 01100 01100 00000 01100 00100 01000",
    "'": "00100 00100 01000 00000 00000 00000 00000",
    "-": "00000 00000 00000 11111 00000 00000 00000",
    "/": "00001 00010 00010 00100 01000 01000 10000",
    "+": "00000 00100 00100 01110 00100 00100 00000",
    "%": "11001 11010 00010 00100 01000 01011 10011",
    "$": "00100 01111 10100 01110 00101 11110 00100",
    "(": "00010 00100 01000 01000 01000 00100 00010",
    ")": "01000 00100 00010 00010 00010 00100 01000",
    "!": "00100 00100 00100 00100 00100 00000 00100",
    "?": "01110 10001 00001 00110 00100 00000 00100",
    "&": "01100 10010 10100 01000 10101 10010 01101",
    "=": "00000 00000 11111 00000 11111 00000 00000",
}

STORIES = [
    ("HORMUZ", RED, "US probes friendly fire after F-16 loss; pilot rescued"),
    ("QATAR", TEAL, "Guterres links Hormuz reopening to Iran enrichment rights"),
    ("YEMEN", RED, "Saudi-led coalition responds as Houthis threaten Riyadh"),
    ("GAZA", NAVY, "Flooded tent camps face cold and disease, aid groups warn"),
    ("LEBANON", NAVY, "Hezbollah vows protests; Beirut road blocks enter fifth day"),
    ("ISRAEL", GOLD, "Eisenkot faces 6 Dec deadline to form a government"),
    ("UKRAINE", RED, "EU, NATO and Kyiv urge Russia to set peace-talks date"),
    ("RUSSIA", NAVY, "Kremlin asks Europe to clarify stance before talks change"),
    ("BRITAIN", TEAL, "MI6 chief warns of AI disinformation after fake-call row"),
    ("RUSSIA", RED, "Five die in fire at Sarov nuclear research centre"),
    ("FRANCE", NAVY, "Paris to halve tourist visas for Russians by 2027"),
    ("PAKISTAN", RED, "Reko Diq mine attack kills eight hostages; gunmen killed"),
    ("CHINA", RED, "Fujian expressway tunnel truck fire kills 26 people"),
    ("SPACE", NAVY, "Reuters: China tested satellite-launched missile interceptor"),
    ("PAPUA", RED, "Indonesian police say at least 62 died in Papua unrest"),
    ("INDONESIA", GOLD, "Balikpapan refinery tank fire extinguished in two hours"),
    ("SEMERU", TEAL, "Mount Semeru erupts six times; hot cloud runs 5 km"),
    ("INDIA", NAVY, "Modi joins police chiefs conference at Tirupati"),
    ("INDIA", TEAL, "Henna wins UNESCO heritage listing; India total reaches 17"),
    ("BALI", GOLD, "Indonesia shows $194bn investment pipeline in Bali forum"),
    ("TAIWAN", NAVY, "Trump leaves $14bn Taiwan arms sale still undecided"),
    ("PHILIPPINES", TEAL, "China says it water-cannoned a Philippine coast guard ship"),
    ("KOREA", NAVY, "Seoul: North Korea first nuclear submarine nearing completion"),
    ("AUSTRALIA", GOLD, "PM says more needed against antisemitism after Bondi attack"),
    ("USA", RED, "Fort Hood shooter executed by firing squad in Texas"),
    ("USA", NAVY, "Trump picks Mike Waltz as press secretary from 1 Jan"),
    ("USA", TEAL, "Democrats seek leverage over Iran war in funding talks"),
    ("AI", NAVY, "OpenAI and Anthropic report internet cryptography weaknesses"),
    ("NVIDIA", RED, "Nvidia delays filing; controls and Huang inquiry disclosed"),
    ("ARIZONA", GOLD, "TSMC breaks ground on fifth Arizona fab with Trump present"),
    ("VENEZUELA", TEAL, "Stones and bottles hit Machado convoy; no injuries seen"),
    ("VENEZUELA", NAVY, "Gonzalez returns after 27 months of exile in Spain"),
    ("BRAZIL", RED, "Cluster of road crashes kills at least eight people"),
    ("GAMBIA", GOLD, "Gambians vote with marbles; Barrow seeks third term"),
    ("SPORT", TEAL, "Isack Hadjar claims maiden F1 pole in Abu Dhabi"),
    ("SPORT", NAVY, "Chelsea 3-0 Liverpool; Italy women qualify for World Cup"),
]

LEADS = [
    "HORMUZ CRISIS",
    "UKRAINE TALKS STALL",
    "MINE ATTACK IN PAKISTAN",
    "TUNNEL FIRE KILLS 26",
    "FORT HOOD EXECUTION",
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66), (-80, 73), (-70, 62), (-65, 50), (-70, 44), (-74, 39), (-76, 35), (-81, 31), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-87, 21), (-90, 14), (-83, 9), (-78, 7), (-83, 15), (-92, 15), (-97, 16), (-105, 20), (-110, 24), (-114, 29), (-117, 33), (-122, 37), (-124, 46), (-130, 55), (-150, 60), (-165, 60)],
    [(-78, 7), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8), (-39, -15), (-40, -22), (-48, -26), (-52, -33), (-58, -39), (-62, -41), (-65, -45), (-67, -50), (-68, -55), (-71, -54), (-73, -44), (-73, -37), (-71, -30), (-70, -20), (-70, -18), (-75, -15), (-79, -8), (-80, -4), (-77, 4)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (34, 28), (38, 22), (43, 12), (48, 11), (51, 12), (48, 5), (42, -2), (40, -10), (38, -20), (35, -24), (32, -29), (27, -34), (20, -35), (17, -32), (15, -27), (13, -18), (12, -10), (9, -1), (9, 4), (4, 6), (-3, 5), (-8, 5), (-13, 8), (-17, 12)],
    [(-9, 43), (-2, 44), (0, 46), (-5, 48), (-1, 50), (2, 51), (5, 53), (8, 55), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (28, 59), (30, 60), (23, 65), (25, 71), (18, 69), (12, 65), (5, 62), (5, 59), (10, 59), (18, 60), (24, 65), (31, 70), (40, 68), (45, 68), (40, 60), (35, 55), (30, 50), (28, 45), (23, 40), (19, 42), (15, 44), (12, 44), (8, 44), (3, 43), (3, 42), (0, 39), (-2, 37), (-6, 36), (-9, 37), (-9, 43)],
    [(40, 68), (60, 69), (80, 73), (100, 77), (120, 73), (140, 72), (160, 70), (178, 66), (170, 60), (158, 52), (142, 50), (140, 40), (129, 38), (126, 41), (122, 38), (120, 34), (122, 30), (118, 25), (110, 20), (108, 12), (104, 8), (100, 6), (98, 10), (94, 17), (92, 22), (88, 22), (80, 15), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27), (52, 26), (50, 29), (48, 30), (44, 29), (42, 37), (36, 36), (30, 36), (27, 37), (30, 41), (28, 45), (35, 55), (40, 60)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32), (136, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25), (150, -22), (146, -19), (142, -11), (142, -14), (136, -15), (135, -12), (132, -11), (126, -14), (122, -17), (117, -20)],
]

PINS = [
    (-99, 31, RED), (-58, -15, TEAL), (20, 48, NAVY), (31, 49, RED),
    (51, 27, GOLD), (67, 30, RED), (104, 35, RED), (121, 14, TEAL),
    (107, -7, GOLD), (78, 21, NAVY), (134, -25, GOLD), (15, 5, TEAL),
]


class Canvas:
    def __init__(self):
        self.px = bytearray(PAPER * (W * H))

    def set(self, x, y, color):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            self.px[i:i + 3] = bytes(color)

    def rect(self, x, y, w, h, color):
        for yy in range(max(0, y), min(H, y + h)):
            base = yy * W
            for xx in range(max(0, x), min(W, x + w)):
                i = (base + xx) * 3
                self.px[i:i + 3] = bytes(color)

    def frame(self, x, y, w, h, color, t=2):
        self.rect(x, y, w, t, color)
        self.rect(x, y + h - t, w, t, color)
        self.rect(x, y, t, h, color)
        self.rect(x + w - t, y, t, h, color)

    def line(self, x0, y0, x1, y1, color, t=2):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = round(x0 + (x1 - x0) * s / steps)
            y = round(y0 + (y1 - y0) * s / steps)
            self.rect(x - t // 2, y - t // 2, t, t, color)

    def circle(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, color)

    def polygon(self, pts, color):
        ys = [p[1] for p in pts]
        for yy in range(min(ys), max(ys) + 1):
            nodes = []
            for i in range(len(pts)):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % len(pts)]
                if (y0 <= yy < y1) or (y1 <= yy < y0):
                    nodes.append(round(x0 + (yy - y0) * (x1 - x0) / (y1 - y0)))
            nodes.sort()
            for i in range(0, len(nodes) - 1, 2):
                self.rect(nodes[i], yy, max(1, nodes[i + 1] - nodes[i]), 1, color)

    def text(self, x, y, s, scale=1, color=INK, bold=False):
        cx = x
        for ch in s.upper():
            glyph = FONT.get(ch, FONT["?"]).split()
            for row in range(7):
                for col in range(5):
                    if glyph[row][col] == "1":
                        self.rect(cx + col * scale, y + row * scale, scale, scale, color)
                        if bold:
                            self.rect(cx + col * scale + 1, y + row * scale, scale, scale, color)
            cx += 6 * scale
        return cx

    def wrap(self, x, y, s, chars, scale=1, color=INK, leading=10, bold=False, max_lines=4):
        words = s.upper().split()
        lines = []
        cur = ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if len(trial) <= chars:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        for i, line in enumerate(lines[:max_lines]):
            self.text(x, y + i * leading, line, scale, color, bold)
        return len(lines[:max_lines])


def draw_map(c, x, y, w, h):
    c.rect(x, y, w, h, SKY)
    for lon in range(-150, 181, 30):
        gx = x + round((lon + 180) / 360 * w)
        c.line(gx, y, gx, y + h, (145, 180, 198), 1)
    for lat in range(-60, 76, 30):
        gy = y + round((78 - lat) / 145 * h)
        c.line(x, gy, x + w, gy, (145, 180, 198), 1)
    for continent in CONTINENTS:
        pts = []
        for lon, lat in continent:
            pts.append((x + round((lon + 180) / 360 * w), y + round((78 - lat) / 145 * h)))
        c.polygon(pts, LAND)
        for i in range(len(pts)):
            c.line(pts[i][0], pts[i][1], pts[(i + 1) % len(pts)][0], pts[(i + 1) % len(pts)][1], (52, 96, 66), 1)
    islands = [(95, 5), (102, -2), (110, -7), (119, -3), (131, -4), (138, 36), (141, 40), (-3, 54), (172, -42), (168, -46)]
    for lon, lat in islands:
        ix = x + round((lon + 180) / 360 * w)
        iy = y + round((78 - lat) / 145 * h)
        c.circle(ix, iy, 4, LAND)
    for lon, lat, color in PINS:
        px = x + round((lon + 180) / 360 * w)
        py = y + round((78 - lat) / 145 * h)
        c.circle(px, py, 7, WHITE)
        c.circle(px, py, 5, color)
    c.frame(x, y, w, h, NAVY, 3)
    c.rect(x + 10, y + h - 28, 218, 20, NAVY)
    c.text(x + 16, y + h - 22, "ONE DAY, EVERY REGION", 1, WHITE, True)


def render():
    c = Canvas()
    c.rect(0, 0, W, 14, RED)
    c.rect(0, 14, W, 5, NAVY)
    c.text(28, 30, "SUNDAY 6 DECEMBER 2026", 5, INK, True)
    c.text(30, 76, "THE WORLD IN ONE DAY", 3, RED, True)
    c.text(30, 104, "36 STORIES - WAR, DIPLOMACY, DISASTER, AI, MARKETS AND SPORT", 2, GREY)
    c.rect(842, 28, 154, 92, NAVY)
    c.text(872, 38, "06", 7, WHITE, True)
    c.text(864, 94, "DEC 2026", 2, GOLD, True)
    draw_map(c, 28, 140, 612, 292)
    c.rect(656, 140, 340, 292, WHITE)
    c.frame(656, 140, 340, 292, INK, 3)
    c.rect(656, 140, 340, 34, RED)
    c.text(672, 150, "THE LEAD STORIES", 2, WHITE, True)
    lead_notes = [
        "F-16 loss, oil route at risk",
        "Europe asks Moscow for a date",
        "Eight hostages killed at Reko Diq",
        "Truck fire traps 26 in Fujian",
        "First US military execution since 1961",
    ]
    yy = 190
    for i, lead in enumerate(LEADS):
        c.circle(682, yy + 8, 11, NAVY if i % 2 == 0 else TEAL)
        c.text(679, yy + 5, str(i + 1), 1, WHITE, True)
        c.wrap(704, yy, lead, 24, 2, INK, 18, True, 2)
        c.wrap(704, yy + 24, lead_notes[i], 42, 1, GREY, 10, False, 1)
        yy += 47
        if i < 4:
            c.line(672, yy - 6, 980, yy - 6, (215, 208, 190), 1)
    c.rect(28, 446, 968, 30, INK)
    c.text(42, 455, "AROUND THE WORLD - 36 REPORTED STORIES", 2, WHITE, True)
    c.text(742, 455, "6 DEC 2026", 2, GOLD, True)
    col_w = 320
    row_h = 41
    top = 482
    for idx, (tag, color, headline) in enumerate(STORIES):
        col = idx % 3
        row = idx // 3
        x = 28 + col * (col_w + 4)
        y = top + row * row_h
        if row % 2 == 0:
            c.rect(x, y, col_w, row_h - 2, WHITE)
        else:
            c.rect(x, y, col_w, row_h - 2, (239, 234, 218))
        c.rect(x, y, 5, row_h - 2, color)
        c.text(x + 11, y + 4, str(idx + 1) + " " + tag, 1, color, True)
        c.wrap(x + 11, y + 16, headline, 50, 1, INK, 9, False, 2)
    c.rect(0, 986, W, 38, NAVY)
    c.text(28, 998, "EVENTS HAPPENED OR FIRST REPORTED ON 6 DECEMBER 2026 IN SOME TIME ZONE", 1, WHITE, True)
    c.text(28, 1010, "CLAIMS ARE ATTRIBUTED IN THE HEADLINES - NO SINGLE COUNTRY, NO SINGLE BEAT", 1, SKY)
    return c.px


def png_bytes(pixels):
    raw = bytearray()
    stride = W * 3
    for yy in range(H):
        raw.append(0)
        raw.extend(pixels[yy * stride:(yy + 1) * stride])

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes(render())
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
