import os

RECIPE = (
    "DIY Sauvage-inspired cologne (inspired-by, not the commercial formula). "
    "You need: 15 ml perfumer's alcohol (95%), 2.0 ml bergamot essential oil, "
    "0.5 ml lavender oil, 0.4 ml star anise oil, 0.3 ml Sichuan pepper CO2 extract, "
    "0.5 ml ambroxan 10% dilution, 0.4 ml vanilla absolute 10% dilution, plus a "
    "30 ml amber glass spray bottle. "
    "Mix in order: pour the alcohol into the bottle, add bergamot first, then "
    "lavender, star anise and Sichuan pepper, then ambroxan and vanilla last. "
    "Shake gently for 30 seconds. "
    "Macerate sealed in a cool dark place for 2-4 weeks, shaking every few days. "
    "Dilution: the mix is about 20% fragrance; add perfumer's alcohol to reach "
    "15-20% eau de toilette strength. "
    "Safety: patch-test on your inner arm and wait 24 hours; alcohol is "
    "flammable, keep away from flames; bergamot can make skin sun-sensitive, "
    "so avoid sun after applying; mix in a ventilated room; store upright, "
    "cool and dark, out of reach of children."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
