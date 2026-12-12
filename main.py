import os
ENTRY = "Original BR540-inspired extrait, 30 ml ~20% (actives ~6.0/30). Buy aroma chemicals + 95% perfumer's alcohol (Perfumer's Apprentice); gloves, ventilate, 30 ml spray, pipettes, 0.01 g scale.\nSpine: saffron-jasmine / amberwood-ambergris / fir-cedar-sugar-oakmoss.\nMix ml: Hedione 2.3, Iso E Super 1.0, Amberwood F 0.2, Virginia Cedar 0.2, Jasmine grandifl. abs. 10% 1.2, Fir Balsam 10% 2.4, Safraleine 10% 0.3, Safranal 1% 0.3.\nWeigh g: Ambroxan crystals 1.1, Veramoss 0.65, Ethyl Maltol 0.15. Stocks: 10%=1+9 g alcohol, 1%=0.1+9.9 g.\nWarm crystals + Fir in some alcohol, 40C bath till clear; add woods, Hedione/Jasmine, saffron last. Alcohol to 30 ml; cap, label, shake.\nRest dark, sealed 4 wks, shake weekly; ready when blotter smells same wks 2+4. Chill 24h, filter if cloudy.\nPatch-test elbow 24h; 1-2 sprays pulse, no rub. Too sweet: next batch Maltol 0.10 g. Too dry/mossy: Veramoss 0.5 g. Harsh saffron: rest +2 wks. Store dark/full/cool 12 mo; eyes/children/flames away; never neat."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
