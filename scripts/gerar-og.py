#!/usr/bin/env python3
"""Gera a og.jpg (imagem que aparece ao compartilhar o link no WhatsApp).

Ao trocar a edição do evento, ajuste o bloco EVENTO abaixo e rode:
    python3 scripts/gerar-og.py
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

EVENTO = {
    "titulo1": "Encontro de",
    "titulo2": "Empresários",
    "data":    "16 de dezembro",
    "hora":    "19h00",
    "local":   "Sítio Matsumura — Jardim Campinas, Varginha",
    "extra":   "Palestra com Alcione Ribeiro  ·  Coquetel  ·  Networking",
}

W, H = 800, 420
AZUL_CLARO = (147, 197, 253)
AZUL       = (96, 165, 250)
BRANCO     = (246, 249, 255)
CINZA      = (170, 185, 210)

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"


def fonte(peso, tam):
    return ImageFont.truetype(INTER % peso, tam)


# ---- fundo: degradê escuro com um brilho azul no canto superior direito ----
img = Image.new("RGB", (W, H), (8, 13, 26))
px = img.load()
for y in range(H):
    for x in range(W):
        # degradê diagonal suave
        t = (x / W) * 0.55 + (1 - y / H) * 0.45
        base = 8 + 10 * t
        # halo azul vindo do canto superior direito
        d = math.hypot(x - W * 0.92, y - H * 0.08) / (W * 0.75)
        halo = max(0.0, 1 - d) ** 2.2
        px[x, y] = (
            int(min(255, base + 18 * halo)),
            int(min(255, base + 4 + 34 * halo)),
            int(min(255, base + 16 + 78 * halo)),
        )

d = ImageDraw.Draw(img)

# ---- marca (cada pedaço entra logo depois do anterior, com respiro) ----
marca = fonte("Bold", 30)
x = 56
for texto, cor, respiro in (("GED", AZUL_CLARO, 14), ("|", AZUL, 14), ("NEXO", AZUL_CLARO, 0)):
    d.text((x, 44), texto, font=marca, fill=cor)
    x += d.textlength(texto, font=marca) + respiro
d.text((58, 84), "V A R G I N H A", font=fonte("SemiBold", 13), fill=CINZA)

# ---- título ----
d.text((56, 138), EVENTO["titulo1"], font=fonte("Bold", 54), fill=BRANCO)
d.text((56, 196), EVENTO["titulo2"], font=fonte("Bold", 54), fill=AZUL_CLARO)

# ---- risco ----
d.rounded_rectangle([56, 272, 132, 276], radius=2, fill=AZUL)

# ---- data e local ----
dt = f"{EVENTO['data']}  ·  {EVENTO['hora']}"
d.text((56, 298), dt, font=fonte("Bold", 30), fill=BRANCO)
d.text((56, 342), EVENTO["local"], font=fonte("Regular", 18), fill=CINZA)
d.text((56, 374), EVENTO["extra"], font=fonte("SemiBold", 16), fill=AZUL)

img.save(os.path.join(RAIZ, "og.jpg"), "JPEG", quality=92, optimize=True)
print("og.jpg gerada:", img.size)
