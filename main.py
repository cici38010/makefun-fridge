import os, struct, zlib, math

# The fridge at 3 a.m.: every leftover is awake and watching.
W=H=1024
px=bytearray(W*H*3)
def setp(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(H,y1)):
        for x in range(max(0,x0),min(W,x1)): setp(x,y,c)
def circ(cx,cy,r,c):
    for y in range(cy-r,cy+r):
        for x in range(cx-r,cx+r):
            if (x-cx)**2+(y-cy)**2<=r*r: setp(x,y,c)
def ell(cx,cy,rx,ry,c):
    for y in range(cy-ry,cy+ry):
        for x in range(cx-rx,cx+rx):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: setp(x,y,c)
# dark kitchen
rect(0,0,W,H,(10,12,28))
# fridge body glow
rect(212,72,812,952,(235,242,245))
rect(232,92,792,932,(200,225,235))
# shelves
for y in (360,600,840): rect(232,y,792,y+14,(160,190,205))
# cake pretending untouched (center, big)
ell(512,560,190,60,(255,255,255))
rect(362,430,662,560,(250,200,215))
ell(512,430,150,48,(255,240,245))
circ(512,385,42,(220,30,60))  # cherry
rect(506,330,518,360,(60,120,60))
# cake eyes looking sideways + guilty smile
circ(455,495,26,(255,255,255)); circ(565,495,26,(255,255,255))
circ(468,495,11,(20,20,20)); circ(578,495,11,(20,20,20))
for x in range(480,545): setp(x,535+int(10*math.sin((x-480)/65*math.pi)),(120,60,80))
# bite missing? small notch covered by cherry leaf - add crumbs
for (x,y) in [(350,585),(390,600),(640,590),(680,605)]: circ(x,y,9,(250,200,215))
# milk carton standing guard left
rect(285,180,385,360,(255,255,255)); rect(285,180,385,230,(70,140,220))
circ(320,290,16,(255,255,255)); circ(352,290,16,(255,255,255))
circ(320,290,7,(20,20,20)); circ(352,290,7,(20,20,20))
rect(300,320,372,330,(20,20,20))
# leftovers meeting right: bowl + carrot
ell(680,330,85,34,(240,240,240)); ell(680,318,70,26,(240,160,60))
circ(655,300,13,(255,255,255)); circ(700,300,13,(255,255,255))
circ(655,300,6,(20,20,20)); circ(700,300,6,(20,20,20))
# eggs bottom row watching
for cx in (330,450,570,690):
    ell(cx,760,52,68,(255,250,235))
    circ(cx-18,745,10,(255,255,255)); circ(cx+18,745,10,(255,255,255))
    circ(cx-18,745,5,(20,20,20)); circ(cx+18,745,5,(20,20,20))
# light spill floor
for y in range(952,1024):
    w=int((y-952)*2.2)
    rect(212-w,y,812+w,y+1,(70,80,95))
raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(t,data):
    c=struct.pack(">I",len(data))+t+data
    return c+struct.pack(">I",zlib.crc32(t+data)&0xffffffff)
png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,6))+chunk(b"IEND",b"")
try:
    os.makedirs("/output",exist_ok=True)
    open("/output/entry.png","wb").write(png)
except OSError:
    open("entry.png","wb").write(png)
# Print size for local runs; entry.png is the scored image.
print(len(png))
