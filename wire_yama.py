"""WebUI 3'un lazer panelini sicak tel (Wire) paneline cevirir.

Kullanim: python3 -I wire_yama.py <orijinal index.html.gz> <cikti index.html.gz>
"""
import gzip
import sys

DEGISIKLIKLER = [
    # etiketler
    ('"CN35":"Laser"', '"CN35":"Wire"'),
    ('"CN84":"Maximum power"', '"CN84":"Max wire power (S)"'),
    ('"CN86":"Test"', '"CN86":"Wire ON"'),
    ('"CN87":"Disable laser"', '"CN87":"Turn wire off"'),
    ('"CN88":"Enable laser for test"', '"CN88":"Heat wire and keep it on"'),
    ('"CN89":"% of max power"', '"CN89":"Wire heat"'),
    ('"CN90":"Laser Test"', '"CN90":"Wire heat"'),
    # sureli test kutusunu kaldir
    ('{id:"test_laser",elements:[{id:"test_laser_duration",type:"number",label:"CN85",'
     'tooltip:"CN85",append:"S114",min:0,value:Je}]},', ''),
    ('Ge.valid&&Je.valid&&Ye.valid', 'Ge.valid&&Ye.valid'),
    # "Wire ON": teli ac ve acik birak (M5 ile kapanir)
    ('const n=["G1 F1",()=>`M3 S${(Number(Ye.current)*Number(Ge.current)/100).toString()}`,'
     '()=>`G4 P${(Number(Je.current)/1e3).toString()}`,"M5 S0"];',
     'const n=[()=>`M3 S${(Number(Ye.current)*Number(Ge.current)/100).toString()}`];'),
]

with gzip.open(sys.argv[1], "rt", encoding="utf-8", newline="") as f:
    sayfa = f.read()

for eski, yeni in DEGISIKLIKLER:
    adet = sayfa.count(eski)
    if adet != 1:
        sys.exit(f"Beklenen 1, bulunan {adet}: {eski[:60]}")
    sayfa = sayfa.replace(eski, yeni)

with open(sys.argv[2], "wb") as f:
    f.write(gzip.compress(sayfa.encode("utf-8"), 9, mtime=0))
print("Yama tamam")
