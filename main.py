FORMULA = "BR540 home: 30 ml, ~20% (actives 5.9/30 ml). Buy aroma chemicals + 95% perfumer's alcohol from perfumery supplier. Need: 50 ml bottle, pipettes (1 ml=~20 drops). Concentrate ml: Hedione 2.0, Iso E Super 1.3, Ambroxan 1.1 (ambergris), Ethyl Maltol 10% 4.5 (sugar cane), Jasmine grandifl. abs. 10% 1.5, Safraleine 1% 2.5 (saffron), Safranal 1% 0.25, Amberwood F 0.35, Virginia Cedar 0.3, Fir Balsam 10% 1.5, Veramoss 0.1 (oakmoss) (15.4 ml). Warm Ambroxan, Veramoss, Ethyl Maltol, Fir Balsam in 40C bath, clear. Add Iso E Super, Amberwood F, Cedar; swirl. Add Hedione, Jasmine. Add Safranal, Safraleine last. Add 14.6 ml alcohol to 30 ml; cap, shake. Rest sealed, dark 3 wks; shake often; >27C: coolest spot/AC 22C, +1 wk. Chill 24h; filter if cloudy. Ready when blotter smells same wks 2,3. Patch-test elbow 24h (red/itchy: stop, wash); 1-2 sprays, pulse, no rub. Too strong: +2 ml alcohol, rest 7d, retest. Store dark, full, cool; 12mo. Keep from eyes, children, flames; never undiluted on skin."

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")

if __name__ == "__main__":
    main()
