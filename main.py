import math
import os
import struct
import zlib

W = H = 768
pixels = [(255, 242, 224)] * (W * H)

def blend(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        pixels[y * W + x] = color

def ellipse(cx, cy, rx, ry, color):
    x0, x1 = max(0, int(cx-rx)), min(W, int(cx+rx+1))
    y0, y1 = max(0, int(cy-ry)), min(H, int(cy+ry+1))
    for y in range(y0, y1):
        for x in range(x0, x1):
            if ((x-cx)/rx)**2 + ((y-cy)/ry)**2 <= 1:
                blend(x, y, color)

def polygon(points, color):
    minx=max(0,int(min(x for x,y in points))); maxx=min(W-1,int(max(x for x,y in points)))
    miny=max(0,int(min(y for x,y in points))); maxy=min(H-1,int(max(y for x,y in points)))
    for y in range(miny,maxy+1):
        for x in range(minx,maxx+1):
            inside=False; j=len(points)-1
            for i,(xi,yi) in enumerate(points):
                xj,yj=points[j]
                if ((yi>y)!=(yj>y)) and x < (xj-xi)*(y-yi)/(yj-yi+1e-9)+xi: inside=not inside
                j=i
            if inside: blend(x,y,color)

def line(points, color, width=4):
    for (x1,y1),(x2,y2) in zip(points,points[1:]):
        steps=max(1,int(math.hypot(x2-x1,y2-y1)))
        for i in range(steps+1):
            t=i/steps; ellipse(x1+(x2-x1)*t,y1+(y2-y1)*t,width,width,color)

# warm illustrated backdrop
ellipse(384, 390, 345, 315, (255, 218, 177))
ellipse(384, 485, 270, 160, (247, 190, 142))
for x,y,r in [(100,120,26),(660,120,33),(135,630,22),(650,620,24),(210,100,12),(560,90,14)]:
    ellipse(x,y,r,r,(255,236,197))

# floppy ears behind the head
ellipse(220, 355, 128, 205, (137, 83, 62))
ellipse(548, 355, 128, 205, (137, 83, 62))
ellipse(226, 366, 78, 151, (185, 112, 91))
ellipse(542, 366, 78, 151, (185, 112, 91))

# body and white chest
ellipse(384, 650, 205, 175, (184, 116, 77))
ellipse(384, 650, 120, 142, (255, 231, 190))
ellipse(267, 708, 76, 54, (184,116,77)); ellipse(501,708,76,54,(184,116,77))

# huge puppy head and muzzle
ellipse(384, 400, 244, 215, (201, 132, 87))
ellipse(384, 485, 166, 105, (255, 225, 179))
ellipse(384, 382, 210, 185, (214, 147, 99))

# forehead blaze
polygon([(350,210),(418,210),(440,360),(412,425),(384,445),(356,425),(328,360)], (255,236,198))

# eyes with highlights
for cx in (302,466):
    ellipse(cx, 376, 53, 65, (54,39,39))
    ellipse(cx-8, 365, 31, 42, (91,61,51))
    ellipse(cx-17, 348, 14, 18, (255,255,248))
    ellipse(cx+16, 391, 7, 9, (255,235,200))

# muzzle, nose, smile
ellipse(384, 470, 52, 38, (65,42,42))
ellipse(368, 460, 13, 8, (118,78,72))
line([(384,500),(384,524),(365,537)], (83,49,46), 4)
line([(384,524),(403,537)], (83,49,46), 4)
ellipse(345, 526, 34, 18, (249,151,145)); ellipse(423,526,34,18,(249,151,145))

# tiny paws reaching forward
ellipse(285, 620, 62, 45, (214,145,94)); ellipse(483,620,62,45,(214,145,94))
for cx in (270,290,310,468,488,508): ellipse(cx,625,9,14,(126,77,61))

# collar and heart tag
line([(260,548),(320,572),(384,580),(448,572),(508,548)], (92,53,51), 12)
ellipse(384, 594, 22, 22, (255,196,75))
polygon([(384,610),(365,589),(368,578),(384,584),(400,578),(403,589)], (238,109,91))

# subtle whiskers and cheek freckles
for side in (-1,1):
    line([(384+side*35,495),(384+side*120,480)], (137,87,69), 2)
    line([(384+side*35,505),(384+side*125,510)], (137,87,69), 2)
for x,y in [(338,486),(350,500),(430,486),(418,500)]: ellipse(x,y,4,4,(145,84,66))

def write_png(path):
    raw=b''.join(b'\x00'+bytes(sum((list(p) for p in pixels[y*W:(y+1)*W]), [])) for y in range(H))
    def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
    with open(path,'wb') as f: f.write(png)

os.makedirs('/output', exist_ok=True)
write_png('/output/entry.png')
