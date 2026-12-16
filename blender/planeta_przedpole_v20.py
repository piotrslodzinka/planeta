# PLANETA – strefa 1: PRZEDPOLE · scena 3D dla Godota v20 (Blender 4.2 – 5.x)
#
# v20 (prośba użytkownika 2026-12-16):
#      • anteny satelitarne i dawne maszty zastąpione stacjami nadawczymi (kratownica z panelami nadawczymi, TX_H);
#        czerwone światło na szczycie rysuje gra – pozycje w przedpole_godot.json („transmitters”);
#      • pojazdy na drogach nie są wypalane (VEH_STATIC) – jeżdżą w grze po linii drogi („road” w JSON);
#      • grunt planety szerszy (GROUND_HW) i osobno, kawałki GR_NN z własną teksturą GR_RES – ten sam po bokach i w prześwitach;
#      • nazwy sekcji prawie bez odprysków (SEC_WEAR), reszta farby zużyta jak w v19;
#      • kontenery, zbiorniki i cysterny są błękitne (= do zestrzelenia) – ten kolor nakłada gra, w wypaleniu nic się nie zmienia.
#
# v19: teren w jednym kolorze (decyzja użytkownika 2026-12-15: plansza nie może dominować nad jednostkami powietrznymi).
#      MONO = True: płyty i wszystkie obiekty na ziemi dostają ten sam neutralny szary – granat nakłada gra (baked.gdshader),
#      więc odcień zmienia się bez ponownego wypalania. Bez rdzy, kurzu, zacieków i różnic odcienia. Płyty połyskują, obiekty
#      i farba są matowe. Napisy, pasy dróg i oznaczenia lądowisk: PAINT_K razy jaśniejsze od płyt, z odpryskami jak dotąd.
#      Własny kolor zachowują tylko nazwy sekcji i grunt planety. Drugi kolor w parach pasów (czarny, niebieski) = kolor płyty.
#      Mapa _mat.png: R = farba, G = rodzaj (0 = własny kolor, 0,5 = matowe, 1 = połyskująca płyta), B = światło słońca.
#      Zapis do godot\assets\przedpole_mono; światło wypalone jak w v17 (BAKE_MODE = 'LIGHT').
#
# v18: próba pełnego światła na żywo w grze (decyzja użytkownika: sprawdzić światło jak w podglądzie Blendera).
#      BAKE_MODE = 'PBR': wypalane są same materiały, bez światła – kolor (w .glb), _orm.png (zacienienie szczelin,
#      chropowatość, metal) i _nrm.png (nierówności, przestrzeń styczna). Słońce, niebo, odbicia i lampy placów liczy gra.
#      Zapis do godot\assets\przedpole_live (wersja z wypalonym światłem v17 zostaje nietknięta). BAKE_MODE = 'LIGHT' = jak v17.
# Uruchom: Scripting → Open (ten plik) → Run Script. Blender „zamarznie” na czas wypalania – to normalne (kilkanaście minut).
# Wynik: GODOT_DIR\przedpole.glb (scena 3D) + przedpole_godot.json (obiekty do zniszczenia), wypalone tekstury w OUT_DIR.
#
# v17: połysk na żywo (uwaga użytkownika: brak odbić światła w płytach i głębi jak w podglądzie Blendera).
#      W teksturze tylko światło rozproszone; obok mapa materiału przedpole_ST_NN_mat.png / przedpole_DS_NN_mat.png
#      (R = siła odbicia, G = chropowatość, B = światło słońca). Gra liczy odbicia nieba (city.exr) i błysk słońca na żywo,
#      więc płyty lśnią i zmieniają się, gdy przesuwają się po ekranie. LIVE_GLOSS = False = jak v16.
#      Głębia (decyzja użytkownika: punkty 1 i 3, słońce bez zmian): wgniecenia i drobne rysy na płytach (PANEL_BUMP) +
#      mapa nierówności *_nrm.png dla gry; przetarte, jaśniejsze krawędzie (EDGE_WEAR); większe różnice odcienia (TONE_VAR).
#
# v16: zamiast kafli PNG – eksport sceny 3D do Godota (glTF .glb). Ta sama plansza (ten sam SEED), ale:
#      • oświetlenie i cienie CYCLES wypalone w tekstury (słońce, niebo, lampy placów, odbite światło), więc gra
#        nie liczy ich na telefonie; połysk wypalony z kierunku kamery gry (72°);
#      • plansza statyczna w kawałkach ST_01… (CHUNK_LEN m) – każdy z własną teksturą;
#      • obiekty do zniszczenia osobno, z nazwą mówiącą, czym są: DS_cont_C20_0001 (kontener), DS_veh_truck_003 (pojazd),
#        DS_ship_002 (statek), DS_tank_004 (zbiornik paliwa), DS_fueltruck_005 (cysterna); środek obiektu = jego pozycja;
#        ich cienie rzuca na żywo Godot (DS_SHADOW_IN_BAKE = False), więc po zniszczeniu znikają;
#      • przedpole_godot.json: lista obiektów do zniszczenia z pozycją w osiach Godota.
#      Kafli PNG i map wysokości v16 nie renderuje – do gry HTML służy v15.
#
# Powierzchnia nieznanej, zindustrializowanej militarnie planety (bordowy grunt) pokryta grafitowymi płytami na siatce
# modułów 1,5 m. Płyty stykają się; ostra faza tylko na górnej krawędzi. Numer płyty S#02.P#001 w prawym górnym rogu
# (font Agency FB, kolor ciemniejszy od płyty). Strefa dzieli się na sekcje; na pierwszej płycie sekcji zielony napis
# „SECTION #NN / NICK AREA” i znak „>”.
# v15: słońce wyżej (SUN_DIR, z −0,62 → −1,63) – cienie konstrukcji i statków w grze o połowę krótsze (grywalność).
# v14: mapy wysokości kafli (przedpole_wys_NN.png) – w grze cień statku i myśliwców przesuwa się zależnie od wysokości
#      powierzchni pod nim (kontenery, podniesione płyty bliżej, grunt w prześwitach dalej); domyślnie CYCLES, 64 próbki.
# v13: ciemne napisy płyt (odbijają jak płyta), render 2× ostrzejszy (200 px/m), kamera pochylona 20° (widać boki),
#      płyty podniesione i obniżone, wysokie konstrukcje (kominy, estakady rur, maszty, anteny), detale płyt (śruby, kratki,
#      włazy serwisowe, kanały kablowe), brud w szczelinach i zacieki, osobna warstwa gruntu do paralaksy (prześwity przezroczyste).
# v12: statki (transportowce) na części lądowisk, czasem z wózkiem obsługi; pojazdy na drogach (ciężarówka, łazik,
#      transporter opancerzony) pojedynczo lub w konwoju, na prawym pasie, poza oznaczeniami i połączeniami. Do zniszczenia (info.json).
# v11: FUEL = skład paliwa: pas od wjazdu z pompownią, dystrybutorami i żółtą linią; w głębi zbiorniki (1–4, różne kolory
#      i wysokości, dach z pasem, odpowietrznik, właz, drabina) w betonowym obwałowaniu, z rurociągiem do pompowni,
#      i/lub cysterny samochodowe na stanowiskach. Podtypy: zbiorniki / cysterny / mieszany. Obiekty do zniszczenia w info.json.
# v10.1: płyty z drogą o tym samym obrysie, ułożone jedna za drugą wzdłuż drogi, scalone w jedną (bez zbędnych zakładek); ROAD_MERGE.
# v10: plac kontenerów – kontenery mniejsze o 30%, stoją wzdłuż obwodu (środek placu pusty), wjazd zawsze wolny,
#      różne zagęszczenie placów, podtypy placów: mieszany / same kontenery / same cysterny; ogrodzenie z bramą przy wjeździe.
# v9.3: ramię lampy cienkie, po skosie (wcześniej czarny prostokąt).
# v9.2: lampa placu jako światło punktowe (świeci dookoła z narożnika, cienie kontenerów rozchodzą się promieniście),
#       wysunięta 0,6 m nad plac; stożek (SPOT) nadal dostępny w LAMP_TYPE.
# v9.1: lampa placu świeciła na zewnątrz (od placu) – teraz kierunek liczony wprost, na środek placu.
# v9: STORAGE = plac kontenerów: 5 typów (10/20/40 stóp, skrzynia, kontener-cysterna), w rzędach, część piętrowo (do 3),
#     rzucają cienie; w jednym narożniku placu maszt z lampą – ciepłe, sztuczne światło. Lista kontenerów w info.json
#     (pod przyszłe niszczenie i ulepszenia). Jakość renderu: RENDER_QUALITY ('FAST' / 'HIGH'): w EEVEE ray tracing,
#     odbite światło i miękkie cienie; w CYCLES pełne śledzenie promieni (odbicia kolorów, miękkie cienie), GPU jeśli jest.
# v8: skośne pasy wypełniają cały wypust połączenia (wcześniej tylko prawą część); na końcu drogi przy obiekcie
#     (lądowisko, magazyn, paliwo) płytka-łącznik w rowku między fazami, zachodząca na obie płyty, w żółto-czarną szachownicę.
# v7: drogi wąskie (0,6 m), kręte – od płyty do płyty, z rozwidleniami do obiektów; wypusty połączeń całe w skośne
#     pasy niebiesko-czerwone; lądowiska: zaokrąglone narożniki, żółty okrąg, czerwone H; zużycie farby zależne od
#     miejsca (każdy napis inny); numery płyt w stałym, bardzo ciemnym grafitowym kolorze.
# v6.1: wypust połączenia nie wychodzi poza krawędź płyty (wcześniej przy wąskich płytach powstawały jasne kliny).
# v6: lądowiska – kwadratowe płyty 3×3 m (jedno lądowisko) albo 4 płyty 1,5×1,5 m (cztery lądowiska), bez numeru:
#     żółte narożniki w 4 rogach, okrąg w żółto-czarne skośne pasy, białe H na środku;
#     sieć dróg – główna droga wzdłuż strefy i odgałęzienia do każdego lądowiska, magazynu i stacji paliw:
#     dwa pasy, odcinki z pasami skośnymi (zakaz zatrzymywania), ograniczenia prędkości, strzałki, linie STOP;
#     gdzie droga przechodzi z płyty na płytę – połączenie „na zakładkę” (wypust jednej płyty wchodzi w drugą),
#     obrysowane pasami niebiesko-czerwonymi; numery płyt ciemniejsze od płyt (nie zasłaniają dróg).
# Układ: 1 m = 100 px w grze, ekran ma 9 m szerokości. Oś +Y = kierunek lotu (w obrazku do góry).
import bpy, bmesh, math, random, os, time, json
import numpy as np
from mathutils import Vector, Matrix

# ===================== PARAMETRY =====================
SEED = 1
ENGINE = 'CYCLES'         # 'EEVEE' = szybkie próby, 'CYCLES' = finalne grafiki (pełne śledzenie promieni, wolniej)
RENDER_QUALITY = 'HIGH'   # 'FAST' = jak dotąd; 'HIGH' = EEVEE: ray tracing + odbite światło + miękkie cienie; CYCLES: więcej odbić
SAMPLES = 64              # próbki CYCLES (więcej = mniej szumu, dłużej); odszumianie włączone
USE_GPU = True            # CYCLES: użyj karty graficznej, jeśli Blender ją widzi (OptiX / CUDA / HIP / Metal / oneAPI)
SUN_DIR = (0.6, -0.5, -1.63)   # kierunek słońca (x, y, z); v14: (0.6, -0.5, -0.62) = długie cienie; im większe |z|, tym wyżej słońce i krótsze cienie
SUN_ANGLE = 4.0           # rozmiar słońca w stopniach: więcej = bardziej rozmyte krawędzie cieni (1 = ostre, 8 = bardzo miękkie)
PX_PER_M = 200            # px na metr w renderze (gra: 1 m = 100 jednostek; 200 = ostry obraz na telefonach)
WIDTH = 9.0               # szerokość ekranu gry (m)
SECTIONS = 4              # liczba sekcji w strefie
SEC_LEN = 37.8            # długość sekcji (m) = 54 s lotu
TILE = 18.0               # wysokość jednego kawałka renderu (m)
ONLY_TILES = None         # None = wszystkie; np. [1, 2]
CAM_TILT = 20.0           # pochylenie kamery do przodu (stopnie): widać boki płyt i konstrukcji; 0 = płasko z góry
HEIGHT_MAP = True         # mapa wysokości każdego kafla (przedpole_wys_NN.png, 1/8 rozdzielczości) – w grze cienie statków zależą od tego, nad czym lecą
HEIGHT_RANGE = (-0.3, 3.5)   # zakres wysokości w mapie (m): czarny = dół, biały = góra
GROUND_LAYER = True       # grunt osobno (paralaksa w grze): w kaflach prześwity są przezroczyste + 1 kafel gruntu (przedpole_grunt.png)
RAISE_P = 0.2             # szansa, że zwykła płyta (bez drogi) jest podniesiona
RAISE_H = (0.25, 0.6)     # o ile wyżej (m)
SINK_P = 0.08             # szansa, że zwykła płyta jest obniżona (rów)
SINK_H = 0.12             # o ile niżej (m)
STRUCT_P = 0.35           # szansa na wysoką konstrukcję na zwykłej płycie (komin, estakada rur, stacja nadawcza)
TX_H = (1.7, 2.0)         # v20: wysokość stacji nadawczej (m) – jak wysokie walce (kominy 1,2–2,2); statki lecą na 3,5 m
DETAIL = 1.0              # ilość detali na płytach (śruby, kratki, włazy serwisowe, kanały kablowe); 0 = bez
GRIME = 1.0               # brud w szczelinach i przy krawędziach + zacieki (0 = bez)
EDGE_WEAR = 0.6           # v17: przetarte, jaśniejsze krawędzie płyt i obiektów (0 = bez) – kontrast
TONE_VAR = 0.45           # v17: różnice odcienia między miejscami płyt (v16: 0,25) – kontrast
PANEL_BUMP = 0.35         # v17: wgniecenia i drobne rysy na płytach (0 = gładkie) – w grze łapią światło na żywo

MODULE = 1.5              # moduł siatki płyt (m); ekran = 6 modułów
# rozmiary zwykłych płyt w modułach (szer., wys.) i ich wagi – im większa waga, tym częściej
SIZES = {(3, 2): 0.34, (2, 2): 0.12, (6, 2): 0.07, (4, 2): 0.1, (3, 1): 0.1, (2, 1): 0.1, (1, 1): 0.06, (3, 4): 0.06, (6, 3): 0.05}
FACILITIES = 3            # ile obiektów (lądowisk / magazynów / stacji paliw) w sekcji – do każdego prowadzi droga
LANDING_QUAD = 0.4        # szansa, że lądowisko to 4 małe lądowiska (2×2 płyty 1,5 m) zamiast jednego 3×3 m
GAPS = 0.04               # prześwity: jaka część powierzchni jest bez płyt (bordowy grunt)
GAP_SIZES = [(1, 1), (2, 1), (1, 2), (2, 2), (3, 1), (3, 2)]   # kształty prześwitów w modułach
GAP = 0.0                 # szczelina między płytami (0 = płyty się stykają)
BEVEL_W = 0.04            # ostra faza górnej krawędzi płyty (m, 45°)
PANEL_TOP = 0.2           # grubość płyty nad gruntem (m)

ROAD_W = 0.6              # szerokość drogi (m) – dwa wąskie pasy
ROAD_TURN = 0.3           # jak często droga główna skręca w bok (0 = prosto, 1 = bardzo kręta)
ROAD_MERGE = 10           # płyty z drogą o tym samym obrysie, ułożone jedna za drugą wzdłuż drogi, łączę w jedną (maks. długość w modułach 1,5 m)
END_W = 0.8               # łącznik na końcu drogi (przy lądowisku/obiekcie): długość płytki wzdłuż krawędzi (m); szerokość = 2 fazy
TAB_W, TAB_D = 1.1, 0.25  # połączenie „na zakładkę”: szerokość wypustu u podstawy i jego głębokość (m)
ROAD_ZONES = 0.45         # jaka część długości drogi ma oznaczenia (pasy skośne, prędkość, strzałki)

RUST = 0.8                # ilość rdzy na płytach (0 = brak, 1 = dużo)
DIRT = 1.0                # ilość brudu
SEC_WEAR = -1.0           # v20: to samo dla nazw sekcji (−1 = prawie nowe, 0 = trochę odprysków)
WEAR = 0.2                # podniszczenie farby napisów (0 = nowa, 1 = prawie starta)
LABEL_SIZE = 0.3          # wysokość liter numeru płyty (m) – czytelny, ale mały
SECTION_SIZE = 0.9        # wielkość wiersza SECTION #NN (m); drugi wiersz dopasowany do jego szerokości
SECTION_GAP = 0.06        # odstęp między wierszami (m)
SECTION_MARGIN = (0.35, 0.3)   # odstęp bloku od lewej i dolnej krawędzi płyty (m)
SECTION_SIDES = "L"       # płyta z napisem sekcji: "L" = lewa (jak wzór 01B), "R" = prawa, "LR" = na zmianę

# ---- STORAGE: plac kontenerów ----
CONT_TYPES = {            # typ: (długość, szerokość, wysokość) w m, waga losowania
    'C10': ((0.6, 0.48, 0.5), 0.15), 'C20': ((1.2, 0.48, 0.5), 0.35), 'C40': ((2.4, 0.48, 0.5), 0.2),
    'CRATE': ((0.48, 0.48, 0.4), 0.15), 'TANK': ((1.2, 0.48, 0.5), 0.15)}
CONT_COLS = [(0x9a, 0x4a, 0x22), (0x4f, 0x5a, 0x2e), (0x2c, 0x48, 0x66), (0x6e, 0x1e, 0x1c), (0x6a, 0x6c, 0x70), (0x9c, 0x7a, 0x2a)]
CONT_SCALE = 0.7          # skala kontenerów (1 = wymiary powyżej)
CONT_FILL = (0.55, 1.0)   # zagęszczenie placu: losowane dla każdego placu z tego zakresu (0–1)
YARD_TYPES = {'mix': 0.4, 'containers': 0.4, 'tanks': 0.2}   # podtypy placów: mieszany / same kontenery / same cysterny
YARD_TYPE_SET = {'mix': ['C10', 'C20', 'C40', 'CRATE', 'TANK'], 'containers': ['C10', 'C20', 'C40', 'CRATE'], 'tanks': ['TANK']}
# ---- FUEL: skład paliwa ----
FUEL_TYPES = {'tanks': 0.45, 'trucks': 0.25, 'mix': 0.3}   # podtypy: zbiorniki / cysterny samochodowe / oba
FUEL_TANK_COLS = [(0xc9, 0xc6, 0xbc), (0x9a, 0x9e, 0xa4), (0x8c, 0x3a, 0x2a), (0x5a, 0x62, 0x3a)]   # kolory zbiorników
FUEL_CAB_COLS = [(0xb8, 0x2a, 0x22), (0xc8, 0x9a, 0x22), (0x2c, 0x48, 0x66), (0xd0, 0xd0, 0xcc)]   # kolory kabin cystern
FUEL_TANK_H = (0.5, 0.9)  # wysokość zbiorników (m) – losowana
FUEL_FRONT = 0.85         # pas od strony wjazdu: pompownia i dystrybutory (m)
# ---- życie: statki na lądowiskach, pojazdy na drogach (wszystko do zniszczenia, zapis w info.json) ----
SHIP_P = 0.55             # szansa, że na lądowisku stoi statek
SHIP_COLS = [(0x7a, 0x80, 0x86), (0x4f, 0x5a, 0x2e), (0xc8, 0xc4, 0xb8), (0x5a, 0x4a, 0x3a)]
CART_P = 0.5              # szansa na wózek obsługi obok statku
VEH_STATIC = False        # v20: True = pojazdy stoją na drogach i są wypalone (jak do v19); False = jeżdżą w grze
VEH_P = 0.3               # szansa, że na prostym odcinku drogi stoi pojazd / konwój
VEH_CONVOY = {1: 0.5, 2: 0.3, 3: 0.2}   # ile pojazdów w konwoju
VEH_TYPES = {'truck': 0.45, 'jeep': 0.3, 'apc': 0.25}   # ciężarówka / łazik / transporter opancerzony
VEH_COLS = [(0x4f, 0x5a, 0x2e), (0x8c, 0x7a, 0x52), (0x5c, 0x60, 0x66)]
FENCE = True              # ogrodzenie dookoła placu (z bramą przy wjeździe)
FENCE_H = 0.4             # wysokość ogrodzenia (m)
CONT_STACK = 0.35         # szansa na kontener piętro wyżej (i jeszcze raz na trzecie)
LAMP_H = 2.4              # wysokość masztu z lampą (m)
LAMP_TYPE = 'POINT'       # 'POINT' = świeci dookoła z narożnika (pewne); 'SPOT' = stożek na środek placu (w v9/v9.1 świecił na zewnątrz)
LAMP_POWER = 500          # moc lampy (W)
LAMP_REACH = 0.6          # jak daleko od masztu w stronę środka placu wisi lampa (m)
LAMP_COL = (1.0, 0.7, 0.4)   # ciepłe, sodowe światło
LAMP_SPREAD = 100         # kąt stożka światła (stopnie)
LAMP_TILT = 1.3           # jak stromo w dół świeci lampa (większe = bardziej pod siebie, mniejsze = dalej w głąb placu)

TESTERS = ["Marcus Aurelius", "Kajtoni11", "Aga", "Leo", "Katy Shape", "MJisGOAT", "Jerry Germaniec", "Adam Krówka", "Climat"]
AREAS = ["LANDING AREA", "TRANSPORT", "STORAGE", "FUEL", "DEPOT", "SUPPLY", "RELAY", "CARGO"]   # robocze nazwy obszarów sekcji
AREA_FAC = {"LANDING AREA": "landing", "TRANSPORT": "mix", "STORAGE": "storage", "FUEL": "fuel"}   # obszar → obiekty sekcji

GROUND = (0x4a, 0x12, 0x1c)   # bordowy grunt planety
PANEL = (0x2a, 0x2c, 0x30)    # grafitowe płyty
LABEL_COL = (0x0b, 0x0b, 0x0d)   # numer płyty: stały, bardzo ciemny grafit
SECTION_COL = (0x7c, 0xc4, 0x3e) # zielony, trawiasty napis sekcji (roboczo)
# ---- v19: teren w jednym kolorze ----
MONO = True               # True = płyty i obiekty w jednym kolorze (nakłada go gra); False = kolory jak w v17
NEUTRAL = 0.18            # neutralna szarość w wypaleniu (liniowo); ta sama liczba co „neutral” w baked.gdshader
PAINT_K = 2.0             # ile razy farba (napisy, pasy, lądowiska) jaśniejsza od płyt
EDGE_K = 1.7              # ile razy przetarte krawędzie jaśniejsze od płyt (1 = bez)
SEAM_K = 0.5              # szczeliny, kratki i włazy: ile razy ciemniejsze

HDRI = "city.exr"; HDRI_STRENGTH = 0.3; HDRI_SAT = 0.2
SUN = 3.2
PLATE_FONTS = [r"C:\Windows\Fonts\AGENCYB.TTF", r"C:\Windows\Fonts\AGENCYR.TTF"]   # font numerów płyt: Agency FB (pogrubiony, zwykły)
FONTS = [r"C:\Windows\Fonts\STENCIL.TTF", r"C:\Windows\Fonts\impact.ttf", r"C:\Windows\Fonts\ariblk.ttf", r"C:\Windows\Fonts\arialbd.ttf"]
OUT_DIR = r"C:\Users\Piotr\Desktop\PLANETA\blender\render\przedpole"   # wypalone tekstury (PNG) i przedpole_info.json
# ---- v16: eksport do Godota ----
BAKE_MODE = 'LIGHT'        # v18: 'PBR' = same materiały, światło liczy gra; 'LIGHT' = światło wypalone (jak v17)
GODOT_DIR = r"C:\Users\Piotr\Desktop\PLANETA\godot\assets\przedpole" + ("_live" if BAKE_MODE == 'PBR' else "_mono" if MONO else "")    # tu trafia przedpole.glb i przedpole_godot.json
CHUNK_LEN = 19.0          # długość kawałka planszy statycznej (m); każdy kawałek ma własną teksturę
BAKE_RES = 2048           # tekstura kawałka planszy (px, kwadrat): 2048 ≈ 150 px/m na płytach; 4096 = ostrzej, ale 4× więcej pamięci w telefonie
DS_RES = 2048             # wspólna tekstura obiektów do zniszczenia w jednym kawałku (px)
GROUND_HW = 8.0           # v20: pół szerokości gruntu planety (m); kamera gry widzi u góry ekranu ok. 6,7 m od środka
GR_RES = 1024             # v20: tekstura kawałka gruntu (px)
BAKE_SAMPLES = 128        # próbki CYCLES przy wypalaniu (odszumianie przy wypalaniu nie działa – więcej próbek = mniej szumu)
BAKE_MARGIN = 4           # zakładka kolorów poza wyspami UV (px) – bez niej na krawędziach widać szwy
UV_MARGIN = 0.0008        # odstęp między wyspami UV
BAKE_GLOSSY = True        # połysk (metal płyt) wypalony z kierunku kamery gry; False = tylko światło rozproszone (ciemniej)
LIVE_GLOSS = True         # v17: połysk liczy gra na żywo (odbicia nieba i błysk słońca zmieniają się z ruchem) – w teksturze tylko
                          #      światło rozproszone + osobna mapa materiału *_mat.png (siła odbicia, chropowatość, słońce)
GLOSS_GAIN = 1.0          # mnożnik siły odbić zapisanej w mapie materiału
GAME_CAM = (25.0, 72.0)   # kamera gry: wysokość (m), pochylenie (stopnie od poziomu) – do wypalenia połysku
DS_SHADOW_IN_BAKE = False # True = cienie obiektów do zniszczenia wypalone w planszy (zostają po zniszczeniu)
ONLY_CHUNKS = None        # None = wszystkie; np. [1, 2] = szybka próba
JPEG_QUALITY = 90         # jakość tekstur w .glb (JPEG)
# =====================================================
import sys, tempfile
_ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
TEST = "--test" in _ARGS                                               # próba bez okna: blender -b --python ten_plik.py -- --test
if TEST:
    OUT_DIR = GODOT_DIR = next((a[6:] for a in _ARGS if a.startswith("--out=")), os.path.join(tempfile.gettempdir(), "planeta_v20_test"))
    BAKE_RES, DS_RES, GR_RES, BAKE_SAMPLES, ONLY_CHUNKS, USE_GPU = 512, 256, 256, 4, [1], False
    if "--all" in _ARGS:                                               # cała plansza, nadal szybko (mało próbek)
        BAKE_RES, DS_RES, GR_RES, BAKE_SAMPLES, ONLY_CHUNKS = 1024, 512, 512, 16, None
    for a in _ARGS:                                                    # v20: próba wybranych kawałków, np. --chunks=5,6
        if a.startswith("--chunks="):
            ONLY_CHUNKS = [int(q) for q in a[9:].split(",")]; BAKE_RES, DS_RES, GR_RES, BAKE_SAMPLES, USE_GPU = 2048, 1024, 1024, 32, True

rnd = random.Random(SEED)
scn = bpy.context.scene
ZONE_LEN = SECTIONS * SEC_LEN
COS_T, SIN_T = math.cos(math.radians(CAM_TILT)), math.sin(math.radians(CAM_TILT))
TILE_G = TILE / COS_T                                              # ile metrów gruntu mieści kafel przy pochylonej kamerze
N_TILES = math.ceil(ZONE_LEN / TILE_G)
Y_END = N_TILES * TILE_G + 3.0
HW = WIDTH / 2

coll = bpy.data.collections.get("Planeta")
if coll:
    for ob in list(coll.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
else:
    coll = bpy.data.collections.new("Planeta")
    scn.collection.children.link(coll)
old = bpy.data.collections.get("Statek")
if old:
    old.hide_render = True; old.hide_viewport = True
for d in (bpy.data.meshes, bpy.data.curves):
    for it in list(d):
        if it.users == 0:
            d.remove(it)

def gray(k=1.0):
    return (NEUTRAL * k, NEUTRAL * k, NEUTRAL * k, 1.0)

def lin(c):
    def f(v):
        v = v / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return (f(c[0]), f(c[1]), f(c[2]), 1.0)

def set_in(node, names, val):
    for n in names:
        if n in node.inputs:
            node.inputs[n].default_value = val
            return True
    return False

def new_mat(name):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree, m.node_tree.nodes.get("Principled BSDF")

def mix_node(nt, blend='MIX'):
    try:
        n = nt.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'; n.blend_type = blend
        return n.inputs[0], n.inputs[6], n.inputs[7], n.outputs[2]
    except Exception:
        n = nt.nodes.new('ShaderNodeMixRGB'); n.blend_type = blend
        return n.inputs[0], n.inputs[1], n.inputs[2], n.outputs[0]

def noise_mask(nt, tc, scale, detail, p0, p1):
    nz = nt.nodes.new('ShaderNodeTexNoise'); set_in(nz, ["Scale"], scale); set_in(nz, ["Detail"], detail); set_in(nz, ["Roughness"], 0.65)
    nt.links.new(tc.outputs['Object'] if hasattr(tc, 'outputs') else tc, nz.inputs['Vector'])
    rp = nt.nodes.new('ShaderNodeValToRGB')
    rp.color_ramp.elements[0].position = p0; rp.color_ramp.elements[1].position = p1
    nt.links.new(nz.outputs['Fac'], rp.inputs['Fac'])
    return rp.outputs['Color']

def panel_material(name, col, gloss=False):
    """grafit + rzadkie plamy rdzy i brudu; delikatne różnice odcienia"""
    m, nt, b = new_mat(name)
    set_in(b, ["Metallic"], 0.0 if MONO else 0.55); set_in(b, ["Roughness"], 0.5)
    m["PL_klasa"] = 1.0 if gloss else 0.5
    tc = nt.nodes.new('ShaderNodeTexCoord')
    base = nt.nodes.new('ShaderNodeRGB'); base.outputs[0].default_value = gray() if MONO else lin(col)
    tone = noise_mask(nt, tc, 0.12, 2.0, 0.3, 0.75)                 # łagodne różnice odcienia na dużej przestrzeni
    f0, A0, B0, o0 = mix_node(nt, 'MULTIPLY'); f0.default_value = 0.0 if MONO else TONE_VAR
    nt.links.new(base.outputs[0], A0); nt.links.new(tone, B0)
    rust = noise_mask(nt, tc, 1.4, 8.0, 0.78 - 0.14 * RUST, 0.84 - 0.14 * RUST)   # rzadkie plamy rdzy
    f1, A1, B1, o1 = mix_node(nt); B1.default_value = lin((0x6e, 0x36, 0x1c))
    nt.links.new(o0, A1); nt.links.new(rust, f1)
    dirt = noise_mask(nt, tc, 5.0, 10.0, 0.74 - 0.14 * DIRT, 0.86 - 0.14 * DIRT)  # brud
    f2, A2, B2, o2 = mix_node(nt); B2.default_value = lin((0x1a, 0x18, 0x18))
    nt.links.new(o1, A2); nt.links.new(dirt, f2)
    f2.default_value = 0.0
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = 0.6
    nt.links.new(dirt, mul.inputs[0]); nt.links.new(mul.outputs[0], f2)
    out_c = base.outputs[0] if MONO else o2
    if GRIME > 0 and not MONO:
        try:                                                            # v13: zacieki (pionowe smugi) i brud w szczelinach (AO)
            mp = nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])
            mp.inputs['Scale'].default_value = (9.0, 0.7, 1.0)
            streak = noise_mask(nt, mp.outputs['Vector'], 2.5, 6.0, 0.55, 0.8)
            f3, A3, B3, o3 = mix_node(nt); B3.default_value = lin((0x16, 0x15, 0x14))
            ms = nt.nodes.new('ShaderNodeMath'); ms.operation = 'MULTIPLY'; ms.inputs[1].default_value = 0.35 * GRIME
            nt.links.new(streak, ms.inputs[0]); nt.links.new(ms.outputs[0], f3); nt.links.new(out_c, A3); out_c = o3
            ao = nt.nodes.new('ShaderNodeAmbientOcclusion'); set_in(ao, ["Distance"], 0.25)
            inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
            nt.links.new(ao.outputs['AO'], inv.inputs[1])
            ma = nt.nodes.new('ShaderNodeMath'); ma.operation = 'MULTIPLY'; ma.inputs[1].default_value = 1.4 * GRIME; ma.use_clamp = True
            nt.links.new(inv.outputs[0], ma.inputs[0])
            f4, A4, B4, o4 = mix_node(nt); B4.default_value = lin((0x0c, 0x0b, 0x0b))
            nt.links.new(ma.outputs[0], f4); nt.links.new(out_c, A4); out_c = o4
        except Exception as e:
            print("GALAXY: brud – pomijam:", e)
    nrm = None
    if EDGE_WEAR > 0 or PANEL_BUMP > 0:
        try:                                                            # v17: przetarte, jaśniejsze krawędzie (zaokrąglenie w CYCLES)
            bv = nt.nodes.new('ShaderNodeBevel'); set_in(bv, ["Radius"], 0.015); bv.samples = 8
            geo = nt.nodes.new('ShaderNodeNewGeometry')
            dt = nt.nodes.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'
            nt.links.new(bv.outputs['Normal'], dt.inputs[0]); nt.links.new(geo.outputs['Normal'], dt.inputs[1])
            ed = nt.nodes.new('ShaderNodeMath'); ed.operation = 'MULTIPLY_ADD'; ed.use_clamp = True
            ed.inputs[1].default_value = -25.0; ed.inputs[2].default_value = 25.0      # (1 − dot) · 25
            nt.links.new(dt.outputs['Value'], ed.inputs[0])
            ew = nt.nodes.new('ShaderNodeMath'); ew.operation = 'MULTIPLY'; ew.inputs[1].default_value = EDGE_WEAR; ew.use_clamp = True
            nt.links.new(ed.outputs[0], ew.inputs[0])
            f5, A5, B5, o5 = mix_node(nt); B5.default_value = gray(EDGE_K) if MONO else lin(shade(col, 2.6))
            nt.links.new(ew.outputs[0], f5); nt.links.new(out_c, A5); out_c = o5
            nrm = bv.outputs['Normal']
            if PANEL_BUMP > 0:                                          # v17: wgniecenia i drobne rysy – łapią światło w grze
                dent = nt.nodes.new('ShaderNodeTexNoise'); set_in(dent, ["Scale"], 2.2); set_in(dent, ["Detail"], 3.0)
                nt.links.new(tc.outputs['Object'], dent.inputs['Vector'])
                mp2 = nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'], mp2.inputs['Vector'])
                mp2.inputs['Scale'].default_value = (40.0, 3.0, 40.0)
                scr = nt.nodes.new('ShaderNodeTexNoise'); set_in(scr, ["Scale"], 6.0); set_in(scr, ["Detail"], 2.0)
                nt.links.new(mp2.outputs['Vector'], scr.inputs['Vector'])
                hs = nt.nodes.new('ShaderNodeMath'); hs.operation = 'MULTIPLY_ADD'; hs.inputs[1].default_value = 0.25
                nt.links.new(scr.outputs['Fac'], hs.inputs[0]); nt.links.new(dent.outputs['Fac'], hs.inputs[2])
                bp = nt.nodes.new('ShaderNodeBump'); set_in(bp, ["Strength"], PANEL_BUMP); set_in(bp, ["Distance"], 0.02)
                nt.links.new(hs.outputs[0], bp.inputs['Height']); nt.links.new(bv.outputs['Normal'], bp.inputs['Normal'])
                nrm = bp.outputs['Normal']
            nt.links.new(nrm, b.inputs['Normal'])
        except Exception as e:
            print("PLANETA: krawędzie / wgniecenia – pomijam:", e)
    nt.links.new(out_c, b.inputs['Base Color'])
    rr = nt.nodes.new('ShaderNodeMath'); rr.operation = 'ADD'; rr.inputs[1].default_value = 0.5   # rdza matowa
    if not MONO:
        nt.links.new(rust, rr.inputs[0]); nt.links.new(rr.outputs[0], b.inputs['Roughness'])
    return m

def paint_material(name, col, under, metal=0.2, rough=0.75, wear=WEAR):
    """farba napisów: odpryski i przetarcia odsłaniają płytę"""
    m, nt, b = new_mat(name)
    set_in(b, ["Metallic"], 0.0 if MONO else metal); set_in(b, ["Roughness"], rough)
    m["PL_klasa"] = 0.5
    tc = nt.nodes.new('ShaderNodeNewGeometry').outputs['Position']   # współrzędne świata – każdy napis zużyty inaczej
    chips = noise_mask(nt, tc, 26.0, 12.0, 0.38 + 0.12 * wear, 0.44 + 0.12 * wear)
    worn = noise_mask(nt, tc, 2.2, 4.0, max(0.0, 0.25 + 0.3 * wear), max(0.05, 0.5 + 0.3 * wear))
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
    nt.links.new(chips, mul.inputs[0]); nt.links.new(worn, mul.inputs[1])
    f, A, B, out = mix_node(nt); A.default_value = lin(under); B.default_value = lin(col)
    if MONO:
        A.default_value = gray()
        if name != "PL_sekcja":                                        # nazwy sekcji zostają w swoim kolorze
            B.default_value = gray(PAINT_K)
    mul.name = "PL_farba"
    nt.links.new(mul.outputs[0], f); nt.links.new(out, b.inputs['Base Color'])
    return m

def plain_material(name, col, metal=0.0, rough=0.9):
    m, nt, b = new_mat(name)
    own = not MONO or name in ("PL_grunt", "PL_kamien")               # planeta zostaje w swoim kolorze
    m["PL_klasa"] = 0.0 if own else 0.5
    if not own:
        set_in(b, ["Base Color"], gray(SEAM_K if name == "PL_szczelina" else 1.0)); set_in(b, ["Metallic"], 0.0)
        set_in(b, ["Roughness"], 0.9)
        return m
    set_in(b, ["Base Color"], lin(col)); set_in(b, ["Metallic"], metal); set_in(b, ["Roughness"], rough)
    return m

def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)

MATS = {
    'ground': plain_material("PL_grunt", GROUND, 0.0, 0.95),
    'p0': panel_material("PL_plyta_0", shade(PANEL, 0.92), gloss=True),
    'p1': panel_material("PL_plyta_1", PANEL, gloss=True),
    'p2': panel_material("PL_plyta_2", shade(PANEL, 1.08), gloss=True),
    'label': paint_material("PL_napis", LABEL_COL, PANEL, 0.55, 0.5),   # v13: odbija jak płyta, więc ciemniejszy kolor = ciemniejszy napis
    'mk_hr': paint_material("PL_znak_H", (0xb0, 0x26, 0x22), PANEL),
    'section': paint_material("PL_sekcja", SECTION_COL, PANEL, wear=SEC_WEAR),
    'mk_y': paint_material("PL_znak_zolty", (0xc2, 0x9c, 0x32), PANEL),
    'mk_w': paint_material("PL_znak_bialy", (0xb4, 0xb4, 0xae), PANEL),
    'mk_r': paint_material("PL_znak_czerwony", (0x9c, 0x2c, 0x24), PANEL),
    'mk_b': paint_material("PL_znak_niebieski", (0x2c, 0x5a, 0xb4), PANEL),
    'mk_k': paint_material("PL_znak_czarny", (0x14, 0x14, 0x16), PANEL),
    'seam': plain_material("PL_szczelina", (0x12, 0x12, 0x14), 0.2, 0.8),
    'metal': plain_material("PL_metal", (0x55, 0x58, 0x5e), 0.85, 0.35),
    'rock': plain_material("PL_kamien", shade(GROUND, 0.7), 0.0, 0.9),
    'cdark': plain_material("PL_kontener_okucia", (0x1c, 0x1d, 0x20), 0.7, 0.5),
    'crate': panel_material("PL_skrzynia", (0x4a, 0x50, 0x2c)),
    'tank': plain_material("PL_cysterna", (0x8a, 0x8e, 0x94), 0.9, 0.3),
    'fence': plain_material("PL_ogrodzenie", (0x70, 0x74, 0x78), 0.8, 0.4),
    'concrete': plain_material("PL_beton", (0x8a, 0x86, 0x7e), 0.0, 0.95),
    'lamp': plain_material("PL_lampa", (0xff, 0xd0, 0x90), 0.0, 0.4),
}
for _i, _c in enumerate(FUEL_TANK_COLS):
    MATS['ft%d' % _i] = panel_material("PL_zbiornik_%d" % _i, _c)
for _i, _c in enumerate(FUEL_CAB_COLS):
    MATS['fc%d' % _i] = plain_material("PL_kabina_%d" % _i, _c, 0.3, 0.5)
for _i, _c in enumerate(SHIP_COLS):
    MATS['sh%d' % _i] = panel_material("PL_statek_%d" % _i, _c)
for _i, _c in enumerate(VEH_COLS):
    MATS['vh%d' % _i] = panel_material("PL_pojazd_%d" % _i, _c)
if MONO:                                                               # drugi kolor w parach pasów = kolor płyty, inaczej wzór by zniknął
    MATS['mk_b'] = plain_material("PL_znak_niebieski", PANEL); MATS['mk_k'] = plain_material("PL_znak_czarny", PANEL)
MATS['glass'] = plain_material("PL_szyba", (0x14, 0x1c, 0x26), 0.6, 0.15)
for _i, _c in enumerate(CONT_COLS):
    MATS['ct%d' % _i] = panel_material("PL_kontener_%d" % _i, _c)
try:                                                                  # grunt: bordowy z plamami jaśniejszymi i ciemniejszymi
    _m = MATS['ground']; _nt = _m.node_tree; _b = _nt.nodes.get("Principled BSDF"); _tc = _nt.nodes.new('ShaderNodeTexCoord')
    _base = _nt.nodes.new('ShaderNodeRGB'); _base.outputs[0].default_value = lin(GROUND)
    _msk = noise_mask(_nt, _tc, 0.9, 6.0, 0.35, 0.65)
    _f, _A, _B, _o = mix_node(_nt, 'MULTIPLY'); _f.default_value = 0.5
    _nt.links.new(_base.outputs[0], _A); _nt.links.new(_msk, _B); _nt.links.new(_o, _b.inputs['Base Color'])
except Exception:
    pass

# ---------- geometria ----------
BMS = {}
GROUP = None                                                       # v16: nazwa obiektu do zniszczenia, który właśnie powstaje
def grp(name=None):
    global GROUP
    GROUP = name
def bm_of(key):
    if GROUP:
        key = GROUP + "|" + key
    if key not in BMS:
        BMS[key] = bmesh.new()
    return BMS[key]

def box(key, x0, y0, x1, y1, z0, z1):
    m = Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1))
    bmesh.ops.create_cube(bm_of(key), size=1.0, matrix=m)

def inset(pts, d):
    """wielokąt (przeciwnie do wskazówek zegara) odsunięty do środka o d – narożniki ostre (z przecięcia krawędzi)"""
    n = len(pts); out = []
    def line(i):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
        return (x1 + nx * d, y1 + ny * d), (dx, dy)
    for i in range(n):
        (p1, d1), (p2, d2) = line(i - 1), line(i)
        den = d1[0] * d2[1] - d1[1] * d2[0]
        if abs(den) < 1e-9:
            out.append((p2[0], p2[1])); continue
        t = ((p2[0] - p1[0]) * d2[1] - (p2[1] - p1[1]) * d2[0]) / den
        out.append((p1[0] + d1[0] * t, p1[1] + d1[1] * t))
    return out

def panel_poly(key, pts, top, b):
    """płyta o dowolnym obrysie (przeciwnie do wskazówek zegara): pionowe boki do top-b, ostra faza 45° tylko u góry"""
    bm = bm_of(key); ins = inset(pts, b)
    lo = [bm.verts.new((x, y, 0)) for x, y in pts]
    mid = [bm.verts.new((x, y, top - b)) for x, y in pts]
    up = [bm.verts.new((x, y, top)) for x, y in ins]
    bm.faces.new(up); bm.faces.new(lo[::-1])
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((lo[i], lo[j], mid[j], mid[i]))
        bm.faces.new((mid[i], mid[j], up[j], up[i]))

def poly(key, pts, z):
    bm = bm_of(key)
    a = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    if a < 0:
        pts = pts[::-1]                                                # normalna w górę
    bm.faces.new([bm.verts.new((x, y, z)) for x, y in pts])

def ring(key, cx, cy, ro, ri, z, seg=48):
    bm = bm_of(key)
    o = [bm.verts.new((cx + math.cos(2 * math.pi * i / seg) * ro, cy + math.sin(2 * math.pi * i / seg) * ro, z)) for i in range(seg)]
    n = [bm.verts.new((cx + math.cos(2 * math.pi * i / seg) * ri, cy + math.sin(2 * math.pi * i / seg) * ri, z)) for i in range(seg)]
    for i in range(seg):
        j = (i + 1) % seg
        bm.faces.new((o[i], o[j], n[j], n[i]))

def flat(key, x0, y0, x1, y1, z):                                      # płaski prostokąt farby
    poly(key, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z)

def cyl(key, x, y, z0, z1, r, seg=32):
    bmesh.ops.create_cone(bm_of(key), cap_ends=True, segments=seg, radius1=r, radius2=r, depth=z1 - z0,
                          matrix=Matrix.Translation((x, y, (z0 + z1) / 2)))

def obox(key, cx, cy, ang, L, W, z0, z1):                          # prostopadłościan obrócony o kąt ang (wzdłuż osi L)
    bmesh.ops.create_cube(bm_of(key), size=1.0, matrix=Matrix.Translation((cx, cy, (z0 + z1) / 2)) @ Matrix.Rotation(ang, 4, 'Z') @
                          Matrix.Diagonal((L, W, z1 - z0, 1)))
def hcone(key, cx, cy, z, ang, r1, r2, L, seg=16):                 # leżący stożek / walec wzdłuż kierunku ang (r2 z przodu)
    bmesh.ops.create_cone(bm_of(key), cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=L,
                          matrix=Matrix.Translation((cx, cy, z)) @ Matrix.Rotation(ang, 4, 'Z') @ Matrix.Rotation(math.pi / 2, 4, 'Y'))
def prism(key, pts, z0, z1):                                       # graniastosłup z wielokąta (płaska płyta, np. skrzydło)
    bm = bm_of(key)
    a = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    if a < 0:
        pts = pts[::-1]
    lo = [bm.verts.new((x, y, z0)) for x, y in pts]; up = [bm.verts.new((x, y, z1)) for x, y in pts]
    bm.faces.new(up); bm.faces.new(lo[::-1]); n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((lo[i], lo[j], up[j], up[i]))

def chevron(cx, cy, w, h, t, z, key, d=1):
    """znak „>” (d = 1, w prawo) albo „<” (d = -1) – kanciasty"""
    pts = [(cx - w / 2, cy + h / 2), (cx - w / 2 + t, cy + h / 2), (cx + w / 2, cy), (cx - w / 2 + t, cy - h / 2),
           (cx - w / 2, cy - h / 2), (cx + w / 2 - t, cy)]
    pts = [(cx + (x - cx) * d, y) for x, y in pts]
    poly(key, pts, z)

def load_font(paths, what):
    for fp in paths:
        if os.path.exists(fp):
            try:
                f = bpy.data.fonts.load(fp, check_existing=True); print("GALAXY: font", what, "→", fp); return f
            except Exception:
                pass
    return None
import glob
def find_fonts(pattern):                                           # szukaj też w fontach zainstalowanych tylko dla użytkownika
    dirs = [r"C:\Users\Piotr\Desktop\GALAXY\blender\fonts", r"C:\Windows\Fonts", os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts")]   # najpierw GALAXY\blender\fonts – bez instalowania
    found = []
    for d_ in dirs:
        found += sorted(glob.glob(os.path.join(d_, pattern)), key=lambda p: ("bold" not in p.lower() and "agencyb" not in p.lower(), p))
    return found
FONT = load_font(FONTS, "napisów sekcji")
PLATE_FONT = load_font(PLATE_FONTS + find_fonts("*[Aa][Gg][Ee][Nn][Cc][Yy]*"), "numerów płyt") or FONT

def label(txt, x, y, size, mat, z, align_x='RIGHT', align_y='TOP', maxw=0.0, font=None):
    cu = bpy.data.curves.new("napis", 'FONT')
    cu.body = txt.upper(); cu.size = size; cu.extrude = 0.002
    if font or FONT:
        cu.font = font or FONT
    else:
        cu.offset = 0.01 * size / 0.3
    try:
        cu.align_x = align_x; cu.align_y = align_y
    except Exception:
        pass
    cu.materials.append(MATS[mat])
    ob = bpy.data.objects.new("napis", cu)
    ob.location = (x, y, z + 0.004)
    try:
        ob.visible_shadow = False
    except Exception:
        pass
    coll.objects.link(ob)
    if maxw:
        bpy.context.view_layer.update()
        d = ob.dimensions.x
        if d > maxw:
            cu.size = size * maxw / d; d = maxw
        return ob, d, cu.size
    return ob, 0.0, size


# ---------- grunt planety: nierówny, widoczny w prześwitach ----------
try:
    from mathutils import noise as mnoise
except Exception:
    mnoise = None
gbm = bm_of('ground')
bmesh.ops.create_grid(gbm, x_segments=int(GROUND_HW / 0.1), y_segments=int(Y_END / 0.2), size=1.0,
                      matrix=Matrix.Translation((0, Y_END / 2, 0)) @ Matrix.Diagonal((GROUND_HW, Y_END / 2 + 0.5, 1, 1)))
for v in gbm.verts:
    n_ = mnoise.fractal(Vector((v.co.x * 0.6, v.co.y * 0.6, 3.0)), 0.6, 2.0, 4) if mnoise else 0.0
    v.co.z = -0.12 + 0.05 * n_
for f in gbm.faces:
    f.smooth = True

# ---------- siatka modułów ----------
M = MODULE
COLS = int(round(WIDTH / M)); x0 = -WIDTH / 2
MROWS = int(math.ceil(Y_END / M))
grid = [[None] * COLS for _ in range(MROWS)]                      # None = wolne, 'H' = prześwit, liczba = płyta
SEC_MROW = [int(math.ceil(((k - 1) * SEC_LEN - 0.01) / M)) for k in range(1, SECTIONS + 1)]
def sec_of(mr):
    return max(k for k in range(1, SECTIONS + 1) if SEC_MROW[k - 1] <= mr)
def cx_of(c): return x0 + (c + 0.5) * M
def cy_of(r): return (r + 0.5) * M
def free_cells(r, c, w, h):
    return (0 <= r and r + h <= MROWS and 0 <= c and c + w <= COLS and
            all(grid[r + i][c + j] is None for i in range(h) for j in range(w)))
PANELS = []
def place(r, c, w, h, kind='plain'):
    idx = len(PANELS)
    for i in range(h):
        for j in range(w):
            grid[r + i][c + j] = idx
    PANELS.append(dict(id=idx, r=r, c=c, w=w, h=h, xa=x0 + c * M, xb=x0 + (c + w) * M, ya=r * M, yb=(r + h) * M,
                       sec=sec_of(r), kind=kind, feats=[]))
    return PANELS[-1]

# płyty z napisem sekcji
SEC_PANEL = {}
for k in range(1, SECTIONS + 1):
    right = SECTION_SIDES[(k - 1) % len(SECTION_SIDES)].upper() == 'R'
    SEC_PANEL[k] = place(SEC_MROW[k - 1], COLS - 3 if right else 0, 3, 2, 'section')

# ---------- sieć dróg: wąska droga kręta od płyty do płyty, z rozwidleniami do obiektów ----------
BLOCK = set()                                                     # komórki, którędy droga nie może iść (płyty sekcji, obiekty)
for p in SEC_PANEL.values():
    for i in range(p['h']):
        for j in range(p['w']):
            BLOCK.add((p['r'] + i, p['c'] + j))
ROADC = set()
# droga główna: od dołu do góry; w każdym rzędzie czasem skręca o 1–2 moduły w bok
r, c = 0, rnd.choice([c_ for c_ in range(COLS) if (0, c_) not in BLOCK])
MAIN = [(r, c)]
last_turn = 0
while r < MROWS - 1:
    if r - last_turn >= 2 and rnd.random() < ROAD_TURN:          # skręt w bok
        d = rnd.choice([-1, 1]); n = rnd.choice([1, 1, 2])
        for _ in range(n):
            nc = c + d
            if 0 <= nc < COLS and (r, nc) not in BLOCK:
                c = nc; MAIN.append((r, c))
        last_turn = r
    nr = r + 1
    if (nr, c) in BLOCK:                                           # omija płytę sekcji
        for nc in sorted(range(COLS), key=lambda q: abs(q - c)):
            if (nr, nc) not in BLOCK and all((r, cc) not in BLOCK for cc in range(min(c, nc), max(c, nc) + 1)):
                for cc in (range(c + 1, nc + 1) if nc > c else range(c - 1, nc - 1, -1)):
                    MAIN.append((r, cc))
                c = nc; break
    r = nr; MAIN.append((r, c))
ROADC.update(MAIN)

# obiekty sekcji + odgałęzienia (najkrótsza ścieżka po wolnych komórkach do istniejącej drogi)
FAC = []; BRANCHES = []
FSIZE = {'landing': (2, 2), 'fuel': (2, 2), 'storage': (3, 2)}
from collections import deque
for k in range(1, SECTIONS + 1):
    area = AREAS[(k - 1) % len(AREAS)]; kind0 = AREA_FAC.get(area, 'mix')
    r_lo = SEC_MROW[k - 1] + 2; r_hi = (SEC_MROW[k] if k < SECTIONS else MROWS) - 1
    for n_ in range(FACILITIES):
        kind = kind0 if kind0 != 'mix' else rnd.choice(['landing', 'storage', 'fuel'])
        w, h = FSIZE[kind]
        opts = [(r, c) for r in range(r_lo, r_hi - h + 1) for c in range(0, COLS - w + 1)
                if free_cells(r, c, w, h) and not any((r + i, c + j) in ROADC or (r + i, c + j) in BLOCK for i in range(h) for j in range(w))
                and not any((r + i, c + j) in ROADC for i in (-1, h) for j in range(w))]    # nie tuż przy drodze z góry/dołu
        if not opts:
            continue
        r0, c0 = rnd.choice(opts)
        cells_f = {(r0 + i, c0 + j) for i in range(h) for j in range(w)}
        # BFS od komórek przylegających do obiektu do najbliższej drogi
        start = []
        for (rr, cc) in cells_f:
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (rr + dr, cc + dc)
                if q not in cells_f and 0 <= q[0] < MROWS and 0 <= q[1] < COLS and q not in BLOCK and grid[q[0]][q[1]] is None:
                    start.append((q, (rr, cc)))
        prev = {}; dq = deque()
        for q, f_cell in start:
            prev[q] = ('F', f_cell); dq.append(q)
        hit = None
        while dq:
            q = dq.popleft()
            if q in ROADC:
                hit = q; break
            nbrs = [(q[0] + 1, q[1]), (q[0] - 1, q[1]), (q[0], q[1] + 1), (q[0], q[1] - 1)]; rnd.shuffle(nbrs)
            for nq in nbrs:
                if 0 <= nq[0] < MROWS and 0 <= nq[1] < COLS and nq not in prev and nq not in BLOCK and nq not in cells_f and grid[nq[0]][nq[1]] is None:
                    prev[nq] = q; dq.append(nq)
        if not hit:
            continue
        ps = ([place(r0 + i, c0 + j, 1, 1, 'landing') for i in range(2) for j in range(2)] if kind == 'landing' and rnd.random() < LANDING_QUAD
              else [place(r0, c0, w, h, kind)])
        for q in cells_f:
            BLOCK.add(q)
        path = [hit]
        q = hit
        while not (isinstance(prev[q], tuple) and len(prev[q]) == 2 and prev[q][0] == 'F'):
            q = prev[q]; path.append(q)
        f_cell = prev[q][1]
        ROADC.update(path)
        BRANCHES.append(dict(cells=path, fac=f_cell))
        FAC.append(dict(kind=kind, sec=k, quad=len(ps) == 4, r=r0, c=c0, w=w, h=h))

# ---------- prześwity (nie na drogach) i reszta płyt ----------
cells = COLS * MROWS; holes = 0; tries = 0
while holes < GAPS * cells and tries < 3000:
    tries += 1
    w, h = rnd.choice(GAP_SIZES); r = rnd.randrange(2, MROWS - h); c = rnd.randrange(0, COLS - w + 1)
    if free_cells(r, c, w, h) and not any((r + i, c + j) in ROADC for i in range(h) for j in range(w)):
        for i in range(h):
            for j in range(w):
                grid[r + i][c + j] = 'H'
        holes += w * h
sizes = list(SIZES.keys()); wts = [SIZES[q] for q in sizes]
for r in range(MROWS):
    for c in range(COLS):
        if grid[r][c] is not None:
            continue
        ok = [(sz, wt) for sz, wt in zip(sizes, wts) if free_cells(r, c, *sz)]
        sz = rnd.choices([o[0] for o in ok], [o[1] for o in ok])[0] if ok else (1, 1)
        place(r, c, *sz)

# ---------- linie dróg (punkty osi) i połączenia „na zakładkę” ----------
def cpt(q): return (cx_of(q[1]), cy_of(q[0]))
LINES = []                                                        # dict(pts, main, junction=(punkt, kierunek) albo None)
mp = [cpt(q) for q in MAIN]; mp[0] = (mp[0][0], 0.0); mp[-1] = (mp[-1][0], Y_END)
LINES.append(dict(pts=mp, cells=MAIN, main=True, junction=None))
JUNCS = []
for b in BRANCHES:
    cells_b = b['cells']                                           # od drogi do obiektu
    pts = [cpt(q) for q in cells_b]
    fr, fc = b['fac']; lr, lc = cells_b[-1]
    ex, ey = cpt((lr, lc)); fx, fy = cpt((fr, fc))
    pts.append(((ex + fx) / 2, (ey + fy) / 2))                     # koniec na krawędzi obiektu
    j0 = pts[0]; d = (pts[1][0] - j0[0], pts[1][1] - j0[1]); L = math.hypot(*d) or 1; d = (d[0] / L, d[1] / L)
    pts[0] = (j0[0] + d[0] * ROAD_W / 2, j0[1] + d[1] * ROAD_W / 2)  # zaczyna się przy krawędzi drogi, do której dochodzi
    JUNCS.append((j0, d))
    LINES.append(dict(pts=pts, cells=cells_b, main=False, junction=(j0, d)))
# scalanie: kolejne płyty z drogą o tej samej szerokości (pion) / wysokości (poziom), w jednej sekcji -> jedna płyta
def merge_road_panels():
    merged = 0; changed = True
    while changed:
        changed = False
        for ln in LINES:
            cs = ln['cells']
            for q1, q2 in zip(cs[:-1], cs[1:]):
                a, b_ = grid[q1[0]][q1[1]], grid[q2[0]][q2[1]]
                if not (isinstance(a, int) and isinstance(b_, int)) or a == b_:
                    continue
                A, B = PANELS[a], PANELS[b_]
                if A['kind'] != 'plain' or B['kind'] != 'plain':
                    continue
                if q1[1] == q2[1] and A['c'] == B['c'] and A['w'] == B['w']:          # droga w pionie
                    lo_, hi_ = (A, B) if A['r'] < B['r'] else (B, A)
                    if lo_['r'] + lo_['h'] != hi_['r'] or lo_['h'] + hi_['h'] > ROAD_MERGE or sec_of(hi_['r'] + hi_['h'] - 1) != lo_['sec']:
                        continue
                    lo_['h'] += hi_['h']; lo_['yb'] = hi_['yb']
                elif q1[0] == q2[0] and A['r'] == B['r'] and A['h'] == B['h']:        # droga w poziomie
                    lo_, hi_ = (A, B) if A['c'] < B['c'] else (B, A)
                    if lo_['c'] + lo_['w'] != hi_['c'] or lo_['w'] + hi_['w'] > ROAD_MERGE:
                        continue
                    lo_['w'] += hi_['w']; lo_['xb'] = hi_['xb']
                else:
                    continue
                for i in range(hi_['h']):
                    for j in range(hi_['w']):
                        grid[hi_['r'] + i][hi_['c'] + j] = lo_['id']
                hi_['dead'] = True; merged += 1; changed = True
    return merged
MERGED = merge_road_panels() if ROAD_MERGE > 1 else 0
JOINTS = []; seen = set()
for ln in LINES:
    cs = ln['cells']
    for q1, q2 in zip(cs[:-1], cs[1:]):
        p1, p2 = grid[q1[0]][q1[1]], grid[q2[0]][q2[1]]
        if not (isinstance(p1, int) and isinstance(p2, int)) or p1 == p2:
            continue
        lo_, hi_ = (q1, q2) if (q1[0], q1[1]) < (q2[0], q2[1]) else (q2, q1)
        if (lo_, hi_) in seen:
            continue
        seen.add((lo_, hi_))
        a, b_ = grid[lo_[0]][lo_[1]], grid[hi_[0]][hi_[1]]
        if lo_[0] != hi_[0]:                                       # granica pozioma (droga w górę)
            y = hi_[0] * M; x = cx_of(lo_[1])
            PANELS[a]['feats'].append(('top', x, 1)); PANELS[b_]['feats'].append(('bottom', x, -1))
            JOINTS.append(dict(edge='top', x=x, y=y))
        else:                                                      # granica pionowa (droga w bok)
            x = x0 + hi_[1] * M; y = cy_of(lo_[0])
            PANELS[a]['feats'].append(('right', y, 1)); PANELS[b_]['feats'].append(('left', y, -1))
            JOINTS.append(dict(edge='right', x=x, y=y))

def outline(p):
    """obrys płyty przeciwnie do wskazówek zegara, z wypustami (+1) i wcięciami (-1) na krawędziach"""
    xa, ya, xb, yb = p['xa'], p['ya'], p['xb'], p['yb']
    edges = [('bottom', (xa, ya), (xb, ya), (0, -1)), ('right', (xb, ya), (xb, yb), (1, 0)),
             ('top', (xb, yb), (xa, yb), (0, 1)), ('left', (xa, yb), (xa, ya), (-1, 0))]
    pts = []
    for name, P, Q, n in edges:
        L = math.hypot(Q[0] - P[0], Q[1] - P[1]); u = ((Q[0] - P[0]) / L, (Q[1] - P[1]) / L)
        pts.append(P)
        fs = sorted(((pos - P[0]) * u[0] + (pos - P[1]) * u[1], sg) for e, pos, sg in p['feats'] if e == name)
        for s, sg in fs:
            s1, s2 = max(0.06, s - TAB_W / 2), min(L - 0.06, s + TAB_W / 2)
            if s2 - s1 < 2 * TAB_D + 0.2:
                continue
            for (ss, dd) in ((s1, 0), (s1 + TAB_D, TAB_D), (s2 - TAB_D, TAB_D), (s2, 0)):
                pts.append((P[0] + u[0] * ss + n[0] * sg * dd, P[1] + u[1] * ss + n[1] * sg * dd))
    return pts

# ---------- malowanie ----------
Z = PANEL_TOP + 0.004
def pid_at(x, y):
    r, c = int(y // M), int((x - x0) // M)
    if 0 <= r < MROWS and 0 <= c < COLS:
        g = grid[r][c]
        return g if isinstance(g, int) else None
    return None
def inside_panel(x, y, m=0.0):
    p = pid_at(x, y)
    if p is None:
        return None
    P = PANELS[p]
    return p if P['xa'] + m <= x <= P['xb'] - m and P['ya'] + m <= y <= P['yb'] - m else None
def same_panel(pts, m):
    ids = {inside_panel(x, y, m) for x, y in pts}
    return len(ids) == 1 and None not in ids
def near_joint(x, y):
    for j in JOINTS:
        if j['edge'] == 'top':
            if abs(x - j['x']) < TAB_W / 2 + 0.05 and -0.12 < y - j['y'] < TAB_D + 0.12: return True
        else:
            if abs(y - j['y']) < TAB_W / 2 + 0.05 and -0.12 < x - j['x'] < TAB_D + 0.12: return True
    return False
def in_mouth(x, y):                                               # wylot odgałęzienia na drodze głównej – bez linii krawędzi
    for (jx, jy), (dx, dy) in JUNCS:
        a = (x - jx) * dx + (y - jy) * dy; b = abs(-(x - jx) * dy + (y - jy) * dx)
        if ROAD_W / 2 - 0.12 < a < ROAD_W / 2 + 0.12 and b < ROAD_W / 2 + 0.04:
            return True
    return False
def ok_piece(q):
    return same_panel(q, BEVEL_W + 0.04) and not any(near_joint(x, y) for x, y in q)

def offset_line(pts, off):                                        # linia równoległa do osi (narożniki ostre)
    out = []
    for i in range(len(pts)):
        if i == 0 or i == len(pts) - 1:
            a, b = (pts[0], pts[1]) if i == 0 else (pts[-2], pts[-1])
            dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
            out.append((pts[i][0] - dy / L * off, pts[i][1] + dx / L * off)); continue
        a, b, c = pts[i - 1], pts[i], pts[i + 1]
        d1 = ((b[0] - a[0]), (b[1] - a[1])); L1 = math.hypot(*d1) or 1; n1 = (-d1[1] / L1, d1[0] / L1)
        d2 = ((c[0] - b[0]), (c[1] - b[1])); L2 = math.hypot(*d2) or 1; n2 = (-d2[1] / L2, d2[0] / L2)
        mx_, my_ = n1[0] + n2[0], n1[1] + n2[1]; ml = mx_ * n1[0] + my_ * n1[1]
        out.append((b[0] + mx_ / ml * off, b[1] + my_ / ml * off) if abs(ml) > 1e-6 else (b[0] + n1[0] * off, b[1] + n1[1] * off))
    return out
def stroke(key, pts, wdt, dash=None, gap=None, skip_mouth=False, zz=Z):
    """pociągnięcie farby wzdłuż łamanej, w kawałkach (kawałek tylko w obrębie jednej płyty, z dala od połączeń)"""
    acc = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        if L < 1e-6:
            continue
        ux, uy = dx / L, dy / L; vx, vy = -uy * wdt / 2, ux * wdt / 2
        s = 0.0
        while s < L - 1e-6:
            e = min(L, s + 0.12)
            on = True
            if dash:
                ph = (acc + (s + e) / 2) % (dash + gap); on = ph < dash
            if on:
                q = [(a[0] + ux * s - vx, a[1] + uy * s - vy), (a[0] + ux * e - vx, a[1] + uy * e - vy),
                     (a[0] + ux * e + vx, a[1] + uy * e + vy), (a[0] + ux * s + vx, a[1] + uy * s + vy)]
                cxq, cyq = (q[0][0] + q[2][0]) / 2, (q[0][1] + q[2][1]) / 2
                if ok_piece(q) and not (skip_mouth and in_mouth(cxq, cyq)):
                    poly(key, q, zz)
            s = e
        acc += L

def clip(poly_pts, cl):                                           # przycięcie wielokąta do wypukłego obszaru (Sutherland–Hodgman)
    out = poly_pts
    for i in range(len(cl)):
        A, B = cl[i], cl[(i + 1) % len(cl)]
        inp = out; out = []
        if not inp:
            break
        def side(P): return (B[0] - A[0]) * (P[1] - A[1]) - (B[1] - A[1]) * (P[0] - A[0])
        for j in range(len(inp)):
            P, Q = inp[j], inp[(j + 1) % len(inp)]
            sp, sq = side(P), side(Q)
            if sp >= 0: out.append(P)
            if (sp >= 0) != (sq >= 0):
                t = sp / (sp - sq); out.append((P[0] + (Q[0] - P[0]) * t, P[1] + (Q[1] - P[1]) * t))
    return out

ROAD_LOG = []; MARK_BOX = []
def mark_box(q):
    MARK_BOX.append((min(x for x, y in q), min(y for x, y in q), max(x for x, y in q), max(y for x, y in q)))
for ln in LINES:
    pts = ln['pts']; hw = ROAD_W / 2
    for side in (-1, 1):                                           # linie krawędzi
        stroke('mk_w', offset_line(pts, side * (hw - 0.025)), 0.045, skip_mouth=ln['main'])
    stroke('mk_y', pts, 0.04, dash=0.28, gap=0.22)                 # przerywana linia środkowa
    if not ln['main']:                                             # linia STOP na początku odgałęzienia
        (x1, y1), (x2, y2) = pts[0], pts[1]; L = math.hypot(x2 - x1, y2 - y1) or 1; ux, uy = (x2 - x1) / L, (y2 - y1) / L
        sx, sy = x1 + ux * 0.12, y1 + uy * 0.12
        stroke('mk_w', [(sx - uy * 0.02, sy + ux * 0.02), (sx - uy * (hw - 0.04), sy + ux * (hw - 0.04))], 0.07)
    for a, b in zip(pts[:-1], pts[1:]):                            # oznaczenia na prostych odcinkach w obrębie jednej płyty
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        if L < 1.4 or rnd.random() > ROAD_ZONES:
            continue
        ux, uy = dx / L, dy / L; vx, vy = -uy, ux
        s = rnd.uniform(0.3, max(0.31, L - 1.1)); what = rnd.choice(['hatch', 'hatch', 'speed', 'arrow'])
        P = lambda s_, t_: (a[0] + ux * s_ + vx * t_, a[1] + uy * s_ + vy * t_)
        if what == 'hatch':                                        # skośne pasy na całej szerokości (zakaz zatrzymywania)
            ln_ = min(1.0, L - s - 0.1); area = [P(s, -hw + 0.06), P(s + ln_, -hw + 0.06), P(s + ln_, hw - 0.06), P(s, hw - 0.06)]
            if ok_piece(area):
                q = s - ROAD_W
                while q < s + ln_:
                    st = [P(q, -hw), P(q + 0.07, -hw), P(q + 0.07 + ROAD_W * 0.8, hw), P(q + ROAD_W * 0.8, hw)]
                    pc = clip(st, area)
                    if len(pc) >= 3:
                        poly('mk_w', pc, Z + 0.0005)
                    q += 0.16
                ROAD_LOG.append('hatch'); mark_box(area)
        elif what == 'speed':
            cx_, cy_ = P(s + 0.3, 0)
            if ok_piece([(cx_ - 0.3, cy_ - 0.3), (cx_ + 0.3, cy_ + 0.3), (cx_ - 0.3, cy_ + 0.3), (cx_ + 0.3, cy_ - 0.3)]):
                ring('mk_r', cx_, cy_, hw - 0.03, hw - 0.09, Z + 0.0005, 32)
                label(rnd.choice(["20", "30", "40"]), cx_, cy_, 0.24, 'mk_w', PANEL_TOP + 0.0005, align_x='CENTER', align_y='CENTER')
                ROAD_LOG.append('speed'); mark_box([(cx_ - 0.3, cy_ - 0.3), (cx_ + 0.3, cy_ + 0.3)])
        else:
            ar = [(0, -0.035), (0.35, -0.035), (0.35, -0.1), (0.55, 0), (0.35, 0.1), (0.35, 0.035), (0, 0.035)]
            q = [P(s + ax_, ay_) for ax_, ay_ in ar]
            if ok_piece(q):
                poly('mk_w', q, Z + 0.0005); ROAD_LOG.append('arrow'); mark_box(q)

def joint_fill(j):                                                # cały trapez wypustu w skośne pasy niebiesko-czerwone
    x, y = j['x'], j['y']; b = BEVEL_W + 0.005; e = 0.04
    if j['edge'] == 'top':
        tr = [(x - TAB_W / 2 + b, y - e), (x + TAB_W / 2 - b, y - e), (x + TAB_W / 2 - TAB_D - b * 0.6, y + TAB_D - b), (x - TAB_W / 2 + TAB_D + b * 0.6, y + TAB_D - b)]
    else:
        tr = [(x - e, y + TAB_W / 2 - b), (x - e, y - TAB_W / 2 + b), (x + TAB_D - b, y - TAB_W / 2 + TAB_D + b * 0.6), (x + TAB_D - b, y + TAB_W / 2 - TAB_D - b * 0.6)]
    a2 = sum(tr[i][0] * tr[(i + 1) % 4][1] - tr[(i + 1) % 4][0] * tr[i][1] for i in range(4))
    if a2 < 0:
        tr = tr[::-1]
    sw = 0.09; n = 0; t = -TAB_W - 2.5                                # pasy na całej szerokości wypustu
    while t < TAB_W + 0.5:
        st = [(x + t, y - 1), (x + t + sw, y - 1), (x + t + sw + 2, y + 1), (x + t + 2, y + 1)]   # pas pod kątem 45°
        pc = clip(st, tr)
        if len(pc) >= 3:
            poly('mk_b' if n % 2 == 0 else 'mk_r', pc, Z)
        n += 1; t += sw
for j in JOINTS:
    joint_fill(j)

# ---------- łącznik na końcu drogi: płytka w rowku między fazami, szachownica żółto-czarna ----------
ENDS = []
for ln in LINES[1:]:
    (ax, ay), (bx, by) = ln['pts'][-2], ln['pts'][-1]
    ENDS.append((bx, by, 'h' if abs(by - ay) > abs(bx - ax) else 'v'))   # h = krawędź pozioma (droga dochodzi pionowo)
def end_plate(ex, ey, o):
    hw, hd = END_W / 2, 2 * BEVEL_W                               # zachodzi na obie płyty na szerokość fazy
    x0_, y0_, x1_, y1_ = (ex - hw, ey - hd, ex + hw, ey + hd) if o == 'h' else (ex - hd, ey - hw, ex + hd, ey + hw)
    zt = PANEL_TOP + 0.012
    box('p1', x0_, y0_, x1_, y1_, PANEL_TOP - BEVEL_W, zt)
    c = hd                                                         # kratka = szerokość fazy -> 2 rzędy
    nu = max(2, int(round(END_W / c)))
    for i in range(nu):
        for k in range(2):
            u0, u1 = -hw + i * END_W / nu, -hw + (i + 1) * END_W / nu
            v0, v1 = -hd + k * c, -hd + (k + 1) * c
            key = 'mk_y' if (i + k) % 2 == 0 else 'mk_k'
            if o == 'h':
                flat(key, ex + u0, ey + v0, ex + u1, ey + v1, zt + 0.001)
            else:
                flat(key, ex + v0, ey + u0, ex + v1, ey + u1, zt + 0.001)
for ex, ey, o in ENDS:
    end_plate(ex, ey, o)

# ---------- pojazdy na drogach: pojedynczo albo konwój, na prawym pasie, przodem w kierunku jazdy ----------
VEHICLES = []
VDIM = {'truck': (0.52, 0.2), 'jeep': (0.3, 0.17), 'apc': (0.44, 0.21)}
def vehicle(t, cx, cy, ang, col):
    if not VEH_STATIC:
        return
    L, Wd = VDIM[t]; ux, uy = math.cos(ang), math.sin(ang)
    P = lambda f, l=0.0: (cx + ux * f - uy * l, cy + uy * f + ux * l)
    key = 'vh%d' % col; z = PANEL_TOP
    grp('DS_veh_%s_%03d' % (t, len(VEHICLES) + 1))
    obox('cdark', cx, cy, ang, L - 0.04, Wd - 0.02, z, z + 0.05)                     # podwozie i koła
    if t == 'truck':
        q = P(L / 2 - 0.08); obox(key, q[0], q[1], ang, 0.14, Wd, z + 0.04, z + 0.17)  # kabina
        q = P(L / 2 - 0.02); obox('glass', q[0], q[1], ang, 0.03, Wd - 0.04, z + 0.11, z + 0.165)
        q = P(-0.08); obox(key, q[0], q[1], ang, 0.34, Wd, z + 0.05, z + 0.2)          # paka z plandeką
        for f in (-0.2, -0.12, -0.04, 0.04):
            q = P(f); obox(key, q[0], q[1], ang, 0.015, Wd + 0.005, z + 0.19, z + 0.205)   # żebra plandeki
    elif t == 'jeep':
        obox(key, cx, cy, ang, L, Wd, z + 0.03, z + 0.1)
        q = P(0.02); obox('glass', q[0], q[1], ang, 0.03, Wd - 0.03, z + 0.1, z + 0.13)
        q = P(-0.06); obox(key, q[0], q[1], ang, 0.1, Wd - 0.03, z + 0.1, z + 0.12)
        q = P(-L / 2 - 0.01); obox('cdark', q[0], q[1], ang, 0.03, 0.08, z + 0.04, z + 0.11)   # koło zapasowe
    else:
        obox(key, cx, cy, ang, L, Wd, z + 0.03, z + 0.15)
        q = P(L / 2 - 0.03); obox(key, q[0], q[1], ang, 0.06, Wd - 0.02, z + 0.03, z + 0.12)   # skośny przód
        q = P(-0.02); cyl(key, q[0], q[1], z + 0.15, z + 0.2, 0.065, 16)                       # wieżyczka
        q = P(0.12); obox('cdark', q[0], q[1], ang, 0.2, 0.025, z + 0.165, z + 0.185)           # lufa
    grp()
    VEHICLES.append(dict(type=t, x=round((cx + HW) * 100), y=round(cy * 100), ang=round(math.degrees(ang)) % 360))
def veh_ok(cx, cy, ang, L):
    ux, uy = math.cos(ang), math.sin(ang); pts = [(cx + ux * L / 2, cy + uy * L / 2), (cx - ux * L / 2, cy - uy * L / 2), (cx, cy)]
    if not same_panel(pts, BEVEL_W + 0.05) or any(near_joint(x, y) or in_mouth(x, y) for x, y in pts):
        return False
    if any(math.hypot(cx - jx, cy - jy) < 0.7 for (jx, jy), _ in JUNCS):
        return False
    r = L / 2 + 0.05
    return not any(cx - r < b[2] and cx + r > b[0] and cy - r < b[3] and cy + r > b[1] for b in MARK_BOX)
vt_ = list(VEH_TYPES); vw_ = list(VEH_TYPES.values())
for ln in LINES:
    pts = ln['pts']
    for a, b in zip(pts[:-1], pts[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        if L < 1.2 or rnd.random() > VEH_P:
            continue
        ux, uy = dx / L, dy / L
        fwd = rnd.random() < 0.5                                   # jazda a->b (prawy pas) albo b->a
        ang = math.atan2(uy, ux) if fwd else math.atan2(-uy, -ux)
        lane = -ROAD_W / 4 if fwd else ROAD_W / 4                  # prawy pas względem kierunku jazdy
        n = rnd.choices(list(VEH_CONVOY), list(VEH_CONVOY.values()))[0]
        t0 = rnd.choice(vt_) if n > 1 else None; col = rnd.randrange(len(VEH_COLS))
        sp = rnd.uniform(0.45, max(0.46, L - 0.45 - n * 0.6))
        for k in range(n):
            t = t0 if t0 and rnd.random() < 0.7 else rnd.choices(vt_, vw_)[0]; vl = VDIM[t][0]
            if sp + vl > L - 0.4:
                break
            sm = sp + vl / 2 if fwd else L - sp - vl / 2
            cx, cy = a[0] + ux * sm - uy * lane, a[1] + uy * sm + ux * lane
            if veh_ok(cx, cy, ang, vl):
                vehicle(t, cx, cy, ang, col if n > 1 else rnd.randrange(len(VEH_COLS)))
            sp += vl + rnd.uniform(0.1, 0.18)

# ---------- lądowiska, magazyny, stacje paliw ----------
def arc_band(key, cx, cy, ro, ri, a0, a1, seg=10):
    bm = bm_of(key)
    o = [bm.verts.new((cx + math.cos(a0 + (a1 - a0) * i / seg) * ro, cy + math.sin(a0 + (a1 - a0) * i / seg) * ro, Z)) for i in range(seg + 1)]
    n = [bm.verts.new((cx + math.cos(a0 + (a1 - a0) * i / seg) * ri, cy + math.sin(a0 + (a1 - a0) * i / seg) * ri, Z)) for i in range(seg + 1)]
    for i in range(seg):
        bm.faces.new((o[i], o[i + 1], n[i + 1], n[i]) if a1 > a0 else (n[i], n[i + 1], o[i + 1], o[i]))
def pad(p):
    """lądowisko: żółte zaokrąglone narożniki w 4 rogach, żółty okrąg, czerwone H na środku"""
    w = p['xb'] - p['xa']; cx, cy = (p['xa'] + p['xb']) / 2, (p['ya'] + p['yb']) / 2
    m = BEVEL_W + w * 0.07; L = w * 0.17; t = max(0.05, w * 0.035); R = L * 0.55
    for sx in (-1, 1):
        for sy in (-1, 1):
            ex, ey = cx + sx * (w / 2 - m), cy + sy * (w / 2 - m)           # zewnętrzny narożnik znaku
            ox, oy = ex - sx * R, ey - sy * R                                  # środek łuku
            a_mid = math.atan2(sy, sx)
            arc_band('mk_y', ox, oy, R, R - t, a_mid - math.pi / 4, a_mid + math.pi / 4)
            flat('mk_y', min(ex, ex - sx * t), min(oy, oy - sy * (L - R)), max(ex, ex - sx * t), max(oy, oy - sy * (L - R)), Z)
            flat('mk_y', min(ox, ox - sx * (L - R)), min(ey, ey - sy * t), max(ox, ox - sx * (L - R)), max(ey, ey - sy * t), Z)
    ro = w * 0.36
    ring('mk_y', cx, cy, ro, ro - max(0.05, w * 0.035), Z)
    label("H", cx, cy, ro * 1.15, 'mk_hr', PANEL_TOP, align_x='CENTER', align_y='CENTER')

SHIPS = []
def ship(p):
    """mały statek (transportowiec) na lądowisku: kadłub, nos, kabina, skrzydła skośne, 2 silniki, stateczniki"""
    w = p['xb'] - p['xa']; s = w / 3.0; cx, cy = (p['xa'] + p['xb']) / 2, (p['ya'] + p['yb']) / 2
    ang = math.radians(rnd.choice([0, 90, 180, 270]) + rnd.uniform(-10, 10)); ux, uy = math.cos(ang), math.sin(ang)
    P = lambda f, l=0.0: (cx + (ux * f - uy * l) * s, cy + (uy * f + ux * l) * s)
    ci = rnd.randrange(len(SHIP_COLS)); key = 'sh%d' % ci; z = PANEL_TOP
    grp('DS_ship_%03d' % (len(SHIPS) + 1))
    for f, l in ((0.35, 0), (-0.35, 0.22), (-0.35, -0.22)):      # podwozie
        q = P(f, l); cyl('cdark', q[0], q[1], z, z + 0.1 * s, 0.03 * s, 8)
    obox(key, cx, cy, ang, 1.3 * s, 0.38 * s, z + 0.08 * s, z + 0.32 * s)          # kadłub
    q = P(0.85); hcone(key, q[0], q[1], z + 0.2 * s, ang, 0.17 * s, 0.05 * s, 0.4 * s, 16)   # nos
    q = P(0.5); obox('glass', q[0], q[1], ang, 0.28 * s, 0.22 * s, z + 0.32 * s, z + 0.37 * s)  # kabina
    for sg in (-1, 1):
        wing = [P(0.15, sg * 0.17), P(-0.33, sg * 0.88), P(-0.55, sg * 0.88), P(-0.4, sg * 0.17)]
        prism(key, wing, z + 0.16 * s, z + 0.21 * s)
        stripe = [P(-0.2, sg * 0.6), P(-0.33, sg * 0.82), P(-0.43, sg * 0.82), P(-0.3, sg * 0.6)]
        poly('mk_y' if ci != 1 else 'mk_w', stripe, z + 0.211 * s)
        q = P(-0.72, sg * 0.3); hcone('cdark', q[0], q[1], z + 0.2 * s, ang, 0.1 * s, 0.085 * s, 0.4 * s, 16)   # silnik
        q = P(-0.93, sg * 0.3); hcone('metal', q[0], q[1], z + 0.2 * s, ang, 0.07 * s, 0.07 * s, 0.03 * s, 16)  # dysza
        q = P(-0.55, sg * 0.12); obox(key, q[0], q[1], ang + sg * 0.25, 0.3 * s, 0.03 * s, z + 0.3 * s, z + 0.45 * s)  # statecznik
    grp()
    SHIPS.append(dict(x=round((cx + HW) * 100), y=round(cy * 100), size=round(s, 2), ang=round(math.degrees(ang)) % 360))
    if rnd.random() < CART_P:                                       # wózek obsługi przy narożniku
        sx, sy = rnd.choice([-1, 1]), rnd.choice([-1, 1]); q = (cx + sx * w * 0.32, cy + sy * w * 0.32)
        a2 = ang + math.pi / 2 * rnd.choice([0, 1])
        obox('fc1', q[0], q[1], a2, 0.22 * max(s, 0.7), 0.13 * max(s, 0.7), z, z + 0.08)
        obox('cdark', q[0], q[1], a2, 0.06, 0.1 * max(s, 0.7), z + 0.08, z + 0.12)

CONTS = []; LAMPS = []; YARDS = []
def cdims(t):
    return tuple(v * CONT_SCALE for v in CONT_TYPES[t][0])
def container(t, u0, v0, z0, col, ori):
    """kontener: u = wzdłuż długości, v = w poprzek; ori 'x' = długość wzdłuż X, 'y' = wzdłuż Y"""
    L, W, H = cdims(t); k = CONT_SCALE; u1, v1, zt = u0 + L, v0 + W, z0 + H
    def B(key, a0, b0, a1, b1, z_0, z_1):
        if ori == 'x':
            box(key, a0, b0, a1, b1, z_0, z_1)
        else:
            box(key, b0, a0, b1, a1, z_0, z_1)
    if t == 'TANK':                                                 # rama + leżący walec
        e = 0.05 * k
        for (a, b) in ((u0, v0), (u1 - e, v0), (u0, v1 - e), (u1 - e, v1 - e)):
            B('cdark', a, b, a + e, b + e, z0, zt)
        for b in (v0, v1 - e * 0.8):
            B('cdark', u0, b, u1, b + e * 0.8, zt - e, zt); B('cdark', u0, b, u1, b + e * 0.8, z0, z0 + e)
        r = W * 0.42; cu, cv = (u0 + u1) / 2, (v0 + v1) / 2
        rot = Matrix.Rotation(math.pi / 2, 4, 'Y') if ori == 'x' else Matrix.Rotation(math.pi / 2, 4, 'X')
        cx_, cy_ = (cu, cv) if ori == 'x' else (cv, cu)
        bmesh.ops.create_cone(bm_of('tank'), cap_ends=True, segments=24, radius1=r, radius2=r, depth=L - 2.4 * e,
                              matrix=Matrix.Translation((cx_, cy_, z0 + H / 2)) @ rot)
        B('cdark', cu - e, cv - e, cu + e, cv + e, z0 + H / 2, z0 + H / 2 + r + 0.6 * e)
        return
    if t == 'CRATE':                                                # skrzynia wojskowa z listwami
        e = 0.05 * k
        B('crate', u0, v0, u1, v1, z0, zt)
        for (a, b, c_, d_) in ((u0, v0, u1, v0 + e), (u0, v1 - e, u1, v1), (u0, v0, u0 + e, v1), (u1 - e, v0, u1, v1),
                               ((u0 + u1) / 2 - e / 2, v0, (u0 + u1) / 2 + e / 2, v1)):
            B('crate', a, b, c_, d_, zt, zt + 0.4 * e)
        return
    key = 'ct%d' % col
    B(key, u0, v0, u1, v1, z0, zt)
    u = u0 + 0.06 * k                                               # przetłoczenia dachu w poprzek
    while u < u1 - 0.1 * k:
        B(key, u, v0 + 0.03 * k, u + 0.035 * k, v1 - 0.03 * k, zt, zt + 0.012 * k); u += 0.09 * k
    c = 0.06 * k
    for (a, b) in ((u0, v0), (u1 - c, v0), (u0, v1 - c), (u1 - c, v1 - c)):   # narożniki (okucia)
        B('cdark', a, b, a + c, b + c, zt - 0.03 * k, zt + 0.006)
    B('cdark', u1 - 0.015 * k, v0 + c, u1 + 0.004, v1 - c, z0 + 0.05 * k, zt - 0.03 * k)   # drzwi na jednym końcu

def mk_storage(p):
    """plac: kontenery wzdłuż obwodu (środek pusty), wjazd wolny, ogrodzenie z bramą, maszt z lampą w narożniku"""
    ytype = rnd.choices(list(YARD_TYPES), list(YARD_TYPES.values()))[0]; fill = rnd.uniform(*CONT_FILL)
    types_ = YARD_TYPE_SET[ytype]; wts = [CONT_TYPES[t][1] for t in types_]
    m = BEVEL_W + 0.2
    xa, ya, xb, yb = p['xa'] + m, p['ya'] + m, p['xb'] - m, p['yb'] - m - 0.3   # u góry pas na numer płyty
    ends = [(ex, ey, o) for ex, ey, o in ENDS if p['xa'] - 0.2 <= ex <= p['xb'] + 0.2 and p['ya'] - 0.2 <= ey <= p['yb'] + 0.2]
    cx_, cy_ = (p['xa'] + p['xb']) / 2, (p['ya'] + p['yb']) / 2
    # wjazd: wolny korytarz od bramy do środka placu
    gw = ROAD_W / 2 + 0.25; CLEAR = []
    for ex, ey, o in ends:
        if o == 'h':
            CLEAR.append((ex - gw, min(ey, cy_), ex + gw, max(ey, cy_)))
        else:
            CLEAR.append((min(ex, cx_), ey - gw, max(ex, cx_), ey + gw))
    # lampa: narożnik najdalej od wjazdu
    corners = [(p['xa'] + 0.22, p['ya'] + 0.22), (p['xb'] - 0.22, p['ya'] + 0.22), (p['xa'] + 0.22, p['yb'] - 0.22), (p['xb'] - 0.22, p['yb'] - 0.22)]
    lx, ly = max(corners, key=lambda q: min([math.hypot(q[0] - e[0], q[1] - e[1]) for e in ends] or [rnd.random()]))
    CLEAR.append((lx - 0.3, ly - 0.3, lx + 0.3, ly + 0.3))
    cyl('cdark', lx, ly, PANEL_TOP, PANEL_TOP + LAMP_H, 0.04, 12)
    dx, dy = cx_ - lx, cy_ - ly; dl = math.hypot(dx, dy) or 1; dx, dy = dx / dl, dy / dl
    hx, hy = lx + dx * LAMP_REACH, ly + dy * LAMP_REACH
    ang = math.atan2(dy, dx); zt_ = PANEL_TOP + LAMP_H                  # cienkie ramię po skosie od masztu do głowicy
    bmesh.ops.create_cube(bm_of('cdark'), size=1.0, matrix=Matrix.Translation(((lx + hx) / 2, (ly + hy) / 2, zt_ - 0.025)) @
                          Matrix.Rotation(ang, 4, 'Z') @ Matrix.Diagonal((LAMP_REACH, 0.05, 0.05, 1)))
    bmesh.ops.create_cube(bm_of('cdark'), size=1.0, matrix=Matrix.Translation((hx, hy, zt_ - 0.03)) @
                          Matrix.Rotation(ang, 4, 'Z') @ Matrix.Diagonal((0.22, 0.14, 0.06, 1)))         # głowica
    bmesh.ops.create_cube(bm_of('lamp'), size=1.0, matrix=Matrix.Translation((hx, hy, zt_ - 0.065)) @
                          Matrix.Rotation(ang, 4, 'Z') @ Matrix.Diagonal((0.18, 0.1, 0.01, 1)))          # klosz od spodu
    LAMPS.append(dict(x=hx, y=hy, z=PANEL_TOP + LAMP_H - 0.2, tx=cx_, ty=cy_))
    # ogrodzenie: słupki + 3 druty, brama (żółte słupki) przy każdym wjeździe
    if FENCE:
        fi = BEVEL_W + 0.1; fx0, fy0, fx1, fy1 = p['xa'] + fi, p['ya'] + fi, p['xb'] - fi, p['yb'] - fi
        gates = []
        for ex, ey, o in ends:
            gates.append((('h', ex) if o == 'h' else ('v', ey), ey if o == 'h' else ex))
        def in_gate(side_o, side_c, t_):
            return any(go == side_o and abs(gc - side_c) < 0.3 and abs(t_ - gp) < ROAD_W / 2 + 0.15 for (go, gp), gc in gates)
        sides = [('h', fy0, fx0, fx1), ('h', fy1, fx0, fx1), ('v', fx0, fy0, fy1), ('v', fx1, fy0, fy1)]
        for so, sc, t0, t1 in sides:
            n = max(2, int((t1 - t0) / 0.05)); st = (t1 - t0) / n
            runs = []; cur = None
            for i in range(n):                                      # druty w ciągłych odcinkach (przerwa na bramę)
                a, b = t0 + i * st, t0 + (i + 1) * st
                if in_gate(so, sc, (a + b) / 2):
                    cur = None; continue
                if cur is None:
                    cur = [a, b]; runs.append(cur)
                else:
                    cur[1] = b
            for a, b in runs:
                for zh in (0.12, 0.26, FENCE_H):
                    if so == 'h':
                        box('fence', a, sc - 0.006, b, sc + 0.006, PANEL_TOP + zh - 0.012, PANEL_TOP + zh)
                    else:
                        box('fence', sc - 0.006, a, sc + 0.006, b, PANEL_TOP + zh - 0.012, PANEL_TOP + zh)
            t = t0
            while t <= t1 + 1e-6:                                   # słupki co ~0,5 m
                if not in_gate(so, sc, t):
                    px, py = (t, sc) if so == 'h' else (sc, t)
                    cyl('fence', px, py, PANEL_TOP, PANEL_TOP + FENCE_H + 0.02, 0.02, 8)
                t += (t1 - t0) / max(1, round((t1 - t0) / 0.5))
        for (go, gp), gc in gates:                                  # słupki bramy
            for sgn in (-1, 1):
                px, py = (gp + sgn * (ROAD_W / 2 + 0.17), gc) if go == 'h' else (gc, gp + sgn * (ROAD_W / 2 + 0.17))
                px = min(max(px, fx0), fx1); py = min(max(py, fy0), fy1)
                box('mk_y', px - 0.035, py - 0.035, px + 0.035, py + 0.035, PANEL_TOP, PANEL_TOP + FENCE_H + 0.06)
    # kontenery wzdłuż obwodu: pasy dolny/górny (wzdłuż X), lewy/prawy (wzdłuż Y), środek pusty
    W0 = 0.48 * CONT_SCALE; gap = 0.07
    depth = W0 + gap                                                # dłuższe boki: 1 rząd; krótsze: 2 rzędy, gdy plac gęsty
    bands = [('x', ya, xa, xb, +1), ('x', yb - W0, xa, xb, -1)]
    for r_ in range(2 if fill > 0.7 else 1):
        bands.append(('y', xa + r_ * (W0 + gap), ya + depth, yb - depth, +1))
        bands.append(('y', xb - W0 - r_ * (W0 + gap), ya + depth, yb - depth, -1))
    blocked = lambda x0_, y0_, x1_, y1_: any(x0_ < c[2] and x1_ > c[0] and y0_ < c[3] and y1_ > c[1] for c in CLEAR)
    n_ = 0
    for ori, v0, t0, t1, _ in bands:
        u = t0 + rnd.uniform(0, 0.15)
        while u < t1:
            t = rnd.choices(types_, wts)[0]; L, W, H = cdims(t)
            if u + L > t1:
                fit = [t_ for t_ in types_ if u + cdims(t_)[0] <= t1]
                if not fit:
                    break
                t = rnd.choice(fit); L, W, H = cdims(t)
            rect = (u, v0, u + L, v0 + W) if ori == 'x' else (v0, u, v0 + W, u + L)
            if rnd.random() < fill and not blocked(*rect):
                col = rnd.randrange(len(CONT_COLS)); z = PANEL_TOP; lvl = 0
                while True:
                    grp('DS_cont_%s_%04d' % (t, len(CONTS) + 1)); container(t, u, v0, z, col, ori); grp(); n_ += 1
                    CONTS.append(dict(type=t, x=round(((rect[0] + rect[2]) / 2 + HW) * 100), y=round((rect[1] + rect[3]) / 2 * 100),
                                      level=lvl, ori=ori, yard=len(YARDS),
                                      color='#%02x%02x%02x' % CONT_COLS[col] if t not in ('TANK', 'CRATE') else t.lower()))
                    z += H + (0.01 if t not in ('TANK', 'CRATE') else 0.015); lvl += 1
                    if lvl >= 3 or t == 'C40' and lvl >= 2 or rnd.random() > CONT_STACK * (0.5 + fill * 0.5):
                        break
                    col = rnd.randrange(len(CONT_COLS)) if rnd.random() < 0.6 else col
            u += L + rnd.choice([0.05, 0.05, 0.08, 0.2]) * (1.6 - fill)
    YARDS.append(dict(type=ytype, fill=round(fill, 2), containers=n_, x=round((cx_ + HW) * 100), y=round(cy_ * 100)))

FUELS = []; FUEL_YARDS = []
def mk_fuel(p):
    """skład paliwa: od wjazdu pas z pompownią i dystrybutorami, w głębi zbiorniki w obwałowaniu i/lub cysterny na stanowiskach"""
    ftype = rnd.choices(list(FUEL_TYPES), list(FUEL_TYPES.values()))[0]
    ends = [(ex, ey, o) for ex, ey, o in ENDS if p['xa'] - 0.2 <= ex <= p['xb'] + 0.2 and p['ya'] - 0.2 <= ey <= p['yb'] + 0.2]
    ex, ey, o = ends[0] if ends else ((p['xa'] + p['xb']) / 2, p['ya'], 'h')
    side = ('bottom' if abs(ey - p['ya']) < abs(ey - p['yb']) else 'top') if o == 'h' else ('left' if abs(ex - p['xa']) < abs(ex - p['xb']) else 'right')
    xa, ya, xb, yb = p['xa'], p['ya'], p['xb'], p['yb']
    Wp, Hp = (xb - xa, yb - ya) if side in ('bottom', 'top') else (yb - ya, xb - xa)
    def W(u, v):                                                    # lokalne (u wzdłuż boku z wjazdem, v w głąb) -> świat
        return {'bottom': (xa + u, ya + v), 'top': (xb - u, yb - v), 'left': (xa + v, yb - u), 'right': (xb - v, ya + u)}[side]
    ue = {'bottom': ex - xa, 'top': xb - ex, 'left': yb - ey, 'right': ey - ya}[side]
    def B(key, u0, v0, u1, v1, z0, z1):
        (ax, ay), (bx, by) = W(u0, v0), W(u1, v1)
        box(key, min(ax, bx), min(ay, by), max(ax, bx), max(ay, by), z0, z1)
    p['busy'] = []                                                  # zajęte prostokąty (numer płyty szuka wolnego rogu)
    def free(u0, v0, u1, v1):
        (ax, ay), (bx, by) = W(u0, v0), W(u1, v1)
        p['busy'].append((min(ax, bx), min(ay, by), max(ax, bx), max(ay, by)))
        return True
    vaxis = 'y' if side in ('bottom', 'top') else 'x'
    def hcyl(key, u, v0, v1, z, r):                                 # leżący walec wzdłuż v
        (cx, cy) = W(u, (v0 + v1) / 2)
        rot = Matrix.Rotation(math.pi / 2, 4, 'X') if vaxis == 'y' else Matrix.Rotation(math.pi / 2, 4, 'Y')
        bmesh.ops.create_cone(bm_of(key), cap_ends=True, segments=20, radius1=r, radius2=r, depth=abs(v1 - v0), matrix=Matrix.Translation((cx, cy, z)) @ rot)
    gw = ROAD_W / 2 + 0.2; F = FUEL_FRONT; mg = BEVEL_W + 0.18
    # pas przedni: pompownia + dystrybutory po stronie dalszej od wjazdu, żółta linia graniczna
    pu = (mg, mg + 0.4) if ue > Wp / 2 else (Wp - mg - 0.4, Wp - mg)
    if free(pu[0], 0.2, pu[1], F - 0.1):                             # pompownia + dystrybutory
        B('p1', pu[0], F - 0.42, pu[1], F - 0.1, PANEL_TOP, PANEL_TOP + 0.26); B('cdark', pu[0] + 0.03, F - 0.39, pu[1] - 0.03, F - 0.13, PANEL_TOP + 0.26, PANEL_TOP + 0.28)
    for k_ in range(2):
        du = (pu[0] + 0.06 + k_ * 0.2) if ue > Wp / 2 else (pu[1] - 0.14 - k_ * 0.2)
        B('mk_r', du, 0.25 + mg * 0.5, du + 0.08, 0.25 + mg * 0.5 + 0.14, PANEL_TOP, PANEL_TOP + 0.17)
    for (u0, u1) in ((mg, ue - gw), (ue + gw, Wp - mg)):
        if u1 - u0 > 0.1:
            B('mk_y', u0, F, u1, F + 0.04, Z, Z + 0.001)
    # głąb: zbiorniki (obwałowanie) i/lub stanowiska cystern
    v0b, v1b = F + 0.15, Hp - mg
    zones = {'tanks': [('T', mg, Wp - mg)], 'trucks': [('C', mg, Wp - mg)]}.get(ftype)
    if zones is None:
        cut = rnd.uniform(0.45, 0.6) * Wp; zones = [('T', mg, cut - 0.05), ('C', cut + 0.05, Wp - mg)] if rnd.random() < 0.5 else [('C', mg, Wp - cut - 0.05), ('T', Wp - cut + 0.05, Wp - mg)]
    n_ = 0; pipes = []
    for kind_, u0, u1 in zones:
        if kind_ == 'T':
            zw, zh = u1 - u0, v1b - v0b
            n = rnd.choice([1, 2, 2, 3, 4, 4]) if zw > 1.6 else rnd.choice([1, 2, 2])
            cols_ = 2 if n >= 2 and zw >= zh * 0.8 else 1; rows_ = int(math.ceil(n / cols_))
            if cols_ == 1 and n >= 2:
                rows_ = 2 if zh > 1.2 else 1; cols_ = 1 if rows_ == 2 else 2
            cw, ch = zw / cols_, zh / rows_; r = min(cw, ch) / 2 - 0.09
            placed = []
            for i in range(rows_):
                for j in range(cols_):
                    if len(placed) >= n:
                        break
                    cu, cv = u0 + (j + 0.5) * cw, v0b + (i + 0.5) * ch
                    if r < 0.15 or not free(cu - r, cv - r, cu + r, cv + r):
                        continue
                    placed.append((cu, cv))
            if not placed:
                continue
            # obwałowanie (niski betonowy murek) dookoła zbiorników
            bu0 = min(c[0] for c in placed) - r - 0.07; bu1 = max(c[0] for c in placed) + r + 0.07
            bv0 = min(c[1] for c in placed) - r - 0.07; bv1 = max(c[1] for c in placed) + r + 0.07
            t_ = 0.05; hz = PANEL_TOP + 0.1
            for (a0, b0, a1, b1) in ((bu0, bv0, bu1, bv0 + t_), (bu0, bv1 - t_, bu1, bv1), (bu0, bv0, bu0 + t_, bv1), (bu1 - t_, bv0, bu1, bv1)):
                B('concrete', a0, b0, a1, b1, PANEL_TOP, hz)
            for (cu, cv) in placed:
                h_ = rnd.uniform(*FUEL_TANK_H); ci = rnd.randrange(len(FUEL_TANK_COLS)); key = 'ft%d' % ci
                wx, wy = W(cu, cv); zt = PANEL_TOP + h_
                grp('DS_tank_%03d' % (len(FUELS) + 1))
                cyl(key, wx, wy, PANEL_TOP, zt, r, 40)
                cyl(key, wx, wy, zt, zt + 0.03, r * 0.96, 40)                       # dach
                ring('mk_r' if ci != 2 else 'mk_w', wx, wy, r * 0.8, r * 0.72, zt + 0.031)   # pas na dachu
                cyl('metal', wx, wy, zt + 0.03, zt + 0.08, 0.035, 12)               # odpowietrznik
                a_ = rnd.uniform(0, 2 * math.pi)
                hx_, hy_ = wx + math.cos(a_) * r * 0.45, wy + math.sin(a_) * r * 0.45
                box('cdark', hx_ - 0.04, hy_ - 0.04, hx_ + 0.04, hy_ + 0.04, zt + 0.03, zt + 0.045)   # właz
                lx_, ly_ = wx + math.cos(a_ + 2.2) * (r + 0.02), wy + math.sin(a_ + 2.2) * (r + 0.02)
                box('cdark', lx_ - 0.03, ly_ - 0.03, lx_ + 0.03, ly_ + 0.03, PANEL_TOP, zt + 0.06)   # drabina
                grp()
                FUELS.append(dict(type='tank', x=round((wx + HW) * 100), y=round(wy * 100), r=round(r * 100), h=round(h_ * 100), yard=len(FUEL_YARDS)))
                pipes.append((cu, cv - r)); n_ += 1
            for (pu_, pv_) in pipes:                                # rurociąg do pompowni
                um = (pu[0] + pu[1]) / 2
                B('metal', pu_ - 0.02, F - 0.1, pu_ + 0.02, pv_, PANEL_TOP + 0.03, PANEL_TOP + 0.07)
                B('metal', min(pu_, um) - 0.02, F - 0.14, max(pu_, um) + 0.02, F - 0.1, PANEL_TOP + 0.03, PANEL_TOP + 0.07)
            pipes = []
        else:                                                       # stanowiska cystern: prostopadle do pasa wjazdu, kabiną do wjazdu
            TL, TWd, gap = 1.0, 0.32, 0.14
            n = int((u1 - u0 + gap) / (TWd + gap))
            if n < 1:
                continue
            us = u0 + ((u1 - u0) - (n * TWd + (n - 1) * gap)) / 2
            vtl = v0b + 0.05
            for i in range(n + 1):                                  # białe linie stanowisk
                lu = us - gap / 2 + i * (TWd + gap)
                B('mk_w', lu - 0.015, vtl - 0.05, lu + 0.015, vtl + TL + 0.05, Z, Z + 0.001)
            for i in range(n):
                cu = us + i * (TWd + gap) + TWd / 2
                if rnd.random() > 0.8 or not free(cu - TWd / 2, vtl, cu + TWd / 2, vtl + TL):
                    continue                                        # puste stanowisko
                ci = rnd.randrange(len(FUEL_CAB_COLS)); tk = rnd.choice(['tank', 'ft0', 'ft1'])
                grp('DS_fueltruck_%03d' % (len(FUELS) + 1))
                B('fc%d' % ci, cu - TWd / 2, vtl, cu + TWd / 2, vtl + 0.26, PANEL_TOP + 0.04, PANEL_TOP + 0.3)        # kabina
                B('cdark', cu - TWd / 2 + 0.03, vtl - 0.005, cu + TWd / 2 - 0.03, vtl + 0.06, PANEL_TOP + 0.18, PANEL_TOP + 0.31)   # szyba
                B('cdark', cu - TWd / 2 + 0.02, vtl + 0.26, cu + TWd / 2 - 0.02, vtl + TL, PANEL_TOP + 0.04, PANEL_TOP + 0.12)     # podwozie
                hcyl(tk, cu, vtl + 0.3, vtl + TL - 0.02, PANEL_TOP + 0.12 + 0.14, 0.14)                        # zbiornik
                B('cdark', cu - 0.05, vtl + 0.3 + (TL - 0.32) / 2 - 0.05, cu + 0.05, vtl + 0.3 + (TL - 0.32) / 2 + 0.05, PANEL_TOP + 0.12, PANEL_TOP + 0.42)  # właz
                grp()
                wx, wy = W(cu, vtl + TL / 2)
                FUELS.append(dict(type='truck', x=round((wx + HW) * 100), y=round(wy * 100), ori=vaxis, yard=len(FUEL_YARDS)))
                n_ += 1
    cx_, cy_ = (xa + xb) / 2, (ya + yb) / 2
    FUEL_YARDS.append(dict(type=ftype, objects=n_, x=round((cx_ + HW) * 100), y=round(cy_ * 100)))

# ---------- płyty: bryła, numer (bez numeru na lądowiskach), znaki obiektów ----------
def hits_road(x0_, y0_, x1_, y1_):                              # czy prostokąt numeru wchodzi na drogę albo połączenie
    for ln in LINES:
        for (ax, ay), (bx, by) in zip(ln['pts'][:-1], ln['pts'][1:]):
            if not (x1_ < min(ax, bx) - ROAD_W / 2 - 0.05 or x0_ > max(ax, bx) + ROAD_W / 2 + 0.05 or
                    y1_ < min(ay, by) - ROAD_W / 2 - 0.05 or y0_ > max(ay, by) + ROAD_W / 2 + 0.05):
                return True
    return any(x0_ - TAB_W / 2 - 0.1 < j_['x'] < x1_ + TAB_W / 2 + 0.1 and y0_ - TAB_W / 2 - 0.1 < j_['y'] < y1_ + TAB_W / 2 + 0.1 for j_ in JOINTS)
cnt = {}
ROADP = {grid[r_][c_] for (r_, c_) in ROADC if isinstance(grid[r_][c_], int)}
STRUCTS = []
def detail_ok(p, x0_, y0_, x1_, y1_, z):
    m_ = BEVEL_W + 0.1
    if x0_ < p['xa'] + m_ or x1_ > p['xb'] - m_ or y0_ < p['ya'] + m_ or y1_ > p['yb'] - m_:
        return False
    if hits_road(x0_, y0_, x1_, y1_) or any(x0_ < b_[2] + 0.08 and x1_ > b_[0] - 0.08 and y0_ < b_[3] + 0.08 and y1_ > b_[1] - 0.08 for b_ in p.get('busy', [])):
        return False
    p.setdefault('busy', []).append((x0_, y0_, x1_, y1_)); return True
def panel_details(p, z):
    w, h = p['xb'] - p['xa'], p['yb'] - p['ya']
    for sx, sy in ((0, 0), (1, 0), (0, 1), (1, 1)):                 # śruby w narożnikach
        bx = p['xa'] + 0.14 if sx == 0 else p['xb'] - 0.14; by = p['ya'] + 0.14 if sy == 0 else p['yb'] - 0.14
        if not hits_road(bx - 0.05, by - 0.05, bx + 0.05, by + 0.05):
            cyl('metal', bx, by, z, z + 0.012, 0.028, 8)
    if p['kind'] != 'plain' or DETAIL <= 0:
        return
    for _ in range(int(round((w * h) / 4.5 * DETAIL)) + 1):
        what = rnd.choices(['vent', 'hatch', 'cable', None], [0.3, 0.25, 0.12, 0.33])[0]
        if what == 'vent':                                          # kratka wentylacyjna
            vw, vh = rnd.choice([(0.6, 0.3), (0.3, 0.6), (0.45, 0.45)]); x_ = rnd.uniform(p['xa'], p['xb'] - vw); y_ = rnd.uniform(p['ya'], p['yb'] - vh)
            if detail_ok(p, x_, y_, x_ + vw, y_ + vh, z):
                box('seam', x_, y_, x_ + vw, y_ + vh, z - 0.03, z + 0.002)
                if vw >= vh:
                    t_ = x_ + 0.05
                    while t_ < x_ + vw - 0.04:
                        box('p1', t_, y_ + 0.03, t_ + 0.025, y_ + vh - 0.03, z - 0.03, z - 0.004); t_ += 0.07
                else:
                    t_ = y_ + 0.05
                    while t_ < y_ + vh - 0.04:
                        box('p1', x_ + 0.03, t_, x_ + vw - 0.03, t_ + 0.025, z - 0.03, z - 0.004); t_ += 0.07
        elif what == 'hatch':                                       # właz serwisowy: obrys szczeliny, uchwyt
            a_ = rnd.choice([0.4, 0.5]); x_ = rnd.uniform(p['xa'], p['xb'] - a_); y_ = rnd.uniform(p['ya'], p['yb'] - a_)
            if detail_ok(p, x_, y_, x_ + a_, y_ + a_, z):
                for (u0, v0, u1, v1) in ((x_, y_, x_ + a_, y_ + 0.015), (x_, y_ + a_ - 0.015, x_ + a_, y_ + a_), (x_, y_, x_ + 0.015, y_ + a_), (x_ + a_ - 0.015, y_, x_ + a_, y_ + a_)):
                    flat('seam', u0, v0, u1, v1, z + 0.002)
                box('metal', x_ + a_ * 0.35, y_ + a_ * 0.45, x_ + a_ * 0.65, y_ + a_ * 0.55, z, z + 0.015)
                for (bx, by) in ((x_ + 0.05, y_ + 0.05), (x_ + a_ - 0.05, y_ + 0.05), (x_ + 0.05, y_ + a_ - 0.05), (x_ + a_ - 0.05, y_ + a_ - 0.05)):
                    cyl('metal', bx, by, z, z + 0.008, 0.015, 6)
        elif what == 'cable':                                       # kanał kablowy z pokrywami
            if w >= h:
                L_ = rnd.uniform(1.0, max(1.01, w - 0.4)); x_ = rnd.uniform(p['xa'], p['xb'] - L_); y_ = rnd.uniform(p['ya'], p['yb'] - 0.12)
                if detail_ok(p, x_, y_, x_ + L_, y_ + 0.12, z):
                    flat('seam', x_, y_, x_ + L_, y_ + 0.12, z + 0.002); t_ = x_ + 0.02
                    while t_ < x_ + L_ - 0.3:
                        box('metal', t_, y_ + 0.015, t_ + 0.26, y_ + 0.105, z, z + 0.006); t_ += 0.3
            else:
                L_ = rnd.uniform(1.0, max(1.01, h - 0.4)); y_ = rnd.uniform(p['ya'], p['yb'] - L_); x_ = rnd.uniform(p['xa'], p['xb'] - 0.12)
                if detail_ok(p, x_, y_, x_ + 0.12, y_ + L_, z):
                    flat('seam', x_, y_, x_ + 0.12, y_ + L_, z + 0.002); t_ = y_ + 0.02
                    while t_ < y_ + L_ - 0.3:
                        box('metal', x_ + 0.015, t_, x_ + 0.105, t_ + 0.26, z, z + 0.006); t_ += 0.3
TXS = []; rnd_tx = random.Random(SEED + 21)
def beam(key, P, Q, t):                                            # belka o przekroju t × t między dwoma punktami
    P, Q = Vector(P), Vector(Q); d_ = Q - P
    bmesh.ops.create_cube(bm_of(key), size=1.0, matrix=Matrix.Translation((P + Q) / 2) @ d_.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((t, t, d_.length, 1)))
def station(x, y, z):
    """v20: stacja nadawcza – fundament, szafa z aparaturą, zwężająca się kratownica, panele nadawcze, iglica"""
    hx = rnd_tx.uniform(*TX_H); hm = hx - 0.22; r0, r1 = 0.17, 0.06
    box('concrete', x - 0.32, y - 0.32, x + 0.32, y + 0.32, z, z + 0.06)
    sx = rnd_tx.choice([-1, 1])
    box('cdark', x + sx * 0.3 - 0.08, y - 0.24, x + sx * 0.3 + 0.08, y + 0.02, z + 0.06, z + 0.3)
    cor = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    def at(c, h):
        r = r0 + (r1 - r0) * h / hm
        return (x + c[0] * r, y + c[1] * r, z + h)
    for c in cor:
        beam('metal', at(c, 0.0), at(c, hm), 0.034)
    n = 5; hs = [hm * (1 - (1 - i / n) ** 1.25) for i in range(n + 1)]
    for i in range(1, n + 1):
        for k in range(4):
            a_, b_ = cor[k], cor[(k + 1) % 4]
            beam('metal', at(a_, hs[i]), at(b_, hs[i]), 0.022)
            beam('metal', at(a_ if i % 2 else b_, hs[i - 1]), at(b_ if i % 2 else a_, hs[i]), 0.02)
    cyl('cdark', x, y, z + hm, z + hm + 0.03, 0.13, 16)                        # pomost
    cyl('metal', x, y, z + hm, z + hx, 0.022, 10)                              # iglica
    a0 = rnd_tx.uniform(0, math.pi)
    for i in range(3):                                                         # pionowe panele nadawcze
        a_ = a0 + i * 2 * math.pi / 3
        obox('ft0', x + math.cos(a_) * 0.17, y + math.sin(a_) * 0.17, a_, 0.04, 0.12, z + hm - 0.42, z + hm - 0.04)
        beam('cdark', (x, y, z + hm - 0.2), (x + math.cos(a_) * 0.16, y + math.sin(a_) * 0.16, z + hm - 0.2), 0.025)
    TXS.append((x, y, z + hx))
    STRUCTS.append(dict(type='transmitter', x=round((x + HW) * 100), y=round(y * 100), h=round(hx * 100)))
def structure(p, z):
    # wysoka konstrukcja na płycie: komin, estakada rur, stacja nadawcza (długie cienie, głębia)
    w, h = p['xb'] - p['xa'], p['yb'] - p['ya']; cx_, cy_ = (p['xa'] + p['xb']) / 2, (p['ya'] + p['yb']) / 2
    t = rnd.choices(['stack', 'pipes', 'mast', 'dish'], [0.3, 0.3, 0.2, 0.2])[0]
    if t == 'stack':
        n = 2 if w * h > 5 and rnd.random() < 0.5 else 1
        for i in range(n):
            r = rnd.uniform(0.22, 0.32); hx = rnd.uniform(1.2, 2.2)
            x_ = cx_ + (i - (n - 1) / 2) * (r * 2.6) * (1 if w >= h else 0); y_ = cy_ + (i - (n - 1) / 2) * (r * 2.6) * (0 if w >= h else 1)
            if not detail_ok(p, x_ - r - 0.12, y_ - r - 0.12, x_ + r + 0.12, y_ + r + 0.12, z):
                continue
            box('cdark', x_ - r - 0.1, y_ - r - 0.1, x_ + r + 0.1, y_ + r + 0.1, z, z + 0.15)
            cyl('metal', x_, y_, z + 0.15, z + hx, r, 24)
            cyl('mk_r', x_, y_, z + hx - 0.25, z + hx - 0.12, r + 0.005, 24)          # czerwony pas
            cyl('cdark', x_, y_, z + hx, z + hx + 0.03, r + 0.03, 24); cyl('seam', x_, y_, z + hx + 0.03, z + hx + 0.031, r * 0.75, 24)
            STRUCTS.append(dict(type='stack', x=round((x_ + HW) * 100), y=round(y_ * 100), h=round(hx * 100)))
    elif t == 'pipes':
        along_x = w >= h; L_ = (w if along_x else h) - 0.5; hz = rnd.uniform(0.45, 0.8); n = rnd.randint(2, 4)
        if along_x:
            x0_, x1_ = p['xa'] + 0.25, p['xb'] - 0.25; y0_ = cy_ - n * 0.12
            if not detail_ok(p, x0_, y0_ - 0.1, x1_, y0_ + n * 0.24 + 0.1, z):
                return
            t_ = x0_
            while t_ <= x1_:
                box('cdark', t_ - 0.03, y0_ - 0.06, t_ + 0.03, y0_ + n * 0.24 + 0.06, z, z + hz); t_ += 0.8
            for i in range(n):
                r = rnd.uniform(0.05, 0.09); hcone(rnd.choice(['metal', 'metal', 'ft2', 'ft1']), cx_, y0_ + 0.12 + i * 0.24, z + hz + r, 0.0, r, r, L_ + 0.4, 14)
        else:
            y0_, y1_ = p['ya'] + 0.25, p['yb'] - 0.25; x0_ = cx_ - n * 0.12
            if not detail_ok(p, x0_ - 0.1, y0_, x0_ + n * 0.24 + 0.1, y1_, z):
                return
            t_ = y0_
            while t_ <= y1_:
                box('cdark', x0_ - 0.06, t_ - 0.03, x0_ + n * 0.24 + 0.06, t_ + 0.03, z, z + hz); t_ += 0.8
            for i in range(n):
                r = rnd.uniform(0.05, 0.09); hcone(rnd.choice(['metal', 'metal', 'ft2', 'ft1']), x0_ + 0.12 + i * 0.24, cy_, z + hz + r, math.pi / 2, r, r, L_ + 0.4, 14)
        STRUCTS.append(dict(type='pipes', x=round((cx_ + HW) * 100), y=round(cy_ * 100), h=round(hz * 100)))
    elif t == 'mast':
        x_, y_ = cx_ + rnd.uniform(-w / 4, w / 4), cy_ + rnd.uniform(-h / 4, h / 4); hx = rnd.uniform(2.2, 3.2)
        if not detail_ok(p, x_ - 0.35, y_ - 0.35, x_ + 0.35, y_ + 0.35, z):
            return
        station(x_, y_, z)
    else:
        x_, y_ = cx_, cy_; r = min(w, h) * 0.28
        if not detail_ok(p, x_ - r - 0.1, y_ - r - 0.1, x_ + r + 0.1, y_ + r + 0.1, z):
            return
        rnd.uniform(0, 2 * math.pi)                                # (dawny obrót anteny – układ reszty planszy bez zmian)
        station(x_, y_, z)
for p in sorted([q for q in PANELS if not q.get('dead')], key=lambda q: (q['r'], q['c'])):
    p['top'] = PANEL_TOP
    if p['kind'] == 'plain' and p['id'] not in ROADP:
        u_ = rnd.random()
        if u_ < RAISE_P:
            p['top'] = PANEL_TOP + rnd.uniform(*RAISE_H)
        elif u_ < RAISE_P + SINK_P:
            p['top'] = PANEL_TOP - SINK_H
    panel_poly(rnd.choice(['p0', 'p1', 'p2']), outline(p), p['top'], BEVEL_W)
    if p['kind'] == 'plain' and p['id'] not in ROADP and (p['xb'] - p['xa']) * (p['yb'] - p['ya']) >= 4.4 and rnd.random() < STRUCT_P:
        structure(p, p['top'])                                     # najpierw konstrukcja, potem drobne detale wokół niej
    panel_details(p, p['top'])
    if p['kind'] == 'landing':
        pad(p)
        if rnd.random() < SHIP_P:
            ship(p)
        continue
    if p['kind'] == 'storage':
        mk_storage(p)
    elif p['kind'] == 'fuel':
        mk_fuel(p)
    k = p['sec']; cnt[k] = cnt.get(k, 0) + 1; p['n'] = cnt[k]
    w_ = p['xb'] - p['xa']; ls = min(LABEL_SIZE, w_ * 0.2); lw = ls * 4.0; m = BEVEL_W + 0.12
    for (ax_, ay_, al) in ((p['xb'] - m, p['yb'] - m, 'RIGHT'), (p['xa'] + m, p['yb'] - m, 'LEFT'), (p['xb'] - m, p['ya'] + m + ls, 'RIGHT'),
                           (p['xa'] + m, p['ya'] + m + ls, 'LEFT')):   # numer: prawy górny róg; jeśli zajęty – lewy górny / prawy dolny / lewy dolny
        rx0 = ax_ - lw if al == 'RIGHT' else ax_
        busy = any(rx0 < b_[2] + 0.05 and rx0 + lw > b_[0] - 0.05 and ay_ - ls * 1.1 < b_[3] + 0.05 and ay_ > b_[1] - 0.05 for b_ in p.get('busy', []))
        if not busy and not hits_road(rx0, ay_ - ls * 1.1, rx0 + lw, ay_):
            label("S#%02d.P#%03d" % (k, cnt[k]), ax_, ay_, ls, 'label', p['top'], align_x=al, font=PLATE_FONT)
            break

# warstwa gruntu (paralaksa): dodatkowe kamienie rozsiane na kaflu gruntu – tylko w osobnym renderze
if GROUND_LAYER:
    MATS['rock2'] = MATS['rock']
    for _ in range(int(WIDTH * TILE_G * 0.5)):
        rr = rnd.uniform(0.05, 0.22)
        bmesh.ops.create_icosphere(bm_of('rock2'), subdivisions=1, radius=rr,
            matrix=Matrix.Translation((rnd.uniform(-HW, HW), rnd.uniform(0, TILE_G), -0.1)) @ Matrix.Diagonal((1, rnd.uniform(0.6, 1.2), 0.5, 1)))
# prześwity: kamienie na gruncie
for r in range(MROWS):
    for c in range(COLS):
        if grid[r][c] == 'H':
            for _ in range(rnd.randint(1, 4)):
                rr = rnd.uniform(0.05, 0.22)
                bmesh.ops.create_icosphere(bm_of('rock'), subdivisions=1, radius=rr,
                    matrix=Matrix.Translation((x0 + (c + rnd.uniform(0.15, 0.85)) * M, (r + rnd.uniform(0.15, 0.85)) * M, -0.1)) @ Matrix.Diagonal((1, rnd.uniform(0.6, 1.2), 0.5, 1)))

# v20: kamienie na gruncie po bokach planszy (osobny generator – układ reszty planszy bez zmian)
rnd_s = random.Random(SEED + 20)
for _ in range(int(2 * (GROUND_HW - HW) * Y_END * 0.3)):
    rr = rnd_s.uniform(0.05, 0.22); sx_ = rnd_s.choice([-1, 1]) * rnd_s.uniform(HW + 0.25, GROUND_HW - 0.2)
    bmesh.ops.create_icosphere(bm_of('rock'), subdivisions=1, radius=rr,
        matrix=Matrix.Translation((sx_, rnd_s.uniform(0, Y_END), -0.1)) @ Matrix.Diagonal((1, rnd_s.uniform(0.6, 1.2), 0.5, 1)))

# ---------- napis sekcji: blok w lewym dolnym rogu płyty, znak „>” tuż za blokiem ----------
names = list(TESTERS); rnd.shuffle(names)
SEC_OUT = []
for k in range(1, SECTIONS + 1):
    p = SEC_PANEL[k]
    nick = names[(k - 1) % len(names)]; area = AREAS[(k - 1) % len(AREAS)]
    w = p['xb'] - p['xa']; h = p['yb'] - p['ya']
    mx, my = BEVEL_W + SECTION_MARGIN[0], BEVEL_W + SECTION_MARGIN[1]
    o1, _, _ = label("SECTION #%02d" % k, 0, 0, 1.0, 'section', PANEL_TOP, align_x='RIGHT', align_y='BOTTOM')
    o2, _, _ = label("%s %s" % (nick, area), 0, 0, 1.0, 'section', PANEL_TOP, align_x='RIGHT', align_y='BOTTOM')
    bpy.context.view_layer.update()
    k1w, k1h, k2w, k2h = o1.dimensions.x, o1.dimensions.y, o2.dimensions.x, o2.dimensions.y
    s1 = SECTION_SIZE
    for _ in range(3):
        tw = k1w * s1; s2 = min(s1, tw / k2w)
        th = k1h * s1 + SECTION_GAP + k2h * s2; cw = 0.55 * th
        f = min(1.0, (w - 2 * mx - cw - 0.05) / tw, (h - 2 * my - 0.35) / th)
        s1 *= f
    tw = k1w * s1; s2 = min(s1, tw / k2w); h1, h2 = k1h * s1, k2h * s2; th = h1 + SECTION_GAP + h2; cw = 0.55 * th
    o1.data.size = s1; o2.data.size = s2
    tx = p['xa'] + mx + tw; yb = p['ya'] + my
    o2.location = (tx, yb, PANEL_TOP + 0.004)
    o1.location = (tx, yb + h2 + SECTION_GAP, PANEL_TOP + 0.004)
    chevron(tx + 0.05 + cw / 2, yb + th / 2, cw, th * 1.08, cw * 0.46, PANEL_TOP + 0.005, 'section', 1)
    SEC_OUT.append(dict(section=k, nick=nick, area=area, y=round(p['ya'] * 100), size_m=[round(s1, 2), round(s2, 2)]))

# ---------- v16: siatki → kawałki planszy statycznej (ST_NN) i osobne obiekty do zniszczenia (DS_…) ----------
N_CH = int(math.ceil(Y_END / CHUNK_LEN))
GRCH = [[bmesh.new(), {}] for _ in range(N_CH)]                   # v20: grunt osobno
CH = [[bmesh.new(), {}] for _ in range(N_CH)]                     # kawałek: siatka + {klucz materiału: indeks}
def chunk_of(y):
    return min(N_CH - 1, max(0, int(y // CHUNK_LEN)))
def under_panel(x, y):
    c_, r_ = int((x - x0) // M), int(y // M)
    if not (0 <= c_ < COLS and 0 <= r_ < MROWS) or abs(x) > HW - 0.1:
        return False
    for dc in (-1, 0, 1):                                           # margines: sąsiednie pola też bez prześwitu
        for dr in (-1, 0, 1):
            cc, rr = int((x + dc * 0.1 - x0) // M), int((y + dr * 0.1) // M)
            if not (0 <= cc < COLS and 0 <= rr < MROWS) or grid[rr][cc] in (None, 'H'):
                return False
    return True
def split_static(src, key):
    """ściany siatki src rozdzielone na kawałki planszy wg środka ściany (wierzchołki kopiowane osobno do każdego kawałka)"""
    vms = {}
    src.normal_update()
    for f in src.faces:
        if f.normal.z < -0.99:                                      # spody (płyt, kontenerów) nigdy nie widać – nie zajmują tekstury
            continue
        fc = f.calc_center_median()
        if key == 'ground' and under_panel(fc.x, fc.y):            # grunt pod płytami niewidoczny – nie zajmuje tekstury
            continue
        ci = chunk_of(fc.y)
        dst, keys = GRCH[ci] if key == 'ground' else CH[ci]
        mi = keys.setdefault(key, len(keys))
        vm = vms.setdefault(ci, {})
        vs = []
        for v in f.verts:
            nv = vm.get(v)
            if nv is None:
                nv = vm[v] = dst.verts.new(v.co)
            vs.append(nv)
        try:
            nf = dst.faces.new(vs)
        except ValueError:                                          # ściana już jest (zdublowana) – pomijam
            continue
        nf.material_index = mi; nf.smooth = f.smooth
def copy_into(src, dst, mi):
    vm = {v: dst.verts.new(v.co) for v in src.verts}
    src.normal_update()
    for f in src.faces:
        if f.normal.z < -0.99:
            continue
        try:
            nf = dst.faces.new([vm[v] for v in f.verts])
        except ValueError:
            continue
        nf.material_index = mi; nf.smooth = f.smooth
KEY_OF_MAT = {}
for k_, m_ in MATS.items():
    KEY_OF_MAT.setdefault(m_.name, k_)

GROUPS = {}
for key, bm in BMS.items():
    if "|" in key:
        g_, k_ = key.split("|", 1); GROUPS.setdefault(g_, []).append((k_, bm))
    elif key == 'rock2':                                            # kamienie osobnej warstwy gruntu – w 3D niepotrzebne
        bm.free()
    else:
        split_static(bm, key); bm.free()
BMS.clear()

bpy.context.view_layer.update()                                    # napisy (krzywe) → siatki w kawałkach planszy
dg = bpy.context.evaluated_depsgraph_get()
for ob in [o for o in coll.objects if o.type == 'FONT']:
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    key = KEY_OF_MAT.get(ob.data.materials[0].name if len(ob.data.materials) else "", 'label')
    tmp = bmesh.new(); tmp.from_mesh(me); tmp.transform(ob.matrix_world)
    split_static(tmp, key); tmp.free()
    bpy.data.meshes.remove(me); bpy.data.objects.remove(ob, do_unlink=True)

def make_obj(name, bm, keys):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    for k_ in sorted(keys, key=keys.get):
        me.materials.append(MATS[k_])
    me.uv_layers.new(name="UV")
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    return ob
STATIC = {}                                                        # indeks kawałka → obiekt ST_NN
for ci, (bm, keys) in enumerate(CH):
    if len(bm.faces) == 0:
        bm.free(); continue
    STATIC[ci] = make_obj("ST_%02d" % (ci + 1), bm, keys)
GRD = {}                                                           # v20: grunt GR_NN, UV = rzut z góry (równa gęstość, bez szwów)
for ci, (bm, keys) in enumerate(GRCH):
    if len(bm.faces) == 0:
        bm.free(); continue
    xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]; e_ = 3.0 / GR_RES
    gx0, gx1, gy0, gy1 = min(xs), max(xs), min(ys), max(ys)
    ob = GRD[ci] = make_obj("GR_%02d" % (ci + 1), bm, keys); me = ob.data; uvl = me.uv_layers[0].data
    for lp in me.loops:
        co = me.vertices[lp.vertex_index].co
        uvl[lp.index].uv = (e_ + (1 - 2 * e_) * (co.x - gx0) / (gx1 - gx0), e_ + (1 - 2 * e_) * (co.y - gy0) / (gy1 - gy0))
DS = {}                                                            # nazwa → dict(ob, chunk, center, size, type)
for g_, parts in GROUPS.items():
    bm = bmesh.new(); keys = {}
    for k_, b_ in parts:
        copy_into(b_, bm, keys.setdefault(k_, len(keys))); b_.free()
    if len(bm.verts) == 0:
        bm.free(); continue
    xs = [v.co.x for v in bm.verts]; ys = [v.co.y for v in bm.verts]; zs = [v.co.z for v in bm.verts]
    c = Vector(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, min(zs)))   # środek podstawy
    sz = (max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs))
    ob = make_obj(g_, bm, keys)                                    # punkt obrotu na razie w (0, 0, 0) – tekstury proceduralne jak w v15
    DS[g_] = dict(ob=ob, chunk=chunk_of(c.y), center=c, size=sz, type="_".join(g_.split("_")[1:-1]))
GROUPS.clear()
print("PLANETA: kawałki planszy %d, obiekty do zniszczenia %d" % (len(STATIC), len(DS)))

# ---------- światło ----------
sun = bpy.data.objects.get("SM_slonce")
if not sun:
    sun = bpy.data.objects.new("SM_slonce", bpy.data.lights.new("SM_slonce", 'SUN'))
    scn.collection.objects.link(sun)
sun.data.energy = SUN
d = Vector(SUN_DIR).normalized()                                   # z lewej-góry; v15: wyżej (cienie o połowę krótsze)
sun.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
sun.data.angle = math.radians(SUN_ANGLE)
for li in [l_ for l_ in bpy.data.lights if l_.name.startswith("PL_lampa") and l_.users == 0]:
    bpy.data.lights.remove(li)
for i_, L_ in enumerate(LAMPS):                                    # sztuczne światło placów kontenerów (z narożnika)
    ld = bpy.data.lights.new("PL_lampa_%d" % i_, LAMP_TYPE)
    ld.energy = LAMP_POWER; ld.color = (1.0, 1.0, 1.0) if MONO else LAMP_COL
    if LAMP_TYPE == 'SPOT':
        ld.spot_size = math.radians(LAMP_SPREAD); ld.spot_blend = 0.5
    ld.shadow_soft_size = 0.08
    lo = bpy.data.objects.new("PL_lampa_%d" % i_, ld); coll.objects.link(lo)
    lo.location = (L_['x'], L_['y'], L_['z'])
    vx_, vy_, vz_ = L_['tx'] - L_['x'], L_['ty'] - L_['y'], -L_['z'] * LAMP_TILT   # kierunek: na środek placu, w dół
    vl_ = math.sqrt(vx_ * vx_ + vy_ * vy_ + vz_ * vz_); vx_, vy_, vz_ = vx_ / vl_, vy_ / vl_, vz_ / vl_
    lo.rotation_euler = (math.asin(vy_), math.atan2(-vx_, -vz_), 0.0)   # oś -Z lampy = (vx, vy, vz), bez to_track_quat
w = scn.world or bpy.data.worlds.new("World")
scn.world = w; w.use_nodes = True
nt = w.node_tree; nt.nodes.clear()
out = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground')
nt.links.new(bg.outputs[0], out.inputs['Surface']); bg.inputs[1].default_value = HDRI_STRENGTH
hdr = None
try:
    base = bpy.utils.system_resource('DATAFILES', path="studiolights/world")
    if base and os.path.exists(os.path.join(base, HDRI)):
        hdr = os.path.join(base, HDRI)
except Exception:
    pass
if hdr:
    env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(hdr, check_existing=True)
    hs = nt.nodes.new('ShaderNodeHueSaturation'); set_in(hs, ["Saturation"], HDRI_SAT)
    nt.links.new(env.outputs['Color'], hs.inputs['Color']); nt.links.new(hs.outputs['Color'], bg.inputs['Color'])
else:
    bg.inputs[0].default_value = (0.08, 0.08, 0.09, 1)

# ---------- CYCLES do wypalania ----------
def put(obj, attr, val):                                          # ustaw, jeśli ta wersja Blendera ma tę opcję
    try:
        if obj is not None and hasattr(obj, attr):
            setattr(obj, attr, val)
    except Exception:
        pass
def op_args(op, **kw):                                            # tylko te opcje, które ta wersja Blendera zna
    try:
        props = set(op.get_rna_type().properties.keys())
    except Exception:
        return kw
    return {k: v for k, v in kw.items() if k in props}
HQ = RENDER_QUALITY == 'HIGH'
scn.render.engine = 'CYCLES'; cy = scn.cycles
for a_, v_ in (("samples", BAKE_SAMPLES), ("use_denoising", False), ("use_adaptive_sampling", False), ("use_light_tree", True),
               ("max_bounces", 8 if HQ else 4), ("diffuse_bounces", 4 if HQ else 2), ("glossy_bounces", 4 if HQ else 2),
               ("transparent_max_bounces", 8), ("caustics_reflective", False), ("caustics_refractive", False)):
    put(cy, a_, v_)
if USE_GPU:
    try:
        pr = bpy.context.preferences.addons['cycles'].preferences
        for dt in ('OPTIX', 'CUDA', 'HIP', 'METAL', 'ONEAPI'):
            try:
                pr.compute_device_type = dt
            except Exception:
                continue
            pr.get_devices()
            gpus = [d_ for d_ in pr.devices if d_.type != 'CPU']
            if gpus:
                for d_ in pr.devices:
                    d_.use = d_.type != 'CPU'
                cy.device = 'GPU'; print("PLANETA: CYCLES na GPU (%s)" % dt); break
        else:
            print("PLANETA: brak GPU – CYCLES liczy na procesorze (wolniej)")
    except Exception as e:
        print("PLANETA: nie udało się włączyć GPU:", e)
try:
    scn.view_settings.view_transform = 'Standard'
except Exception:
    pass

os.makedirs(OUT_DIR, exist_ok=True); os.makedirs(GODOT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "przedpole_info.json"), "w", encoding="utf-8") as f:
    json.dump({"version": "v20", "chunks": len(STATIC), "chunk_len_m": CHUNK_LEN, "zone_len_m": round(ZONE_LEN, 3), "structures": STRUCTS, "module_m": MODULE, "panels": len([q for q in PANELS if not q.get("dead")]), "merged_road_panels": MERGED, "holes_cells": holes,
               "roads": len(LINES), "joints": len(JOINTS), "end_plates": len(ENDS), "ships": SHIPS, "vehicles": VEHICLES, "yards": YARDS, "fuel_yards": FUEL_YARDS, "fuel_objects": FUELS, "containers": CONTS, "lamps": len(LAMPS), "road_marks": {z: ROAD_LOG.count(z) for z in set(ROAD_LOG)},
               "facilities": [dict(kind=f_['kind'], section=f_['sec'], quad=f_['quad'], x=round((x0 + (f_['c'] + f_['w'] / 2) * M + HW) * 100),
                                   y=round((f_['r'] + f_['h'] / 2) * M * 100)) for f_ in FAC],
               "sections": SEC_OUT}, f, ensure_ascii=False, indent=1)

# ---------- v16: wypalanie światła w tekstury ----------
vl = bpy.context.view_layer
for o in scn.objects:                                             # inne obiekty sceny (np. domyślny sześcian) nie rzucają cieni na planszę
    if o.type in ('MESH', 'CURVE', 'FONT', 'SURFACE', 'META') and o.name not in coll.objects:
        o.hide_render = True
def select_only(objs):
    if bpy.context.object and bpy.context.object.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for o in vl.objects:
        o.select_set(False)
    for o in objs:
        o.select_set(True)
    vl.objects.active = objs[0]
def unwrap(objs):                                                 # Smart UV – wszystkie wybrane obiekty w jednej przestrzeni UV
    select_only(objs)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(**op_args(bpy.ops.uv.smart_project, angle_limit=math.radians(66), island_margin=UV_MARGIN,
                                       area_weight=0.0, correct_aspect=True, scale_to_bounds=False))
    bpy.ops.object.mode_set(mode='OBJECT')
TGT = []                                                          # węzeł obrazu-celu w każdym materiale
for m_ in {m_.name: m_ for m_ in MATS.values()}.values():
    n_ = m_.node_tree.nodes.new('ShaderNodeTexImage'); n_.name = "PL_wypal"; n_.location = (-900, -600)
    TGT.append((m_, n_))
def target(img):
    for m_, n_ in TGT:
        n_.image = img; n_.select = True; m_.node_tree.nodes.active = n_
bcam = bpy.data.objects.get("PL_kamera_wypal")
if not bcam:
    bcam = bpy.data.objects.new("PL_kamera_wypal", bpy.data.cameras.new("PL_kamera_wypal")); scn.collection.objects.link(bcam)
def aim(y_mid):                                                   # kamera jak w grze, nad środkiem kawałka – kierunek połysku
    h_, a_ = GAME_CAM
    bcam.location = (0.0, y_mid - h_ / math.tan(math.radians(a_)), h_)
    bcam.rotation_euler = (Vector((0.0, y_mid, 0.0)) - bcam.location).to_track_quat('-Z', 'Y').to_euler()
    scn.camera = bcam
GLOSS_BAKED = BAKE_GLOSSY and not LIVE_GLOSS                     # v17: połysk liczy gra na żywo – w teksturze tylko światło rozproszone
PASSES = {'DIRECT', 'INDIRECT', 'DIFFUSE', 'TRANSMISSION', 'EMIT'} | ({'GLOSSY'} if GLOSS_BAKED else set())
def bake_op(type_, passes, y_mid):
    bpy.ops.object.bake(**op_args(bpy.ops.object.bake, type=type_, pass_filter=passes, margin=BAKE_MARGIN, use_clear=True,
                                  target='IMAGE_TEXTURES', use_selected_to_active=False,
                                  view_from='ACTIVE_CAMERA' if GLOSS_BAKED else 'ABOVE_SURFACE'))
def pix(img):
    a = np.empty(img.size[0] * img.size[1] * 4, np.float32); img.pixels.foreach_get(a)
    return a.reshape(-1, 4)
def emit_bake(socket, img, y_mid):
    """v18: wartość jednego wejścia materiału (kolor, chropowatość, metal) wypalona przez emisję – bez światła"""
    saved = []
    for m_, n_ in TGT:
        nt_ = m_.node_tree
        b_ = next((n for n in nt_.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        o_ = next((n for n in nt_.nodes if n.type == 'OUTPUT_MATERIAL' and n.is_active_output), None) or next((n for n in nt_.nodes if n.type == 'OUTPUT_MATERIAL'), None)
        if not b_ or not o_:
            continue
        old_src = o_.inputs['Surface'].links[0].from_socket if o_.inputs['Surface'].is_linked else None
        em = nt_.nodes.new('ShaderNodeEmission'); em.name = "PL_tmp_emis"
        inp = b_.inputs[socket]
        if inp.is_linked:
            nt_.links.new(inp.links[0].from_socket, em.inputs['Color'])
        else:
            v = inp.default_value
            em.inputs['Color'].default_value = (v, v, v, 1.0) if isinstance(v, float) else tuple(v)
        nt_.links.new(em.outputs[0], o_.inputs['Surface'])
        saved.append((nt_, em, o_, old_src))
    target(img); bake_op('EMIT', set(), y_mid)
    for nt_, em, o_, old_src in saved:
        nt_.nodes.remove(em)
        if old_src is not None:
            nt_.links.new(old_src, o_.inputs['Surface'])
def bake_pbr(objs, img, y_mid):
    """v18: same materiały dla światła na żywo w grze: kolor (glb) + _orm.png (R = zacienienie szczelin, G = chropowatość,
    B = metal) + _nrm.png (nierówności w przestrzeni stycznej, jak w Godocie)"""
    select_only(objs); aim(y_mid)
    emit_bake('Base Color', img, y_mid)
    img.filepath_raw = os.path.join(OUT_DIR, img.name + ".png"); img.file_format = 'PNG'; img.save()
    res = img.size[0]; tmp = {}
    for k_ in ('Roughness', 'Metallic'):
        t_ = bpy.data.images.new("PL_tmp_%s" % k_, res, res, alpha=False, float_buffer=True)
        emit_bake(k_, t_, y_mid); tmp[k_] = t_
    t_ = bpy.data.images.new("PL_tmp_AO", res, res, alpha=False, float_buffer=True)
    target(t_); bake_op('AO', set(), y_mid); tmp['AO'] = t_
    out = np.ones((res * res, 4), np.float32)
    out[:, 0] = np.clip(pix(tmp['AO'])[:, 0], 0, 1)
    out[:, 1] = np.clip(pix(tmp['Roughness'])[:, 0], 0, 1)
    out[:, 2] = np.clip(pix(tmp['Metallic'])[:, 0], 0, 1)
    oi = bpy.data.images.new(img.name + "_orm", res, res, alpha=False)
    oi.colorspace_settings.name = 'Non-Color'; oi.pixels.foreach_set(out.ravel())
    oi.filepath_raw = os.path.join(GODOT_DIR, oi.name + ".png"); oi.file_format = 'PNG'; oi.save()
    ni = bpy.data.images.new(img.name + "_nrm", res, res, alpha=False)
    ni.colorspace_settings.name = 'Non-Color'
    target(ni)
    bpy.ops.object.bake(**op_args(bpy.ops.object.bake, type='NORMAL', normal_space='TANGENT', margin=BAKE_MARGIN, use_clear=True,
                                  target='IMAGE_TEXTURES', use_selected_to_active=False))
    ni.filepath_raw = os.path.join(GODOT_DIR, ni.name + ".png"); ni.file_format = 'PNG'; ni.save()
    for t_ in list(tmp.values()) + [oi, ni]:
        bpy.data.images.remove(t_)
def class_bake(img, y_mid):
    """v19: R = farba (z odpryskami), G = rodzaj powierzchni (PL_klasa) – wypalone przez emisję, bez światła"""
    saved = []
    for m_, n_ in TGT:
        nt_ = m_.node_tree
        o_ = next(n for n in nt_.nodes if n.type == 'OUTPUT_MATERIAL')
        old_src = o_.inputs['Surface'].links[0].from_socket
        em = nt_.nodes.new('ShaderNodeEmission'); cc = nt_.nodes.new('ShaderNodeCombineXYZ')
        cc.inputs[1].default_value = m_.get("PL_klasa", 0.5)
        fp = nt_.nodes.get("PL_farba")
        if fp:
            nt_.links.new(fp.outputs[0], cc.inputs[0])
        nt_.links.new(cc.outputs[0], em.inputs['Color']); nt_.links.new(em.outputs[0], o_.inputs['Surface'])
        saved.append((nt_, em, cc, o_, old_src))
    target(img); bake_op('EMIT', set(), y_mid)
    for nt_, em, cc, o_, old_src in saved:
        nt_.nodes.remove(em); nt_.nodes.remove(cc); nt_.links.new(old_src, o_.inputs['Surface'])
def fill_under(rgb, cls, up, steps=70):
    """v19: pod farbą i kratkami płyta wypala się na czarno i ta czerń wychodzi spod krawędzi napisów jako obwódka –
    zasłonięte miejsca na wierzchu płyt wypełniamy kolorem z otoczenia"""
    def grow(m):
        o = m.copy()
        o[1:] |= m[:-1]; o[:-1] |= m[1:]; o[:, 1:] |= m[:, :-1]; o[:, :-1] |= m[:, 1:]
        return o
    top = (cls > 0.9) & (up > 0.97)
    hole = top & (rgb[:, :, :3].max(axis=2) < 0.12)
    hole = grow(grow(grow(hole))) & top
    ok = (top & ~hole).astype(np.float32); out = rgb.copy(); out[hole] = 0.0
    for _ in range(steps):
        if not (hole & (ok == 0)).any():
            break
        acc = np.zeros_like(out); w = np.zeros_like(ok); src = out * ok[:, :, None]
        acc[1:] += src[:-1]; w[1:] += ok[:-1]; acc[:-1] += src[1:]; w[:-1] += ok[1:]
        acc[:, 1:] += src[:, :-1]; w[:, 1:] += ok[:, :-1]; acc[:, :-1] += src[:, 1:]; w[:, :-1] += ok[:, 1:]
        new = hole & (ok == 0) & (w > 0)
        out[new] = acc[new] / w[new][:, None]; ok[new] = 1.0
    left = hole & (ok == 0); out[left] = rgb[left]
    return out
def bake_mono(objs, img, y_mid):
    res = img.size[0]
    target(img); aim(y_mid); select_only(objs)
    bake_op('COMBINED', PASSES, y_mid)
    t_ = bpy.data.images.new("PL_tmp_slonce", res, res, alpha=False, float_buffer=True)
    target(t_); bake_op('DIFFUSE', {'DIRECT'}, y_mid)
    smp = scn.cycles.samples; scn.cycles.samples = min(smp, 16)        # mapy bez światła nie potrzebują wielu próbek
    k_ = bpy.data.images.new("PL_tmp_klasa", res, res, alpha=False, float_buffer=True)
    class_bake(k_, y_mid)
    kp = pix(k_); out = np.ones((res * res, 4), np.float32)
    out[:, 0] = np.clip(kp[:, 0], 0, 1); out[:, 1] = np.clip(kp[:, 1], 0, 1)
    out[:, 2] = np.clip(pix(t_)[:, 0] / max(SUN, 0.001), 0, 1)
    mi = bpy.data.images.new(img.name + "_mat", res, res, alpha=False); mi.colorspace_settings.name = 'Non-Color'
    ni = bpy.data.images.new(img.name + "_nrm", res, res, alpha=False); ni.colorspace_settings.name = 'Non-Color'
    target(ni)
    bpy.ops.object.bake(**op_args(bpy.ops.object.bake, type='NORMAL', normal_space='OBJECT', margin=BAKE_MARGIN, use_clear=True,
                                  target='IMAGE_TEXTURES', use_selected_to_active=False))
    ni.filepath_raw = os.path.join(GODOT_DIR, ni.name + ".png"); ni.file_format = 'PNG'; ni.save()
    up = pix(ni)[:, 2].reshape(res, res); cls = kp[:, 1].reshape(res, res)
    col_ = fill_under(pix(img).reshape(res, res, 4), cls, up)
    img.pixels.foreach_set(col_.ravel()); img.update()
    img.filepath_raw = os.path.join(OUT_DIR, img.name + ".png"); img.file_format = 'PNG'; img.save()
    sun_ = fill_under(np.repeat(out[:, 2].reshape(res, res, 1), 3, axis=2), cls, up); out[:, 2] = sun_[:, :, 0].ravel()
    mi.pixels.foreach_set(out.ravel())
    mi.filepath_raw = os.path.join(GODOT_DIR, mi.name + ".png"); mi.file_format = 'PNG'; mi.save()
    scn.cycles.samples = smp
    for i_ in (t_, k_, mi, ni):
        bpy.data.images.remove(i_)
def bake(objs, img, y_mid):
    if MONO and BAKE_MODE == 'LIGHT':
        return bake_mono(objs, img, y_mid)
    if BAKE_MODE == 'PBR':
        return bake_pbr(objs, img, y_mid)
    target(img); aim(y_mid); select_only(objs)
    bake_op('COMBINED', PASSES, y_mid)
    img.filepath_raw = os.path.join(OUT_DIR, img.name + ".png"); img.file_format = 'PNG'; img.save()
    if not LIVE_GLOSS:
        return
    # v17: mapa materiału dla gry – R = siła odbicia, G = chropowatość, B = światło słońca (cień) – liczona w grze na żywo
    res = img.size[0]; tmp = []
    for type_, passes in (('GLOSSY', {'COLOR'}), ('ROUGHNESS', set()), ('DIFFUSE', {'DIRECT'})):
        t_ = bpy.data.images.new("PL_tmp_%s" % type_, res, res, alpha=False, float_buffer=True)
        target(t_); bake_op(type_, passes, y_mid); tmp.append(t_)
    g_, r_, s_ = (pix(t_) for t_ in tmp)
    out = np.ones((res * res, 4), np.float32)
    out[:, 0] = np.clip((g_[:, 0] * 0.2126 + g_[:, 1] * 0.7152 + g_[:, 2] * 0.0722) * GLOSS_GAIN, 0, 1)
    out[:, 1] = np.clip(r_[:, 0], 0, 1)
    out[:, 2] = np.clip(s_[:, 0] / max(SUN, 0.001), 0, 1)
    mi = bpy.data.images.new(img.name + "_mat", res, res, alpha=False)
    mi.colorspace_settings.name = 'Non-Color'
    mi.pixels.foreach_set(out.ravel())
    mi.filepath_raw = os.path.join(GODOT_DIR, mi.name + ".png"); mi.file_format = 'PNG'; mi.save()
    for t_ in tmp + [mi]:
        bpy.data.images.remove(t_)
    # v17: mapa nierówności (normalne w osiach świata Blendera, 0–1) – wgniecenia i krawędzie łapią światło w grze
    ni = bpy.data.images.new(img.name + "_nrm", res, res, alpha=False)
    ni.colorspace_settings.name = 'Non-Color'
    target(ni)
    bpy.ops.object.bake(**op_args(bpy.ops.object.bake, type='NORMAL', normal_space='OBJECT', margin=BAKE_MARGIN, use_clear=True,
                                  target='IMAGE_TEXTURES', use_selected_to_active=False))
    ni.filepath_raw = os.path.join(GODOT_DIR, ni.name + ".png"); ni.file_format = 'PNG'; ni.save()
    bpy.data.images.remove(ni)
def new_img(name, res):
    old_ = bpy.data.images.get(name)
    if old_:
        bpy.data.images.remove(old_)
    return bpy.data.images.new(name, res, res, alpha=False)
def baked_mat(name, img):                                         # materiał do eksportu: sam obraz (światło już w nim jest)
    m_, nt_, b_ = new_mat(name)
    tx = nt_.nodes.new('ShaderNodeTexImage'); tx.image = img
    nt_.links.new(tx.outputs['Color'], b_.inputs['Base Color'])
    set_in(b_, ["Metallic"], 0.0); set_in(b_, ["Roughness"], 1.0); set_in(b_, ["Specular IOR Level", "Specular"], 0.0)
    return m_

todo = [ci for ci in sorted(STATIC) if not ONLY_CHUNKS or (ci + 1) in ONLY_CHUNKS]
FINAL = []                                                        # (obiekt, materiał po wypaleniu)
t0 = time.time()
for ci in todo:                                                   # 1) plansza statyczna
    ob = STATIC[ci]; y_mid = (ci + 0.5) * CHUNK_LEN
    for d_ in DS.values():
        d_['ob'].hide_render = not DS_SHADOW_IN_BAKE
    unwrap([ob])
    img = new_img("przedpole_%s" % ob.name, BAKE_RES)
    bake([ob], img, y_mid)
    FINAL.append((ob, baked_mat("BK_" + ob.name, img)))
    print("PLANETA: wypalony %s (%.0f s)" % (ob.name, time.time() - t0))
    if ci in GRD:                                                  # v20: grunt – samo światło i własny kolor, bez map materiału
        gob = GRD[ci]; img = new_img("przedpole_%s" % gob.name, GR_RES)
        target(img); aim(y_mid); select_only([gob]); bake_op('COMBINED', PASSES, y_mid)
        img.filepath_raw = os.path.join(OUT_DIR, img.name + ".png"); img.file_format = 'PNG'; img.save()
        FINAL.append((gob, baked_mat("BK_" + gob.name, img)))
        print("PLANETA: wypalony %s (%.0f s)" % (gob.name, time.time() - t0))
for d_ in DS.values():
    d_['ob'].hide_render = False
for ci in todo:                                                   # 2) obiekty do zniszczenia – wspólna tekstura na kawałek
    objs = [d_['ob'] for d_ in DS.values() if d_['chunk'] == ci]
    if not objs:
        continue
    unwrap(objs)
    img = new_img("przedpole_DS_%02d" % (ci + 1), DS_RES)
    bake(objs, img, (ci + 0.5) * CHUNK_LEN)
    m_ = baked_mat("BK_DS_%02d" % (ci + 1), img)
    FINAL += [(o, m_) for o in objs]
    print("PLANETA: wypalone obiekty kawałka %d: %d (%.0f s)" % (ci + 1, len(objs), time.time() - t0))
for ob, m_ in FINAL:                                              # materiały wypalone + punkt obrotu obiektów w ich środku
    me = ob.data; me.materials.clear(); me.materials.append(m_)
    me.polygons.foreach_set("material_index", [0] * len(me.polygons)); me.update()
    if ob.name in DS:
        c = DS[ob.name]['center']; me.transform(Matrix.Translation(-c)); ob.location = c

# ---------- v16: eksport do Godota ----------
exp = [ob for ob, _ in FINAL]
select_only(exp)
glb = os.path.join(GODOT_DIR, "przedpole.glb")
bpy.ops.export_scene.gltf(**op_args(bpy.ops.export_scene.gltf, filepath=glb, export_format='GLB', use_selection=True,
                                    export_yup=True, export_apply=False, export_image_format='JPEG', export_jpeg_quality=JPEG_QUALITY,
                                    export_image_quality=JPEG_QUALITY, export_materials='EXPORT', export_texcoord=True,
                                    export_normals=True, export_lights=False, export_cameras=False, export_extras=False,
                                    export_animations=False, export_skins=False, export_morph=False))
def gd(v):                                                        # Blender (x, y, z) → Godot (x, z, −y)
    return [round(v[0], 3), round(v[2], 3), round(-v[1], 3)]
with open(os.path.join(GODOT_DIR, "przedpole_godot.json"), "w", encoding="utf-8") as f:
    json.dump({"version": "v20", "road": [gd((x_, y_, PANEL_TOP)) for x_, y_ in LINES[0]["pts"]], "road_w_m": ROAD_W, "transmitters": [gd(q) for q in TXS], "section_len_m": SEC_LEN, "sections": SECTIONS, "mode": BAKE_MODE, "lamps": [dict(pos=gd((L_["x"], L_["y"], L_["z"])), color=list(LAMP_COL), power_w=LAMP_POWER) for L_ in LAMPS], "sun_dir_blender": list(SUN_DIR), "sun_w": SUN, "hdri": HDRI, "hdri_strength": HDRI_STRENGTH, "seed": SEED, "chunk_len_m": CHUNK_LEN, "zone_len_m": round(ZONE_LEN, 3), "width_m": WIDTH,
               "axes": "Godot: x w prawo, y w górę, lot w stronę -z; pos = środek podstawy obiektu",
               "chunks": [dict(name=STATIC[ci].name, z0=round(-ci * CHUNK_LEN, 3), z1=round(-(ci + 1) * CHUNK_LEN, 3)) for ci in todo],
               "objects": [dict(name=n_, type=d_['type'], chunk=d_['chunk'] + 1, pos=gd(d_['center']),
                                size=[round(d_['size'][0], 3), round(d_['size'][2], 3), round(d_['size'][1], 3)])
                           for n_, d_ in sorted(DS.items()) if d_['chunk'] in todo]}, f, ensure_ascii=False, indent=1)
print("PLANETA: gotowe →", glb, "(%.0f s)" % (time.time() - t0))
