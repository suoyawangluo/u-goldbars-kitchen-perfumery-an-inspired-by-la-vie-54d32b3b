import os

TEXT = """Kitchen La Vie — original inspired-by eau de parfum (30.0g)
Weigh on a 0.1g scale; use cosmetic fragrance oils for leave-on skin.
Top: blackcurrant 0.4g, pear 0.6g
Heart: iris 1.0g, jasmine 0.5g, orange blossom 0.5g
Base: praline 1.0g, vanilla 0.8g, patchouli 0.4g, tonka bean 0.8g
Perfumer's alcohol 24.0g (oils 6.0g = 20%)
1. Tare a dark 50ml spray bottle; add base, heart, then top oils, swirling 30 seconds per layer.
2. Add alcohol slowly, cap, shake 1 minute.
3. Label/date; macerate 14 days in a dark, cool cupboard, shaking daily for 7 days. Rest 2 days, then spray.
Juicy pear-blackcurrant, powdery iris over jasmine/orange blossom, then warm praline-vanilla-tonka over patchouli.
Patch test: dab a drop inside your elbow, wait 24 hours, and don't wear it if skin reddens or itches.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
