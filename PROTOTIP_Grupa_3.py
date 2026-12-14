import py5

STUPCI = 5
REDOVI = 8
SIRINA = 110
VISINA = 105

NOISE = 0.8
PRAG = 0.5

SEED = 1
NOISE_SEED = 202
MRAK = False


def setup():
    py5.size(STUPCI * SIRINA, REDOVI * VISINA)
    py5.rect_mode(py5.CENTER)


def draw():
    if MRAK:
        py5.background(34, 36, 40)  
    else:
        py5.background(198, 226, 138)  

    py5.random_seed(SEED)
    py5.noise_seed(NOISE_SEED)

    stabla = []
    for r in range(REDOVI):
        for s in range(STUPCI):
            n = py5.noise(s * NOISE, r * NOISE)
            if n < PRAG:
                continue

            x = s * SIRINA + SIRINA / 2
            y = r * VISINA + VISINA / 2

            mjera = py5.random(0.85, 1.22)
            deblo_s = 18 * mjera
            deblo_v = 34 * mjera
            krosnja_d = 52 * mjera
            oblik = py5.random_int(0, 2) 

            dan_deblo = (
                py5.random_int(-14, 14),
                py5.random_int(-10, 10),
                py5.random_int(-6, 6),
            )
            dan_krosnja = (
                py5.random_int(-12, 14),
                py5.random_int(-20, 22),
                py5.random_int(-10, 12),
            )
            mrak_krosnja = py5.random_int(10, 24)
            mrak_deblo = py5.random_int(6, 12)

            stabla.append(
                {
                    "x": x,
                    "y": y,
                    "deblo_s": deblo_s,
                    "deblo_v": deblo_v,
                    "krosnja_d": krosnja_d,
                    "oblik": oblik,
                    "dan_deblo": dan_deblo,
                    "dan_krosnja": dan_krosnja,
                    "mrak_krosnja": mrak_krosnja,
                    "mrak_deblo": mrak_deblo,
                }
            )

    py5.no_stroke()
    for stablo in stabla:
        nacrtaj_stablo(stablo)


def nacrtaj_stablo(stablo):
    x = stablo["x"]
    y = stablo["y"]
    deblo_s = stablo["deblo_s"]
    deblo_v = stablo["deblo_v"]
    krosnja_d = stablo["krosnja_d"]
    oblik = stablo["oblik"]

    if MRAK:
        md = stablo["mrak_deblo"]
        mk = stablo["mrak_krosnja"]
        boja_debla = (md, md, md + 2)
        boja_krosnje = (mk, mk, mk + 2)
    else:
        dd = stablo["dan_deblo"]
        dk = stablo["dan_krosnja"]
        boja_debla = (115 + dd[0], 72 + dd[1], 42 + dd[2])
        boja_krosnje = (28 + dk[0], 105 + dk[1], 38 + dk[2])

    
    py5.fill(*boja_debla)
    py5.rect(x, y + krosnja_d * 0.35, deblo_s, deblo_v)

    
    py5.fill(*boja_krosnje)
    ky = y - deblo_v * 0.25

    if oblik == 0:
        py5.circle(x, ky, krosnja_d)
    elif oblik == 1:
        py5.rect(x, ky, krosnja_d, krosnja_d * 0.85)
    else:
        pola = krosnja_d * 0.58
        vis = krosnja_d * 0.95
        py5.triangle(x, ky - vis * 0.55, x - pola, ky + vis * 0.45, x + pola, ky + vis * 0.45)


def key_pressed():
    global MRAK, SEED, NOISE_SEED

    if py5.key == " ":
        MRAK = not MRAK
    elif py5.key in ("\n", "\r") or py5.key_code in (py5.ENTER, py5.RETURN):
        SEED = py5.random_int(1, 999999)
        NOISE_SEED = py5.random_int(1, 999999)


py5.run_sketch()