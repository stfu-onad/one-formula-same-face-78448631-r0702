import os
TEXT = """ONE FORMULA,SAME FACE: paste locks verbatim;change [slots] only
FACE: Mara Voss,34,long oval face,high cheekbones,narrow jaw,low straight brows,deep-set grey-green almond eyes 1 eye-width apart,straight nose/small tip,thin upper/full lower lip,mole left cheek,pores visible,centre-part dark-auburn hair to collarbone.
STYLE+LIGHT: matte gouache,dry-brush grain,ink contours;palette ONLY teal#14555A/ochre#D9A441/bone/rust;soft key upper-left 45° 3800K,teal fill,ochre rim hair-right,teal-grey shadows.
TEMPLATE: [FACE]+[STYLE+LIGHT]+[scene=rainy tram]+[pose=standing,gaze camera]+[wardrobe=teal coat,ochre scarf]+[camera=50mm waist-up];no extra people/text.
3 SCENES:1 rainy tram,teal coat,timetable;2 bakery,rust apron,paper bag;3 night train,ochre sweater,reading.
REUSE: swap FACE block;keep rest.
CHECK pass/fail: eyes exact? mole left? brows/hairline same? key upper-left,rim right? only 4 colours,no neon creep? grain+ink? 5 fingers,ears/teeth clean? Any NO=reject,re-roll unchanged."""
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
