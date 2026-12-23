import os

# Beginner Santal 33-inspired recipe; grams sum to exactly 100.0g.
ENTRY = """Santal 33, Kitchen-Table Version (100g, ~20% parfum)
You need: 0.01g scale, amber bottle, gloves. Tare bottle; weigh in: perfumer's alcohol 80.0g; sandalwood oil/Ebanol 7.0g; Atlas cedar 3.0g; methyl ionone (iris) 2.2g; Iso E Super 2.0g; ambroxan 1.8g; leather accord (Suederal) 1.2g; cardamom CO2 0.8g; alpha-ionone (violet) 0.8g; cypriol (papyrus) 0.7g; galaxolide musk 0.5g. Total 100.0g.
1) Dissolve ambroxan in the alcohol in a warm (not hot) water bath. 2) Add woods, musk, leather, papyrus; swirl. Then iris/violet; cardamom last. Cap, shake 1 min. Label with date.
Macerate dark/cool 4 weeks: shake daily week 1, then weekly; smell on a strip at weeks 2 and 4, tweak nothing before week 4. Rest 2 days, coffee-filter if cloudy, bottle. Creamy sandalwood, powdery iris/violet, dry leather-papyrus-cedar, cardamom sparkle.
Patch test first: dab inner elbow, wait 24h; do not use if red/itchy. Flammable: no flame; avoid eyes/broken skin; keep from children."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
