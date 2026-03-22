#!/usr/bin/env python3
"""Generate a 'Side Eye Chloe' style meme image with exaggerated side-eye."""

from PIL import Image, ImageDraw, ImageFont
import random

random.seed(42)

# Image dimensions (landscape meme format)
WIDTH, HEIGHT = 800, 600

img = Image.new("RGB", (WIDTH, HEIGHT), "#FFFFFF")
draw = ImageDraw.Draw(img)

# --- Background - warm living room gradient ---
for y in range(HEIGHT):
    r = int(250 - y * 0.06)
    g = int(235 - y * 0.09)
    b = int(215 - y * 0.12)
    draw.line([(0, y), (WIDTH, y)], fill=(max(r, 0), max(g, 0), max(b, 0)))

# Couch
draw.rounded_rectangle([30, 300, 770, 570], radius=30, fill=(139, 90, 60))
draw.rounded_rectangle([40, 310, 760, 560], radius=25, fill=(170, 115, 78))
draw.rounded_rectangle([50, 320, 380, 550], radius=20, fill=(180, 125, 88))
draw.rounded_rectangle([390, 320, 750, 550], radius=20, fill=(180, 125, 88))
# Couch back
draw.rounded_rectangle([30, 240, 770, 330], radius=20, fill=(150, 98, 65))

# ============================================================
# LEFT CHILD - the oblivious one talking excitedly
# ============================================================
lcx, lcy = 240, 260

# Body
draw.rounded_rectangle([190, 360, 290, 500], radius=12, fill=(80, 160, 255))

# Neck
draw.rectangle([225, 335, 258, 370], fill=(235, 195, 165))

# Head
draw.ellipse([185, 175, 300, 335], fill=(235, 195, 165))

# Hair - brown bob
hc = (90, 60, 35)
draw.ellipse([178, 165, 305, 270], fill=hc)
draw.ellipse([175, 195, 210, 310], fill=hc)
draw.ellipse([290, 195, 315, 300], fill=hc)
# Bangs
draw.chord([182, 165, 305, 240], 180, 360, fill=hc)

# Eyes - wide open, happy, looking at viewer
ew = (255, 255, 255)
pc = (60, 40, 25)
# Left eye
draw.ellipse([205, 250, 240, 282], fill=ew)
draw.ellipse([203, 248, 242, 284], outline=(40, 25, 10), width=2)
draw.ellipse([216, 258, 232, 274], fill=pc)  # centered pupil
draw.ellipse([222, 261, 228, 267], fill=(255, 255, 255))
# Right eye
draw.ellipse([255, 250, 290, 282], fill=ew)
draw.ellipse([253, 248, 292, 284], outline=(40, 25, 10), width=2)
draw.ellipse([266, 258, 282, 274], fill=pc)
draw.ellipse([272, 261, 278, 267], fill=(255, 255, 255))

# Normal eyebrows
draw.line([(208, 244), (238, 240)], fill=(70, 45, 25), width=3)
draw.line([(258, 240), (288, 244)], fill=(70, 45, 25), width=3)

# Nose
draw.arc([238, 278, 256, 296], 200, 340, fill=(200, 165, 135), width=2)

# Mouth - big open smile (talking)
draw.ellipse([222, 300, 272, 328], fill=(200, 70, 70))
draw.chord([222, 300, 272, 312], 180, 360, fill=(255, 255, 255))  # teeth
draw.ellipse([232, 316, 262, 328], fill=(160, 50, 60))  # tongue

# Arms gesturing
draw.rounded_rectangle([160, 380, 195, 470], radius=8, fill=(235, 195, 165))
draw.rounded_rectangle([285, 370, 320, 460], radius=8, fill=(235, 195, 165))
# Raised hand
draw.ellipse([145, 340, 185, 390], fill=(235, 195, 165))

# Speech lines (talking indicator)
draw.line([(310, 270), (340, 260)], fill=(100, 100, 100), width=2)
draw.line([(310, 280), (345, 280)], fill=(100, 100, 100), width=2)
draw.line([(310, 290), (340, 300)], fill=(100, 100, 100), width=2)

# ============================================================
# RIGHT CHILD - THE SIDE-EYE QUEEN (blonde, suspicious)
# ============================================================
rcx, rcy = 530, 250

# Body
draw.rounded_rectangle([480, 350, 580, 500], radius=12, fill=(255, 100, 130))

# Neck
draw.rectangle([515, 330, 548, 365], fill=(255, 218, 185))

# Head - slightly larger for emphasis
draw.ellipse([460, 165, 600, 335], fill=(255, 218, 185))

# Hair - bright blonde
bc = (245, 215, 95)
bcd = (225, 195, 75)  # darker shade
# Main hair volume
draw.ellipse([452, 152, 608, 265], fill=bc)
# Side hair
draw.ellipse([448, 190, 488, 320], fill=bc)
draw.ellipse([575, 190, 612, 310], fill=bc)
# Bangs - slightly asymmetric
draw.chord([455, 152, 605, 235], 180, 360, fill=bc)
# Hair detail lines
draw.arc([455, 145, 540, 220], 190, 350, fill=bcd, width=2)
draw.arc([500, 142, 600, 215], 190, 350, fill=bcd, width=2)
# Little hair wisp on top
draw.arc([510, 130, 560, 165], 200, 340, fill=bc, width=3)

# ---- THE ICONIC SIDE-EYE ----
# Eyes looking hard to the LEFT (toward other child)
# Make them BIG and expressive

# Left eye - WIDE OPEN, pupils shifted far left
draw.ellipse([483, 240, 525, 278], fill=ew)  # bigger whites
draw.ellipse([480, 237, 528, 281], outline=(40, 25, 10), width=3)
# Pupil HARD LEFT
draw.ellipse([485, 250, 503, 268], fill=pc)
draw.ellipse([489, 253, 495, 259], fill=(255, 255, 255))

# Right eye - also WIDE, pupils shifted far left
draw.ellipse([540, 240, 582, 278], fill=ew)
draw.ellipse([537, 237, 585, 281], outline=(40, 25, 10), width=3)
# Pupil HARD LEFT
draw.ellipse([542, 250, 560, 268], fill=pc)
draw.ellipse([546, 253, 552, 259], fill=(255, 255, 255))

# Eyebrows - one flat, one RAISED (the skeptical look)
# Left eyebrow - slightly furrowed down
draw.line([(484, 235), (526, 230)], fill=(185, 155, 60), width=4)
# Right eyebrow - RAISED HIGH (the suspicious brow)
draw.line([(540, 222), (584, 232)], fill=(185, 155, 60), width=4)

# Nose
draw.arc([518, 278, 542, 300], 200, 340, fill=(225, 185, 155), width=2)

# Mouth - tight-lipped skeptical smirk (not smiling, not frowning)
# Flat line with slight downturn = "really?" expression
draw.line([(507, 308), (555, 305)], fill=(190, 90, 90), width=3)
# Slight downturn on one side
draw.arc([500, 300, 530, 318], 20, 160, fill=(190, 90, 90), width=2)

# Blush spots
for _ in range(80):
    bx = random.randint(472, 498)
    by = random.randint(278, 298)
    draw.ellipse([bx, by, bx + 2, by + 2], fill=(255, 185, 175))
for _ in range(80):
    bx = random.randint(568, 594)
    by = random.randint(278, 298)
    draw.ellipse([bx, by, bx + 2, by + 2], fill=(255, 185, 175))

# Arms crossed (judgmental pose)
draw.rounded_rectangle([460, 380, 490, 470], radius=8, fill=(255, 218, 185))
draw.rounded_rectangle([570, 380, 600, 470], radius=8, fill=(255, 218, 185))
# Crossed arm overlay
draw.rounded_rectangle([485, 400, 575, 425], radius=6, fill=(255, 218, 185))

# ============================================================
# MEME TEXT - bottom, classic Impact-style
# ============================================================
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/freefont/FreeSansBold.ttf", 44)
except Exception:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)

text = 'WHEN SOMEONE ASKS YOU\n"WHAT\'S CLAUDE?"'

# Calculate text position (centered at bottom)
bbox = draw.textbbox((0, 0), text, font=font, align="center")
text_w = bbox[2] - bbox[0]
text_h = bbox[3] - bbox[1]
text_x = (WIDTH - text_w) // 2
text_y = HEIGHT - text_h - 25

# Semi-transparent dark bar behind text for readability
bar_pad = 12
draw.rectangle(
    [0, text_y - bar_pad, WIDTH, HEIGHT],
    fill=(0, 0, 0, 180),
)
# Since we're in RGB mode, use a darkened version
draw.rectangle([0, text_y - bar_pad, WIDTH, HEIGHT], fill=(30, 30, 30))

# Black outline (thick stroke for classic meme look)
outline = 4
for dx in range(-outline, outline + 1):
    for dy in range(-outline, outline + 1):
        if abs(dx) + abs(dy) > 0:
            draw.text(
                (text_x + dx, text_y + dy), text,
                font=font, fill=(0, 0, 0), align="center"
            )

# White text
draw.text((text_x, text_y), text, font=font, fill=(255, 255, 255), align="center")

# Save
output_path = "/home/user/ti83-calculator/side-eye-claude-meme.png"
img.save(output_path, "PNG", quality=95)
print(f"Meme saved to {output_path}")
print(f"Image size: {img.size}")
