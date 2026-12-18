"""Ilustrações das opções dos briefings (SVG 160x100, desenhadas para o site da A12).
Para trocar uma ilustração por foto: salve em images/briefing/ e use "foto": "/images/briefing/x.jpg" em FOTOS."""

FOTOS = {"reg_duplo": "/images/briefing/reg-duplo.jpg", "reg_mono": "/images/briefing/reg-mono.jpg", "reg_box": "/images/briefing/reg-box.jpg",
         "tubo_cpvc": "/images/briefing/tubo-cpvc.jpg", "tubo_ppr": "/images/briefing/tubo-ppr.jpg", "tubo_pex": "/images/briefing/tubo-pex.jpg", "tubo_cobre": "/images/briefing/tubo-cobre.jpg"}

# classes extras: cp=CPVC, pp=PPR, cu=cobre, px=PEX, hl=brilho, rf/rq=registro frio/quente
# classes: n=linha azul-marinho, b=branco com contorno, f=água fria, q=água quente, e=esgoto, p=pluvial,
#          el=eletroduto, o=dourado cheio, w=água, t=terreno, s=sombra clara
def L(d, c="n"): return f'<path class="{c}" d="{d}"/>'
def R(x, y, w, h, c="b", r=2): return f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'
def C(x, y, r, c="b"): return f'<circle class="{c}" cx="{x}" cy="{y}" r="{r}"/>'
def T(x, y, s, c="tx"): return f'<text class="{c}" x="{x}" y="{y}">{s}</text>'
CHAO = R(0, 84, 160, 16, "t", 0)
def casa(x=50, y=40, w=60, h=44): return L(f"M{x-8} {y}L{x+w/2} {y-22}L{x+w+8} {y}Z", "b") + R(x, y, w, h, "b", 0)
def caixa(x, y, w=26, h=18): return L(f"M{x+2} {y}H{x+w-2}L{x+w-4} {y+h}H{x+4}Z", "w") + R(x, y-4, w, 4)
def gotas(x, y, n=3, c="f", dx=8, l=5): return "".join(L(f"M{x+i*dx} {y}v{l}M{x+i*dx} {y+l+5}v{l}", c+" fino") for i in range(n))
def onda(x, y, n=4, c="f"): return L(f"M{x} {y}" + "q4 -4 8 0t8 0" * n, c + " fino")
PAREDE = R(0, 0, 160, 100, "s", 0)
RAIO = "M{0} {1}l-8 13h7l-3 11l11 -15h-7l4 -9z"
def raio(x, y): return L(RAIO.format(x, y), "o")
def chuveiro(x, y): return L(f"M{x-12} {y}h24l-4 -7h-16z", "b")
def interrog(): return C(80, 50, 24) + T(80, 60, "?", "tg")
def aparelho(inner, x=52, y=14, w=56, h=70): return CHAO + R(x, y, w, h, "b", 3) + inner

I = {
 "duvida": interrog(),
 "nao": C(80, 50, 24) + L("M63 67L97 33"),
 # ---------- água ----------
 "rede_publica": CHAO + casa(86, 42, 48, 42) + L("M0 92H62V66H86", "f") + R(48, 58, 28, 16) + C(62, 66, 5, "o") + L("M62 66l3 -3"),
 "poco": CHAO + casa(96, 44, 44, 40) + L("M40 100V58H96", "f") + R(32, 72, 16, 28, "s") + L("M32 72V100M48 72V100") + L("M40 100V58H96", "f") + R(30, 64, 20, 8, "o") + onda(26, 97, 2),
 "nascente": L("M0 84L34 30L62 62L84 44L112 84Z", "t") + CHAO + L("M34 50q10 8 6 18t14 16", "f") + L("M54 84H112V66H122", "f") + casa(118, 60, 30, 24),
 "caixa_sup": CHAO + R(40, 44, 80, 40, "b", 0) + R(34, 38, 92, 6, "s") + caixa(64, 18, 34, 20) + L("M80 38V66H58V74M80 66H104V74", "f"),
 "cisterna": R(0, 62, 160, 38, "t", 0) + R(66, 28, 70, 34, "b", 0) + R(60, 23, 82, 5, "s") + caixa(88, 9, 26, 14) + R(14, 70, 42, 22, "w") + L("M50 78H76V16H88", "f") + C(62, 78, 6, "o") + L("M0 66H20V70", "f"),
 "torre": CHAO + casa(88, 48, 46, 36) + L("M30 40L24 84M56 40L62 84M28 58L60 72M58 58L26 72") + caixa(24, 18, 38, 22) + L("M43 40V90H98V70", "f"),
 "press_bomba": CHAO + caixa(16, 26, 34, 26) + L("M33 52V72H62M92 72H140V34", "f") + R(62, 60, 30, 20) + C(77, 70, 6, "o") + C(106, 50, 10) + L("M106 60V72", "f") + chuveiro(140, 34) + gotas(132, 40, 3),
 "press_grav": CHAO + caixa(60, 12, 40, 26) + R(30, 38, 100, 5, "s") + L("M80 38V58H112V62", "f") + chuveiro(112, 69) + gotas(104, 73, 3, l=3),
 # ---------- água quente ----------
 "solar": CHAO + L("M20 62L80 26L140 62Z", "b") + R(34, 62, 92, 22, "b", 0) + L("M88 36L120 55L108 60L78 42Z", "o") + L("M98 39L92 51M109 46L100 56") + R(40, 28, 32, 13, "b", 6) + L("M72 34H84", "q") + C(140, 16, 8, "o") + L("M140 2v4M126 16h4M130 6l3 3M150 6l-3 3"),
 "gas": PAREDE + R(54, 10, 52, 58, "b", 4) + L("M80 26c10 10 8 24 0 26c-8 -2 -10 -10 -4 -16c0 4 4 4 4 -10z", "o") + R(66, 58, 28, 5, "s") + L("M66 68V94", "f") + L("M94 68V94", "q") + L("M80 68V94", "gz"),
 "bomba_calor": CHAO + R(20, 36, 56, 46, "b", 4) + C(42, 59, 16) + L("M42 59l0 -12M42 59l11 6M42 59l-11 6") + L("M64 46h6M64 52h6M64 58h6") + R(100, 18, 32, 64, "b", 12) + L("M76 46H100", "q") + L("M76 72H100", "f"),
 "boiler_eletrico": CHAO + R(60, 12, 40, 72, "b", 14) + raio(84, 36) + L("M36 74H60", "f") + L("M100 24H132", "q"),
 "chuveiro_eletrico": PAREDE + L("M56 10V26H76", "f") + L("M72 22h24l10 14h-40z", "b") + raio(130, 12) + gotas(74, 42, 4, "q", 8, 8),
 "recirc": PAREDE + R(14, 24, 26, 52, "b", 10) + L("M40 34H140V50", "q") + L("M140 34V74H40", "q traco") + C(84, 74, 8, "o") + L("M81 70l7 4l-7 4z") + chuveiro(112, 48) + L("M112 34V41", "q"),
 # ---------- banheiro ----------
 "bacia_acoplada": PAREDE + CHAO + R(62, 22, 32, 28, "b", 3) + L("M60 50H104q0 18 -16 22V84H70V70q-10 -6 -10 -20z", "b") + C(78, 22, 2.5, "o"),
 "bacia_embutida": PAREDE + R(0, 0, 54, 100, "b", 0) + R(16, 12, 26, 38, "s") + L("M29 50V66H54", "e") + R(54, 22, 4, 16, "o") + L("M54 52H108q0 20 -22 20H54z", "b"),
 "bacia_valvula": PAREDE + CHAO + L("M76 0V50", "f") + R(68, 18, 16, 16, "b", 3) + C(76, 26, 4, "o") + L("M56 50H104q0 18 -16 22V84H70V70q-14 -6 -14 -20z", "b"),
 "ducha_parede": PAREDE + L("M20 34H50", "n") + L("M50 28h6v22l-6 -2z", "b") + gotas(62, 44, 5, "f", 9, 8) + C(22, 66, 5, "o"),
 "ducha_teto": PAREDE + R(0, 0, 160, 14, "b", 0) + L("M80 14V24") + R(46, 24, 68, 7, "b") + gotas(52, 38, 8, "f", 8, 12),
 "ducha_manual": PAREDE + L("M60 10V90") + L("M60 22H100", "n") + R(84, 22, 34, 6, "b") + gotas(90, 34, 3, "f", 10, 8) + L("M60 60q-30 30 -24 -10l6 -10") + R(38, 30, 12, 9, "o", 4),
 "ralo_linear": PAREDE + L("M0 70L160 100H0Z", "b") + L("M36 62L124 78", "o gr") + gotas(60, 20, 5, "f", 10, 8),
 # ---------- pontos ----------
 "lava_loucas": aparelho(R(58, 20, 44, 9, "s") + C(96, 24, 2, "o") + C(80, 56, 16) + L("M64 56h32M72 46v20M80 44v24M88 46v20")),
 "geladeira_agua": aparelho(L("M80 8V86") + R(60, 30, 13, 20, "w") + L("M76 44v14M84 44v14") + L("M66 34v6", "f"), 50, 8, 60, 78),
 "filtro": PAREDE + R(62, 16, 36, 50, "b", 5) + C(80, 30, 6, "o") + L("M80 66v8h-8", "n") + L("M62 92h22l2 -14h-26z", "w") + L("M98 28H140", "f"),
 "triturador": PAREDE + L("M20 24H140") + L("M48 24q0 24 20 24h24q20 0 20 -24", "b") + R(66, 48, 28, 34, "o", 5) + L("M94 68H124V92", "e"),
 "maquina_lavar": aparelho(L("M52 32h56") + C(80, 58, 18) + C(80, 58, 13, "w") + C(100, 23, 4, "o") + R(58, 19, 18, 8, "s")),
 "tanque": CHAO + R(0, 0, 160, 84, "s", 0) + L("M46 42H114L108 64H52Z", "b") + R(74, 64, 12, 20) + L("M80 12V24H92V32", "f") + C(80, 24, 4, "o"),
 "banheira": CHAO + R(0, 0, 160, 84, "s", 0) + L("M26 46H134q0 32 -22 34H48q-22 -2 -22 -34z", "b") + onda(40, 42, 5) + L("M122 46V22H108V30") + C(56, 62, 2.5, "o") + C(80, 64, 2.5, "o") + C(104, 62, 2.5, "o"),
 "ducha_hig": PAREDE + C(50, 34, 8, "o") + L("M50 42q0 44 30 34t14 -36") + L("M86 22h18l-4 18h-10z", "b") + gotas(90, 10, 2, "f", 8, 1),
 "gourmet": CHAO + R(10, 48, 140, 36, "b") + L("M10 48H150") + L("M28 48q0 14 12 14h16q12 0 12 -14", "w") + L("M48 48V28H60V34", "n") + R(92, 18, 44, 30, "b") + R(99, 30, 30, 12, "o"),
 "torneira_jardim": CHAO + R(28, 40, 10, 44, "s") + L("M38 52H58V62", "n") + C(48, 48, 5, "o") + gotas(58, 66, 1, "f", 8, 6) + L("M100 84q-2 -22 -14 -28M100 84q0 -28 4 -38M100 84q4 -20 18 -24", "n"),
 "chuveirao": CHAO + L("M56 84V16H92", "n gr") + chuveiro(92, 25) + gotas(84, 32, 3, "f", 8, 10) + R(46, 80, 64, 5, "o"),
 "irrigacao": CHAO + L("M10 92H150M50 92V78M110 92V78", "f") + L("M50 76q-16 -24 -30 -14M50 76q-4 -28 -12 -30M50 76q16 -24 28 -14M110 76q-16 -24 -28 -14M110 76q4 -28 12 -30M110 76q16 -24 30 -14", "f fino") + R(47, 72, 6, 10, "o") + R(107, 72, 6, 10, "o"),
 # ---------- esgoto ----------
 "esg_rede": R(0, 46, 160, 54, "t", 0) + casa(22, 24, 44, 22) + L("M44 46V66H84M108 66L150 74", "e") + R(84, 54, 24, 24) + C(146, 76, 13, "b") + R(84, 46, 76, 6, "s", 0),
 "esg_fossa": R(0, 36, 160, 64, "t", 0) + L("M0 54H14M50 58H62M98 62H110", "e") + R(14, 44, 36, 40) + R(14, 62, 36, 22, "e2") + R(62, 46, 36, 38) + "".join(C(68+i*8, 76-j*7, 2.6, "o") for i in range(4) for j in range(3)) + R(110, 48, 34, 38, "b") + L("M110 58h34M110 68h34M110 78h34", "n traco") + T(32, 30, "fossa") + T(80, 30, "filtro") + T(127, 30, "sumidouro"),
 "esg_ete": R(0, 40, 160, 60, "t", 0) + L("M0 60H26", "e") + R(26, 48, 108, 40, "b", 18) + L("M62 48V88M98 48V88") + R(36, 36, 14, 12) + R(73, 36, 14, 12) + R(110, 36, 14, 12) + L("M134 64H160", "f") + C(72, 74, 3, "w") + C(82, 66, 3, "w") + C(88, 78, 3, "w"),
 # ---------- pluvial ----------
 "calha": CHAO + L("M14 44L70 14L126 44Z", "b") + R(26, 44, 88, 40, "b", 0) + L("M118 42h14v8h-14z", "o") + L("M126 50V90H160", "p") + gotas(34, 2, 2, "p", 12, 4) + gotas(98, 4, 3, "p", 12, 4),
 "platibanda": CHAO + R(24, 20, 112, 64, "b", 0) + L("M36 20V34L118 42V48H126V20", "s") + L("M36 34L114 42") + L("M114 42h12v8h-12z", "o") + L("M120 50V92H160", "p") + gotas(56, 4, 5, "p", 12, 4),
 "laje_ralo": CHAO + R(22, 36, 116, 12, "s") + R(30, 48, 100, 36, "b", 0) + L("M22 36L80 40L138 36", "o") + L("M80 42V92H160", "p") + R(74, 34, 12, 6, "b") + gotas(36, 10, 8, "p", 12, 6),
 "reuso": R(0, 60, 160, 40, "t", 0) + L("M20 28L56 8L92 28Z", "b") + R(28, 28, 56, 32, "b", 0) + L("M92 28V76H104", "p") + R(104, 66, 46, 26, "w") + L("M124 66V44H140V50", "p") + gotas(134, 54, 2, "p", 8, 2),
 "retencao": R(0, 40, 160, 60, "t", 0) + L("M0 52H30", "p") + R(30, 46, 92, 44) + R(30, 64, 92, 26, "w") + L("M122 86H160", "p fino2") + L("M38 64v20M34 80l4 5l4 -5") + R(62, 34, 24, 12),
 # ---------- piscina ----------
 "pisc_conv": R(0, 30, 160, 70, "t", 0) + L("M18 30H142V62L88 76H18Z", "w") + onda(26, 42, 6) + L("M124 20V50M134 20V50M124 34h10M124 42h10"),
 "pisc_inf": L("M0 100V34H104V100Z", "t") + L("M10 34H104V70H10Z", "w") + L("M104 34q10 2 10 14V72", "f") + R(106, 72, 34, 18, "w") + L("M104 30V92") + onda(18, 46, 5) + L("M140 78H152V96H6V52H10", "f fino") + C(132, 18, 8, "o"),
 "pisc_praia": R(0, 30, 160, 70, "t", 0) + L("M14 34H146V74H78V44H14Z", "w") + onda(84, 50, 3) + L("M26 42L40 24L62 42M40 24L34 42") + C(52, 16, 5, "o"),
 "pisc_spa": CHAO + C(80, 46, 34, "b") + C(80, 46, 27, "w") + "".join(C(80+18*a, 46+18*b, 3, "o") for a, b in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, -.7), (.7, -.7), (-.7, .7)]) + onda(68, 47, 1),
 # ---------- passagem de tubulação ----------
 "tub_parede": "".join(R(x - (j % 2) * 16, 2 + j * 16, 30, 14, "b", 1) for j in range(6) for x in range(0, 180, 32)) + R(70, 0, 22, 100, "s", 0) + L("M78 0V100", "f") + L("M86 0V100", "q"),
 "tub_shaft": PAREDE + R(48, 0, 64, 100, "b", 0) + L("M48 0V100M112 0V100") + L("M62 0V100", "e gr") + L("M78 0V100", "f") + L("M88 0V100", "q") + L("M100 0V100", "p") + R(52, 36, 56, 30, "vz"),
 "tub_forro": PAREDE + R(0, 0, 160, 18, "b", 0) + L("M0 60H160") + R(0, 60, 160, 5, "o", 0) + L("M20 18V30M70 18V30M120 18V30M20 46V60M140 18V60") + L("M0 32H160", "f") + L("M0 40H160", "q") + L("M0 50H104V60", "e"),
 "tub_forro_el": PAREDE + R(0, 0, 160, 18, "b", 0) + R(0, 60, 160, 5, "o", 0) + L("M20 18V60M140 18V60") + L("M0 30H160M0 40H80V60", "el") + R(70, 56, 20, 8, "b"),
 "tub_laje": PAREDE + R(0, 34, 160, 30, "b", 0) + "".join(C(12 + i * 24, 58, 2, "n") for i in range(7)) + L("M0 46H96V64M96 46H160", "el") + R(88, 60, 16, 8, "o"),
 "tub_piso": PAREDE + R(0, 62, 160, 38, "t", 0) + R(0, 56, 160, 7, "b", 0) + L("M30 30V80H130V30", "el") + R(24, 22, 12, 14, "b") + R(124, 22, 12, 14, "b"),
 "tub_aparente": PAREDE + L("M0 24H120V100M60 24V62", "el gr") + R(52, 60, 16, 16, "b") + C(120, 24, 5, "o") + R(26, 20, 5, 8, "o") + R(88, 20, 5, 8, "o"),
 # ---------- elétrica ----------
 "ent_aerea": CHAO + L("M28 84V14M16 22H40") + casa(92, 46, 46, 38) + L("M72 84V30") + R(66, 56, 12, 18, "b") + L("M40 22Q56 34 72 30Q84 42 92 48", "el"),
 "ent_sub": R(0, 62, 160, 38, "t", 0) + L("M24 62V10M12 18H36") + casa(92, 32, 46, 30) + R(62, 40, 14, 22, "b") + L("M24 20V82H69V62M69 82H110V62", "el"),
 "tom_min": PAREDE + R(62, 32, 36, 36, "b", 4) + C(72, 50, 2.5, "n") + C(88, 50, 2.5, "n") + C(80, 57, 2.5, "n"),
 "tom_med": PAREDE + "".join(R(x, 34, 32, 32, "b", 4) + C(x+9, 49, 2.3, "n") + C(x+23, 49, 2.3, "n") + C(x+16, 56, 2.3, "n") for x in (42, 86)),
 "tom_alta": PAREDE + "".join(R(x, y, 28, 28, "b", 4) + C(x+8, y+13, 2, "n") + C(x+20, y+13, 2, "n") + C(x+14, y+19, 2, "n") for x in (30, 66, 102) for y in (18, 54)),
 "luz_basica": PAREDE + R(0, 0, 160, 10, "b", 0) + L("M80 18L30 96H130Z", "lz") + R(62, 10, 36, 8, "o"),
 "luz_decor": PAREDE + R(0, 0, 160, 8, "b", 0) + "".join(L(f"M{x} 8V{y}") + L(f"M{x-13} {y+14}q0 -14 13 -14t13 14z", "b") + L(f"M{x-13} {y+14}L{x-24} 98H{x+24}L{x+13} {y+14}Z", "lz") + C(x, y+17, 4, "o") for x, y in ((46, 26), (80, 14), (114, 26))),
 "luz_tecnica": PAREDE + R(14, 6, 132, 5, "b", 1) + "".join(L(f"M{x} 11v5") + L(f"M{x-6} 16h12v10h-12z", "b") + L(f"M{x-5} 26L{x-13} 98H{x+13}L{x+5} 26Z", "lz") for x in (36, 80, 124)),
 "cooktop": R(24, 18, 112, 64, "b", 6) + C(58, 40, 13) + C(58, 40, 7, "o") + C(102, 40, 13) + C(102, 40, 7, "o") + C(70, 72, 2.5, "n") + C(80, 72, 2.5, "n") + C(90, 72, 2.5, "n"),
 "inducao": R(24, 18, 112, 64, "pr", 6) + "".join(C(x, 44, r, "ou") for x in (58, 102) for r in (15, 10, 5)) + L("M66 72h28", "ou"),
 "forno": aparelho(R(44, 30, 72, 40, "s") + R(50, 36, 60, 28, "o") + C(54, 22, 3.5, "n") + C(106, 22, 3.5, "n") + L("M56 56h48"), 36, 14, 88, 64),
 "lava_seca": aparelho(L("M52 32h56") + C(80, 58, 18) + L("M70 52q5 -5 10 0t10 0M70 60q5 -5 10 0t10 0M70 68q5 -5 10 0t10 0", "q fino") + C(62, 23, 4, "o")),
 "secadora": aparelho(L("M52 32h56") + C(80, 58, 18, "s") + L("M72 68q-6 -6 0 -11t0 -11M80 68q-6 -6 0 -11t0 -11M88 68q-6 -6 0 -11t0 -11", "q fino") + C(100, 23, 4, "o")),
 "geladeira": aparelho(L("M80 8V86M50 58H110") + L("M75 24v18M85 24v18"), 50, 8, 60, 78),
 "churrasq": CHAO + R(34, 26, 92, 58) + L("M34 26L56 4H104L126 26Z", "b") + R(46, 42, 68, 26, "s") + L("M50 60q4 -10 8 0t8 0t8 0t8 0t8 0t8 0t8 0", "q") + raio(26, 10),
 "exaustor": PAREDE + R(68, 0, 24, 34) + L("M68 34L38 60H122L92 34Z", "b") + R(38, 60, 84, 8, "o") + L("M58 92v-12M80 92v-12M102 92v-12M55 84l3 -4l3 4M77 84l3 -4l3 4M99 84l3 -4l3 4"),
 "espeto": PAREDE + R(20, 34, 24, 34, "b", 4) + C(32, 51, 6, "o") + L("M44 51H146", "n gr") + R(68, 41, 18, 20, "o", 7) + R(94, 41, 18, 20, "o", 7) + L("M54 86q6 -14 12 0t12 0t12 0t12 0t12 0", "q"),
 "carro_ev": CHAO + L("M50 72V60q2 -6 12 -8l14 -14h34l14 14q16 2 18 10v10z", "b") + L("M80 42H92V52H70ZM97 42h12l9 10H97Z", "w") + C(74, 74, 8) + C(124, 74, 8) + R(10, 26, 22, 48, "b", 4) + raio(22, 36) + L("M32 46q14 0 10 14t10 6", "n"),
 "fv_on": CHAO + L("M10 58L44 18H84L58 58Z", "pr") + L("M22 44H67M32 32H76M50 18L28 58M66 18L44 58", "ou") + R(86, 44, 18, 26) + C(95, 57, 4, "o") + L("M58 50H86M104 56H128", "el") + L("M134 84V20M122 28H146"),
 "fv_off": CHAO + L("M10 58L44 18H84L58 58Z", "pr") + L("M22 44H67M32 32H76M50 18L28 58M66 18L44 58", "ou") + R(94, 34, 46, 40, "b", 4) + R(102, 28, 8, 6, "o") + R(124, 28, 8, 6, "o") + L("M102 48h8M106 44v8M124 48h8") + L("M58 50H94", "el"),
 "fv_hib": CHAO + L("M6 50L34 18H66L46 50Z", "pr") + L("M16 39H53M25 28H60M42 18L24 50", "ou") + R(72, 32, 32, 30, "b", 4) + R(78, 27, 6, 5, "o") + R(92, 27, 6, 5, "o") + L("M78 46h7M91 46h7M94.500 42.500v7") + L("M46 44H72M104 46H128", "el") + L("M136 84V20M124 28H148"),
 "ar_cond": PAREDE + R(30, 18, 100, 32, "b", 6) + L("M40 42h80") + C(118, 28, 2.5, "o") + L("M56 60q-6 8 0 15t0 15M80 60q-6 8 0 15t0 15M104 60q-6 8 0 15t0 15", "f fino"),
}

def piscina_base(): return R(0, 52, 160, 48, "t", 0) + R(10, 58, 86, 26, "w", 2) + onda(18, 68, 4)
def tubo(c): return R(8, 40, 92, 18, c, 3) + L("M12 45H96", "hl") + R(98, 35, 16, 28, c, 3) + L("M114 40H126Q138 40 138 52V92H120V58H114Z", c) + L("M131 60V88", "hl")
I.update({
 "solar_apoio": I["solar"] + L("M58 28l-5 7h4l-2 6l7 -8h-4l2 -5z", "o"),
 "rec_horario": PAREDE + C(80, 50, 32) + "".join(L(f"M{80+28*a:.1f} {50+28*b:.1f}L{80+33*a:.1f} {50+33*b:.1f}") for a, b in [(0, -1), (1, 0), (0, 1), (-1, 0)]) + L("M80 50V28M80 50L96 58", "n gr") + C(80, 50, 3.5, "o"),
 "rec_minuteira": PAREDE + R(56, 20, 48, 60, "b", 6) + C(80, 50, 17, "o") + T(80, 48, "30", "tx") + T(80, 58, "min", "tx"),
 "rec_voz": CHAO + R(64, 28, 32, 56, "b", 14) + C(80, 40, 4, "o") + L("M104 42q8 10 0 20M112 36q14 16 0 32M56 42q-8 10 0 20M48 36q-14 16 0 32"),
 "reg_duplo": PAREDE + L("M80 0V23") + chuveiro(80, 30) + C(58, 68, 11) + C(58, 68, 4, "rf") + C(102, 68, 11) + C(102, 68, 4, "rq"),
 "reg_mono": PAREDE + L("M80 0V23") + chuveiro(80, 30) + C(80, 68, 14) + L("M80 68L104 58", "n gr") + C(80, 68, 4, "o"),
 "reg_box": PAREDE + CHAO + R(112, 4, 5, 80, "w", 0) + L("M42 0V18") + chuveiro(42, 25) + gotas(34, 32, 3, "f", 8, 6) + R(60, 44, 42, 22, "vz") + C(72, 55, 6, "o") + C(90, 55, 6, "o") + T(136, 50, "box"),
 "reg_bancada": PAREDE + CHAO + R(24, 36, 112, 8, "b", 1) + L("M54 36q0 10 12 10h28q12 0 12 -10", "w") + L("M80 36V22H92V28") + R(32, 44, 96, 40, "b", 0) + R(42, 52, 40, 24, "vz") + C(54, 64, 5, "o") + C(70, 64, 5, "o") + L("M104 50V78"),
 "torneira_bancada": PAREDE + R(20, 52, 120, 8, "b", 1) + R(20, 60, 120, 24, "s", 0) + L("M44 52q0 16 14 16h36q14 0 14 -16", "w") + L("M100 52V28H84V36", "n gr") + gotas(84, 42, 1, "f", 8, 4) + R(95, 48, 10, 4, "o"),
 "torneira_parede": PAREDE + R(20, 52, 120, 8, "b", 1) + R(20, 60, 120, 24, "s", 0) + L("M44 52q0 16 14 16h36q14 0 14 -16", "w") + R(66, 12, 28, 12, "o", 3) + L("M80 24V36", "n gr") + gotas(80, 40, 1, "f", 8, 4),
 "pisc_aq_solar": piscina_base() + L("M108 50L146 28V44L116 62Z", "pr") + L("M116 50L140 36M112 56L144 38", "ou") + C(140, 12, 7, "o") + L("M96 72H124V60", "q"),
 "pisc_aq_bomba": piscina_base() + R(108, 36, 42, 38, "b", 4) + C(129, 55, 13) + L("M129 55v-9M129 55l8 5M129 55l-8 5") + L("M96 70H108", "q"),
 "pisc_aq_misto": piscina_base() + L("M102 40L134 22V34L110 50Z", "pr") + C(146, 12, 6, "o") + R(118, 52, 34, 26, "b", 3) + C(135, 65, 8) + L("M96 64H104V48", "q") + L("M96 76H118", "q"),
 "pisc_aq_eletrico": piscina_base() + R(112, 40, 32, 36, "b", 4) + raio(129, 46) + L("M96 70H112", "q"),
 "tubo_cpvc": tubo("cp"), "tubo_ppr": tubo("pp"), "tubo_cobre": tubo("cu"),
 "tubo_pex": L("M8 70Q40 20 78 50T152 34", "px") + L("M10 66Q40 18 78 46T150 30", "hl") + R(2, 62, 14, 16, "o", 3),
})

def svg(chave):
    return f'<svg viewBox="0 0 160 100" aria-hidden="true" focusable="false">{I[chave]}</svg>'
