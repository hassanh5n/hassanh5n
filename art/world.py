"""Draw the profile's two tile maps and party sprites. Run with Python and Pillow."""
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / "assets"

# Palette indices are shared by tiles, so the dusk map doesn't need a second tileset.
COLORS = dict(zip(
    "KVDGglaPpYROrBQbWwTSstFMmUuCXHhAE",
    """28243e 263e45 176252 299963 62c865 9ae86c d4f683 c79462 ebbb75 fbe6a2
       a43d48 f37642 fa5052 285184 369ad9 72dced fffbea c7cddd 573848 965748
       dda069 ffcc94 65359b 9865d7 d7a7fa c44674 ff97ac 416783 66849c 394369
       555e96 192132 fff39b""".split()))
NIGHT = dict(zip("VDGglaPpYROrBQbWwSsCX",
                 """15253f 173c57 166073 308585 51a699 87c9ac 655070 906c83 b59895
                    6b3859 ad5653 cd5066 203062 315599 64adbb d7d2e5 8889b0 694663
                    987382 414369 61608b""".split()))
INK = {c: '#' + h for c, h in COLORS.items()}


def box(x, y, w, h, c):
    draw.rectangle((x, y, x+w-1, y+h-1), INK[c])


def oval(x, y, w, h, c):
    draw.ellipse((x, y, x+w-1, y+h-1), INK[c])


def stamp(x, y, rows, swap=""):
    table = str.maketrans(swap[::2], swap[1::2])
    for j, row in enumerate(rows.split()):
        for i, c in enumerate(row.translate(table)):
            if c != '.':
                draw.point((x+i, y+j), INK[c])


# Variable-width 5 by 7 lettering. Each byte is a column, top bit first.
GLYPHS = {
    '0':'3e5149453e', '1':'427f40', '2':'62495146', '3':'22494936', '4':'1814127f10',
    'O':'3e4141413e', 'U':'3f4040403f',
    'A':'7e0909097e', 'B':'7f49494936', 'C':'3e41414122', 'E':'7f494941',
    'H':'7f0808087f', 'I':'417f41', 'K':'7f08142241', 'L':'7f404040',
    'R':'7f09192946', 'S':'2649494932', 'T':'01017f0101', 'V':'1f2040201f',
    'a':'2054545478','c':'38444428','d':'3844447f','e':'3854545418',
    'g':'0c5252523e','h':'7f040478','i':'7d','k':'7f102844','m':'7c04780478',
    'n':'7c040478','r':'7c080404','s':'48545424','t':'043f4420','u':'3c40407c',
    'v':'1c2040201c','y':'0c50503c','!':'5f',"'":'03','.':'60',' ':'0000',
}


def letters(x, y, words, color='K', size=1, bold=False):
    for char in words:
        for column in bytes.fromhex(GLYPHS[char]):
            for bit in range(7):
                if column & (1 << bit):
                    box(x, y+size*bit, size+int(bold), size, color)
            x += size
        x += size+int(bold)


TREE = """
.........VVVVVV.........
.......VVaaaaalVV.......
.....VVaallllllglVV.....
....VallllggglllgllV....
...ValllglaggllgggggV...
...VllgglllgllgGggGgV...
..VlgggllgggllggGgGggV..
..VlgGggggGlgggGgGgGgV..
.VggGlgGgGggGggggGggGGV.
.VgGgGGgGgggggGgGggGGGV.
.VGgggGggggGgGgGGgGGDGV.
VglgGggGgGgggGGGGGGGDGDV
VgGggGggggggGgGGDDGGDGDV
VgggGlgGggGGgGGDGgDGDDDV
VDGGgggGgGgGGDGGggGGDGDV
VDGgGgGGGDDGGGgGgGGDGGDV
.VGggGGDGGggGggGGDGGGDDV
.VDGDGgGgGGgGDGGDGGDDDV.
.VDGgGGGggGGGDDGGGDGDDV.
..VDDGGGDGGDDGDDDDDDDV..
...VVDDDDDDDDDGDGDDVV...
.....VVVDDDDDDDDVVV.....
........VVVVVVVV........
"""


def tree(x, y):
    oval(x, y+19, 24, 9, 'G')
    box(x+8, y+19, 8, 8, 'K')
    box(x+9, y+21, 6, 5, 'T')
    box(x+10, y+22, 2, 4, 'S')
    stamp(x, y, TREE)


def fence(x, y, n):
    box(x, y+4, 9*n, 6, 'T')
    box(x, y+5, 9*n, 2, 'Y')
    box(x, y+7, 9*n, 2, 's')
    for i in range(n+1):
        stamp(x+9*i-2, y, """
        .TTT.
        TYYYT
        TYspT
        TpsST
        TpsST
        TpsST
        TpsST
        TpsST
        TpsST
        TssST
        TSSST
        .TTT.
        """)


def lab(night):
    # Plaster, brick foundation and inset windows.
    box(41, 25, 82, 36, 'V')
    box(42, 26, 80, 34, 'X')
    box(43, 28, 78, 28, 'w')
    box(45, 35, 74, 20, 'W')
    for x in range(44, 119, 6):
        box(x, 57, 5, 2, 'C')
    for x in (48, 99):
        box(x-1, 37, 17, 16, 'X')
        box(x, 37, 15, 14, 'K')
        for off in (1, 8):
            box(x+off, 38, 6, 12, 'O' if night else 'B')
            box(x+off, 40, 6, 10, 'Y' if night else 'Q')
            box(x+off, 46, 6, 4, 'E' if night else 'b')
            box(x+off+1, 41, 1, 4, 'W')
        box(x-1, 51, 17, 1, 'W')
    box(71, 35, 22, 26, 'X')
    box(73, 36, 18, 25, 'K')
    box(74, 37, 16, 22, 'B')
    box(76, 39, 12, 17, 'Q')
    box(77, 40, 10, 14, 'Y' if night else 'b')
    box(81, 37, 2, 22, 'B')
    box(75, 50, 14, 2, 'K')
    box(70, 60, 24, 4, 'C')
    box(71, 60, 22, 2, 'w')
    # Red tiled roof.
    for row in range(26):
        inset = (25-row)//2
        box(34+inset, 6+row, 96-2*inset, 1, 'K')
        if row:
            box(36+inset, 6+row, 92-2*inset, 1, 'RrOrr'[row%5])
        if row%5 in (1,2,3):
            for x in range(39+inset, 126-inset, 7):
                box(x, 6+row, 1, 1, 'R')
    for y, c in enumerate('KOrRK'):
        box(46, 4+y, 72, 1, c)
    box(35, 31, 94, 3, 'K')
    box(36, 31, 92, 1, 'O')
    for i, c in enumerate('KCwW'):
        box(67+i, 21+i, 30-i*2, 16-i*2, c)
    letters(73, 26, 'LAB', 'B')


HASSAN = """
......KKKK.KK.....
....KKAAAAKAAK....
...KAAHHAAAAAAK...
..KAHHAAHHAAAAAK..
.KAHAAAAAAAAHHAAK.
.KAAAKAAKKAAAAAAK.
KAAKKAKKttKKAAAKK.
.KAKstttttttsKAAK.
.KKKKKKKttKKKKKKK.
.KKwtWtKKKKtWtKtK.
KstKtKtKttKtKtKtsK
KstKtttKttKtttKtsK
.KstKKKttttKKKtsK.
..KsttttTTttttsK..
...KKssttttssKK...
..KORKHHssHHKROK..
..KORHKHKKHHHKOK..
.KROKHAHHHAAHHKOK.
.KRKttKHAHHHKttKK.
..KKssKHAAAHKssK..
...KKKBBBBBBKKK...
....KCBKKKKCBK....
...KKBBK..KBBKK...
...KwwBK..KBwwK...
...KKKKK..KKKKK...
"""


def trainer(x, y, f):
    oval(x-10, y+21, 20, 6, 'P')
    stamp(x-9, y, HASSAN)
    if f == 13:
        for dx in (-5, 3):
            box(x+dx, y+9, 2, 2, 't')
            box(x+dx, y+11, 2, 1, 'K')


def water(f):
    box(209, 0, 65, 112, 'B')
    box(213, 0, 57, 112, 'Q')
    for y in range(-6, 112, 8):
        for x in range(215+(y%16), 259, 16):
            stamp(x, y, '..bbb...bb. bb...bbb...' if (y//8+f//3+x//8)%3 else '...bb...bb. .bb..bbb...')
    for x, y in [(225,12),(243,40),(240,18),(257,94),(231,86),(256,5),(218,49)]:
        if (x+f)%16 < 6:
            stamp(x, y, '.W. WWW .W.' if (x+f)%16 < 3 else 'WWW')
    for x in (206, 268):
        for y in range(0, 112, 8):
            stamp(x,y,'GGgggGGG GggggggG gglggggG ggGggGgG GGggggGG GDPppPGD DSPssPSD DTTTTTTD')
    for x in range(201, 280, 6):
        box(x, 57, 6, 23, 'T')
        box(x, 58, 5, 20, 's')
        box(x, 58, 2, 20, 'Y')
        box(x+4, 58, 1, 20, 'p')
    for y in (51,75):
        box(201,y+3, 78,4,'T')
        box(201,y+4, 78,1,'Y')
        for x in range(201,280,15):
            stamp(x,y,'.TTTT. TYYYYT TYppsT TssssT TSSSST TSssST TSssST .TTTT.')


def world(f, night):
    rng = Random(26)
    box(0, 0, 320, 154, 'l')
    for _ in range(390):
        x, y = rng.randrange(320), rng.randrange(106)
        stamp(x, y, rng.choice(('g.g. .g.g','aa.a','gg','ag..g .ggg.')))
    for x,y,w,h in [(71,48,22,31), (144,0,32,106), (-1,60,322,18)]:
        box(x-1,y-1,w+2,h+2,'p')
        box(x,y,w,h,'Y')
    box(144,59,32,21,'Y')
    box(71,56,22,8,'Y')
    for _ in range(95):
        x,y = rng.randrange(320),rng.randrange(105)
        if 147 < x < 173 or 61 < y < 76:
            stamp(x,y,'pp.p')
    water(f)
    for y in (-19,-5):
        for x in [*range(-8,130,20),179,194,274,294,314]:
            tree(x,y)
    for x in (-6,14,284,304):
        for y in (10,26):
            tree(x,y)
    fence(10,45,3)
    fence(184,44,2)
    fence(280,45,4)
    lab(night)
    for x0,y0 in [(12,83),(44,82),(106,85),(182,87),(181,26),(280,83),(123,45)]:
        for i in range(2):
            for j in range(3):
                bob = int((f//4+j)%2 == 0)
                x,y = x0+j*7+i*3,y0+i*7
                stamp(x+bob,y,'.rr. rEEr .rr.' if i != j else '.WW. WOpW .WW.')
                stamp(x,y+3,'g.G.g .GGG.')
    for x in range(-8,118,20):
        tree(x,93-((x//20)%3)*5)
    for x in (185,274,294,314):
        tree(x,89)
    trainer(159, 44, f)
    # The little field companion anticipates its hop with a crouch.
    hop = [0]*6 + [-1, 2, 4, 5, 4, 2, 0, -1, 0, 0]
    oval(171,67,14,4,'P')
    stamp(171,56-hop[f], '''
    ..DDD...DDDD..
    .DalGD.DalGD..
    ..DggDDggDD...
    ...DDDgDD.....
    ...KKKKKKK....
    ..KalllllgK...
    .KalggggggGK..
    .KlKgggKggGK..
    .KgKgggKggGK.K
    .KggTTggggGKKG
    ..KYYYaagGGGKK
    ...KggKKggKK..
    ...KKK.KKK....''')
    # Leave the first 72 pixels of the panel for the trainer portrait.
    for i,c in enumerate('KWBbBWW'):
        box(i, 101+i, 320-2*i, 77-2*i, c)
    for x in (3,311):
        for y in (104,170):
            stamp(x,y,'KKKKK KbbbK KbWbK KbbbK KKKKK')
    letters(84, 122, "Hi! I'm Hassan.", 'w', 2, True)
    letters(83, 121, "Hi! I'm Hassan.", 'K', 2, True)
    letters(83, 145, "An AI Engineer", 'B' if not night else 'H', 2, True)
    stamp(294,157+(f//4)%2*2,'RRRRRRRRR .rrrrrrr. ..rrrrr.. ...rrr... ....R....')


def save(name, paint, size, frames=16, night=False, scale=4, portrait=None):
    global draw, INK
    palette = COLORS | NIGHT if night else COLORS
    INK = {c: '#'+h for c,h in palette.items()}
    images = []
    for f in range(frames):
        canvas = Image.new("RGB", size)
        draw = ImageDraw.Draw(canvas)
        paint(f)
        frame = canvas.resize(tuple(i*scale for i in size), Image.Resampling.NEAREST)
        if portrait is not None:
            frame.paste(portrait, (9*scale, 107*scale), portrait)
        images.append(frame)
    images[0].save(OUT / (name+".gif"), save_all=True, append_images=images[1:],
                   loop=0, duration=160, optimize=True)



# Original party sprites. Keep faces and moving parts on separate layers.
OWL = """
..KK................KK..
..KOK.....KKKK.....KOK..
..KYOOKKKKssssKKKKOOYK..
...KOYYOOssYYssOOYYOK...
...KKKOYYOsOOsOYYOKKK...
..KSOssKOYYOOYYOKssOSK..
..KSsYYYKKOYYOKKYYYsSK..
.KSsYWWWWYKYYKYWWWWYsSK.
.KSYWWKKWWYKKYWWKKWWYSK.
.KSYWKWKKWYYYYWKWKKWYSK.
.KSYWKKKKWOYYOWKKKKWYSK.
.KSSYWKKWYOrrOYWKKWYSSK.
.KSSsYYYssYOOYssYYYsSSK.
..KSTsssssYYYYsssssTSK..
..KTSTSSsWYYYWWsSSTSTK..
..KSSSTsWWWWWWWWsTSSSK..
.KOSSSKsWYWWWWYWsKSSSOK.
.KOsOSKsYssYYssYsKSOsOK.
.KssSKKsYWWWWWWYsKKSssK.
.KSSK.KTsYsYYsYsTK.KSSK.
.KTK...KTssYYssTK...KTK.
.KK.....KSTTTTSK.....KK.
.......KOOOKKOOOK.......
.......KOKOKKOKOK.......
"""

SPIRIT = """
..KKK.............KKK..
..KmMK...........KMmK..
..KmmMKK..KKK..KKMmmK..
..KmuumMKKmmmKKMmuumK..
..KmUuummmWWWmmmuUumK..
..KmMummmWuuWmmmmuMmK..
.KMmmmmmmuEEummmmmmmMK.
.KmmmmmmmmuuWmmmmmmmmK.
KmmmmWWmmmmmWmmmWWmmmmK
KmmmKKKKmmmmmmmKKKKmmmK
KmWKWWKKmmmmmmmKWWKKWmK
KmmKKKMKmmmmmmmKMKKKmmK
KmmKMMMKmmmKmmmKMMMKmmK
KMuuKKKmmWKWKWmmKKKuuMK
.KMmmmmWWWWWWWWWmmmmMK.
..KMMmmmWWWWWWWmmmMMK..
...KKMMMMmmmmmMMMMKK...
....KmKmMWWWWWmMmKmK...
....KmMKmWWWWWmKMmmK...
.....KKMmWWWWWmMKKK....
......KMmmmmmmmMK......
.......KMmMMMmmK.......
........KKK.KKK........
"""

DINO = """
.........KKKKKKK.......
.......KKalllllgKK.....
......KallggggggggK....
.....KalgggggggGGGDK...
.....KllgKKgggggGGGK...
...KKlagKWWKggggGGGDK..
.KKllgggKWBKggggggGDK..
KlagggggKBBKggllggGDK..
KggKgggggKKggggaggGK...
KggggggggggssggggGD.K..
.KKgggggggggggggGDKKGK.
..KTTKKKKKKgggggGGggDK.
...KuuOOYYggggggGGGDK..
....KKKYYggggggggGGK...
.....KYWYgggggggggGDK..
.....KYWYYgKKgggllGGDK.
....KgYWYYKglKgggagGDK.
....KggYYYKggKgggggGDK.
.....KKssYYKKggGGggGDK.
......KYYYYgggGgggGDK..
.....KgKsssgggGggGDK...
.....KggKKKKKKgggGK....
....KgggK...KggggGK....
....KKKKK...KKKKKKK....
"""


def sparkle(x, y, phase):
    shape = ['W', '.W. WEW .W.', '..W.. ..W.. WWEWW ..W.. ..W..', '.E. EWE .E.']
    if phase%16 < 4:
        stamp(x, y, shape[phase%16])


def owl(x, y, f):
    # The book stays on the ground as the owl takes off.
    stamp(x-2,y+23, """
    .KKKKKKKKKKKKKKKKKKKKKKKKKK.
    KrrrrrrrrrrrrRrrrrrrrrrrrrrK
    KRRREEERRRRRRKSSSSSSSSSSSK.
    KRRREEERRRRRRKYYYYYYYYYYYYK.
    KRRREEERRRRRRKssssssssssssK.
    KrrrrrrrrrrrrRrrrrrrrrrrrrrK
    .KKKKKKKKKKKKKKKKKKKKKKKKKK.
    """)
    y -= [0,0,0,0,0,0,-1,2,4,5,4,2,0,-1,0,0][f]
    if 7 <= f <= 11:
        for side in (-1, 1):
            for dx in range(10):
                height = abs(9-f)*dx//2
                for j,c in enumerate("KOsSYsK"):
                    box(x+12+side*(8+dx),y+12-dx//2+height+j,1,1,c)
    if 7 <= f <= 11:
        folded = OWL.split()
        for i in range(16,22):
            folded[i] = '.....' + folded[i][5:-5] + '.....'
        stamp(x,y,' '.join(folded))
    else:
        stamp(x,y,OWL)
    if f in (4,13):
        for dx in (5,15):
            stamp(x+dx,y+8,'WWWW WWWW KKKK WWWW')


def spirit(x, y, f):
    dy = [0,-1,-2,-3,-3,-3,-2,-1,0,1,2,3,3,3,2,1][f]
    y += dy
    stamp(x-8, y+12-dy//2, """
    ...KKKKK....
    ..KWWmmmK...
    .KWmKKKmK...
    KmMK...K....
    KmMK........
    KmMK......KK
    KmMmKKKKKKmK
    .KmmmmmmmMmK
    ..KKMMMMMMK.
    ....KKKKKK..
    """)
    stamp(x,y,SPIRIT)
    stamp(x-3, y+12, 'WWW... ...WWW .WW...')
    stamp(x+20, y+12, '...WWW WWW... ...WW.')
    for dx, off in [(-12,3),(25,0),(31,11),(-5,9)]:
        sparkle(x+dx, y+off, f+off)
    if f == 12:
        for dx in (3,15):
            stamp(x+dx,y+9,'mmmm mmmm .KK. KmmK mmmm')


def dino(x, y, f):
    dy = [0]*5 + [1]*4 + [0]*7
    sway = [0,0,1,1,2,2,1,1,0,0,-1,-1,-2,-2,-1,-1][f]
    for k in range(13):
        h = 10-k//2
        top = y+11-k*k//20 + k*sway//10
        box(x+19+k, top, 1, h, 'K')
        if k < 12:
            box(x+19+k, top+1, 1, h-2, 'G' if k%3 == 0 else 'g')
    stamp(x, y+dy[f], DINO)
    stamp(x+4+sway, y-7+dy[f], """
    KKKK.......KKKKK
    KalglKK..KKallgK
    .KallggKKallggK.
    .KKllGgKllggGK..
    ...KggGDggGGK...
    ....KKgDgKKK....
    ......KDK.......
    ......KDK.......""")
    if f == 2:
        stamp(x+8, y+4, 'gggg gggg .KK. KggK gggg gggg')


def orbit(f):
    box(0, 0, 100, 60, 'A')
    for x, y in [(5,8), (18,22), (30,9), (40,4), (49,16), (60,12), (95,6), (89,25)]:
        box(x,y,1,1,'W')
        sparkle(x-1,y-1,x+f)
    # Draw the far half of the rings behind the planet.
    for i in range(34):
        box(60+i, 16-i//3, 1, 2, 's')
    oval(67, 3, 20, 19, 'R')
    oval(67, 3, 18, 17, 'O')
    oval(68, 4, 14, 11, 'p')
    for i in range(34):
        box(60+i, 20-i//3, 1, 2, 'Y')
    stamp(14, 11, '..ww.. .wWWw. .WbbW. .WQQW. .wwww. KBwwBK .KrrK.')
    box(16, 18, 2, 2+f%3, 'O')
    box(16, 18, 1, 1+f%3, 'Y')


def routoise(f):
    # A turtle whose shell doubles as a little yellow bus.
    x = 32
    for step in range(3):
        box((f*6+step*32)%96, 43, 10, 2, 'W')
    for i,dx in enumerate((12,17,24,29)):
        stride = (0,1,2,1,0,-1,-2,-1)[(f+i*4)%8]
        stamp(x+dx+stride,38-abs(stride)//2,'KgggK KgggK KgGGK KgGGK KGGGK KaaDK KKKKK')
    y = 19 + int(f%8 < 4)
    stamp(x+7,y, """
    ....KKKKKKKKKKKKKKKKKKK....
    ...KYYYYYYYYYYYYYYYYYYYK...
    ..KYpppppppppppppppppppOK..
    ..KpKKKKKKKKKKKKKKKKKKKOK..
    .KpKBbbWWKbbWWKbbWWKbbWKOK.
    .KYKBbbbWKbbbWKbbbWKbbbKOK.
    .KYKBQbbbKQbbbKQbbbKQbbKOK.
    .KYKBBQbbKBQbbKBQbbKBQbKOK.
    .KYKBBBQQKBBQQKBBQQKBBQKOK.
    .KYKKKKKKKKKKKKKKKKKKKKKOK.
    .KYYYYYYYYYYYYYYYYYYYYYYYOK.
    .KppppppppppppppppppppppOK.
    .KSSSSSSSSSSSSSSSSSSSSSSSK.
    .KppppppppppppppppppppprrK.
    .KOOOOOKKKKKOOOOOOOKKKKKOK.
    ..KKKKKXwwwXKKKKKKKXwwwXKK.
    ...KGGGKwXwKgggggggKwXwKGK.
    ...KgggKwwwKllgggggKwwwKGK.
    ...KgggGKKKgggllggggKKKGK..
    ....KGGGGggggggggggGGGGK...
    .....KYYYYYYYYYYYYYYssK....
    ......KsssssssssssssSK.....
    .......KKKKKKKKKKKKKK......
    """)
    stamp(x,y+8, """
    ....KKKKKKK....
    ..KKalllllgK...
    .KallgggggggK..
    KallgggKKgggGK.
    KlggggKWWKggGK.
    KgggggKWKKggGK.
    KgKgggKKKKggGK.
    KggggggKKggggK.
    .KKKggggguugGK.
    .KggKKgggggGDK.
    ..KYYYYYYYsDK..
    ...KKKKKKKKK...""")
    if f == 9:
        stamp(x+6,y+12,'gggg gggg KKKK gggg')


def bullion(f):
    for i,h in enumerate((4,7,5,10,12,7,10,16,14,20,23,18,21,25,27,23,29)):
        x = 2+i*6
        h += (i+f//2)%4
        color = 'G' if i%4 != 2 else 'r'
        box(x+1,32-h,1,9,color)
        box(x,34-h,3,5,color)
    y = 16 + int(f in (4,5,6,7))
    stamp(32, y, """
    ..KK.......................KK..
    .KWK.......................KWK.
    .KYK.........KKKKK.........KYK.
    KWWK.......KKOYYOOKK.......KWWK
    KYYWK....KKrOYYppOOrKK....KWYYK
    .KsYYKKKKSrOOpppOOOOrSKKKKYYsK.
    .KKsYYYYKSOOppYOOOOrRSKYYYYsKK.
    KSSKKsssKSSOYYYOORRSSSKsssKKSSK
    .KrrSKKKSTSSOYOOOSSSSTSKKKSRrK.
    ..KKRRSTssSSSOOOSSSssSTSRRKK..
    ....KKKSTTTSSSOSSSTTTTSKKK....
    ......KSYWWKKSSSKKWWYSK.......
    ......KSYWWKKSSSKKWWYSK.......
    ......KSSYYKSSSSSKYYSSK.......
    .....KSSSsssssssssssSSSK......
    ....KSSRstttttttttttsRSSK.....
    ....KSRsttKKtttttKKttsRSK.....
    ....KSRsttKKtttttKKttsRSK.....
    ....KSSSsttttYYYttttsSSSK.....
    .....KSSSssssYtYssssSSSK......
    .....KSSSTTTTYYYTTTTSSSK......
    .....KSSSSSTTTTTTTSSSSSK......
    ......KSSSSSTTTTTSSSSSK.......
    .......KSSSSSKKKSSSSSK........
    ........KTTTK...KTTTK.........
    """)
    for i, x in enumerate((40,48)):
        stamp(x,40+int(i == 1 and f in (2,3,6,7))*-2,'KSSSK KTTTK KXHHK KHHHK KKKKK')
    sparkle(29,14,f)
    sparkle(62,9,f+6)


def streams(f):
    for i in range(3):
        x = (f*5 + i*29)%80
        y = 9+i*10
        box(0,y+1,100,1,'B')
        box(x,y+1,11,1,'b')
        stamp(x+10,y-1,'bbbb bWWb bWWb bbbb')


def bytewing(cx, y, f):
    y += (0,1,2,1,0,-1,-2,-1)[f%8]
    # The two wings fold toward the body on the downstroke.
    for side in (-1,1):
        for i in range(14):
            flap = (-5,-3,0,3,6,3,0,-3)[f%8]
            x = cx+side*(7+i)
            top = y+6+(flap-3)*i//10
            h = 13-i//2-(i%4)
            box(x,top,1,h,'K')
            box(x,top+1,1,h-2,'Q')
            box(x,top+1,1,2,'W')
            box(x,top+3,1,2,'b')
    stamp(cx-10, y, """
    ..........KK...KK....
    .......KKKbbKKKQK....
    .....KKWbbQQQQQK.....
    ....KWbbbQQQQQQQK....
    ...KWbbQQQQQQQQBBK...
    ..KWbQQQQQQQQQBBBBK..
    .KWbQKKKQQQQQKKKBBBK.
    .KbQKWWWKKQKKWWWKBBK.
    .KQQKWKKWKWKWKKWKBBK.
    .KBQKWKKWKWKWKKWKBBK.
    .KBBKWWWWKYKWWWWKBBK.
    .KBBQKKKKYOYKKKKQBBK.
    ..KBBQWWWOYOWWWQBBK..
    ..KBBQWWWWOWWWWQBBK..
    ...KBQWWWQQQWWWQBK...
    ...KBQWWWQQQWWWQBK...
    ....KBWWQQQQQWWBK....
    ....KBWWWQQQWWWBK....
    .....KBWWWQWWWBK.....
    ......KBBWWWBBK......
    ......KYYKKKYYK......
    ......KKK...KKK......
    """)


def stage(who, f):
    # Each party member has its own setting and color palette.
    sky, haze, far, near, rim, shade, turf = [
        ('b','W','g','G','D','g','l'),
        ('H','h','M','F','H','M','m'),
        ('A','w','h','H','T','s','p'),
        ('b','W','l','G','H','X','w'),
        ('Y','W','p','s','T','G','l'),
        ('H','b','B','C','K','B','Q')][who]
    box(0,0,100,60,sky)
    if who == 1:
        oval(75,5,15,15,'W')
        oval(72,3,14,14,sky)
        for x,y in [(6,18),(24,4),(68,18),(92,8),(11,11),(56,2),(86,23)]:
            box(x,y,1,1,'W')
            sparkle(x-1,y-1,f+x)
    elif who == 2:
        orbit(f)
    elif who != 5:
        for x,y in [(-7,12),(5,16),(67,9),(90,14)]:
            oval(x+7,y-3,15,9,haze)
            oval(x,y,15,7,haze)
            box(x,y+4,28,3,haze)
    for y,c,shift in [(24,far,0),(31,near,10)]:
        for x in range(-10,115,20):
            oval(x-shift,y+x%7,29,23,c)
    box(0,39,100,21,shade)
    box(0,40,100,5,turf)
    oval(10,40,80,16,rim)
    oval(10,38,80,16,shade)
    oval(12,38,76,14,turf)
    for x,y in [(17,45),(75,42),(82,46),(27,48),(4,54),(86,50),(12,37),(89,37)]:
        stamp(x,y,'G..G .GG.', 'G'+rim)
    oval(32,43,36,6,shade)
    if who == 0:
        owl(38,17,f)
    elif who == 1:
        spirit(39,15,f)
    elif who == 2:
        dino(36,22,f)
    elif who == 3:
        routoise(f)
    elif who == 4:
        bullion(f)
    else:
        streams(f)
        bytewing(50, 18, f)


def route(number, f):
    # A day on the trail, from the forest to the mountain campsite.
    sky, ground = [('b','l'), ('b','Y'), ('t','X'), ('A','H')][number-1]
    box(0, 0, 144, 38, sky)
    box(0, 27, 144, 11, ground)
    if number == 1:
        for x in range(-9,145,17):
            tree(x, x%5-6)
        for x in range(4,144,12):
            stamp(x, 29+x%7, '.rr. rEYr .rr. g.Gg .GG.')
        oval(90, 27, 38, 9, 'g')
        owl(96, 6, f)
    elif number == 2:
        for x in (5,58,96,128):
            oval(x, 3, 13, 9, 'W')
            box(x-6, 8, 26, 4, 'W')
        box(0, 13, 144, 14, 'Q')
        for x in range(-8,144,12):
            stamp(x+f%4, 15+x%8, 'bbb...bb ...bbb..')
            stamp(x, 24+(f//4+x//12)%2, '....WWWW.... WWWWbbbbWWWW')
        oval(87, 29, 44, 6, 'p')
        bytewing(109, 7, f)
    elif number == 3:
        oval(72, 4, 20, 20, 'Y')
        for x in range(0,144,9):
            y = 5+x*7%15
            box(x,y,8,27-y,'H')
            for j in range(y+2,26,4):
                box(x+1,j,2,2,'Y' if (f//8+x+j)%4 else 'X')
                box(x+5,j,2,2,'p')
        box(0,26,144,2,'w')
        box(0,28,144,10,'C')
        for x in range(0,144,12):
            box(x,33,6,1,'W')
        trainer(105,6,f)
    else:
        oval(79,3,12,12,'W')
        oval(76,1,11,11,'A')
        for x in range(3,144,13):
            sparkle(x, x%11, f+x)
        for x, y in [(0,8),(37,2),(62,13),(87,9),(116,6)]:
            for j in range(27-y):
                box(x-j, y+j, 2*j+1, 1, 'w' if j<5 else 'h')
                box(x, y+j, j+1, 1, 'X' if j<5 else 'H')
        oval(87, 29, 40, 6, 'K')
        spirit(96, 6, f)
    for i, c in enumerate('KWB'):
        box(5+i,10+i,58-2*i,18-2*i,c)
    letters(12,15,'ROUTE', 'W')
    letters(46,15,f'{number:02d}', 'Y')


def camp(f):
    box(0,0,320,52,'A')
    oval(237,6,15,15,'Y')
    oval(234,4,14,14,'A')
    rng = Random(41)
    for _ in range(63):
        x,y = rng.randrange(320),rng.randrange(24)
        box(x,y,1,1,'h')
        sparkle(x,y,f+x)
    for x in range(-10,320,21):
        oval(x,20+x%9,46,26,'H')
    box(0,36,320,16,'V')
    for x in (*range(-10,102,19), *range(215,321,19)):
        tree(x,15+x%8)
    oval(113,37,90,13,'G')
    trainer(138,17,f)
    oval(148,39,25,7,'S')
    for x in (150,156,162):
        oval(x,40,8,5,'K')
        oval(x+1,40,6,3,'s')
    for x in range(154,167):
        h = (6-abs(160-x))*2+rng.randrange(4)+(f+x)%4
        for i,c in enumerate('rOY'):
            if h >= i*3:
                box(x,40-h+i*3,1,h-i*3+1,c)
    for i in (0,5,11):
        box(158+(f+i)%7,25-(f+i)%16,1,1,'O')
    owl(177,15,f)


if __name__ == '__main__':
    with Image.open(OUT / "hassan.png") as avatar:
        portrait = avatar.resize((256, 256), Image.Resampling.NEAREST)
    for dark in (False, True):
        save("lab-night" if dark else "lab", lambda f: world(f, dark),
             (320,178), night=dark, portrait=portrait)
    for n, name in enumerate(('lexowl', 'synapsee', 'terravolt', 'routoise', 'bullion', 'bytewing')):
        save(name, lambda f: stage(n, f), (100,60))
    for number in range(1,5):
        save(f'route-{number:02d}', lambda f: route(number, f), (144,38))
    save('camp', camp, (320,52), night=True)
