"""Draws the PWA icons as PNGs with only the standard library.
Yellow field, white speech bubble, Spanish red/yellow and French blue/white/red dots."""
import struct, zlib, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "icons"
BG, WHITE = (255, 216, 77), (255, 255, 255)
DOTS = [(198, 11, 30), (255, 196, 0), (0, 85, 164), (239, 65, 53)]

def png(size, px):
    raw = b"".join(b"\0" + bytes(c for p in px[y*size:(y+1)*size] for c in p) for y in range(size))
    ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    return b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw, 9)) + ch(b"IEND", b"")

def tri(px_, py_, a, b, c):
    s = lambda p, q, r: (p[0] - r[0]) * (q[1] - r[1]) - (q[0] - r[0]) * (p[1] - r[1])
    d1, d2, d3 = s((px_, py_), a, b), s((px_, py_), b, c), s((px_, py_), c, a)
    return not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0))

def draw(size, scale):
    # scale < 1 shrinks the artwork toward the centre (maskable safe zone)
    px = []
    for y in range(size):
        for x in range(size):
            u = ((x + .5) / size - .5) / scale + .5
            v = ((y + .5) / size - .5) / scale + .5
            c = BG
            # bubble: ellipse plus tail at bottom-left
            if ((u - .5) / .36) ** 2 + ((v - .46) / .28) ** 2 <= 1: c = WHITE
            if tri(u, v, (.30, .62), (.46, .70), (.20, .88)): c = WHITE
            for i, d in enumerate(DOTS):
                cx = .29 + i * .14
                if (u - cx) ** 2 + (v - .46) ** 2 <= .052 ** 2: c = d
            px.append(c)
    return png(size, px)

OUT.mkdir(exist_ok=True)
for name, size, scale in [("icon-192.png", 192, 1), ("icon-512.png", 512, 1), ("maskable-512.png", 512, .78), ("apple-touch-icon.png", 180, 1)]:
    (OUT / name).write_bytes(draw(size, scale))
    print("wrote", name)
