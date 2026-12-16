# PLANETA – decyzje i pytania

Najnowsze wpisy na górze. Historia sprzed wydzielenia gry: `GALAXY/DECYZJE_I_PYTANIA.md`, wpisy 357–368 (streszczenie poniżej, wpis 1).

## Otwarte pytania (kolejność do ustalenia z użytkownikiem)

1. Rozmiar APK (ok. 109 MB) – do zmniejszenia później (np. jedna wspólna mapa zamiast _mat i _nrm, mniej formatów tekstur).
2. Niszczenie obiektów na ziemi – rekomendacja: zwykłe strzały, na początek nakładka (wybuch + wrak). Kapsuły z kontenerów: zestaw z GALAXY czy własny?
3. Miększe cienie w renderze (`SUN_ANGLE` 8–12).
4. Cokół komina – jaśniejszy beton albo usunąć.
5. Ostateczna nazwa gry.
6. Kolejne strefy planety.

## Decyzje

13. **Błękitny = do zestrzelenia, nowa jednostka, ruch na ziemi (2026-12-16, prośba użytkownika, perspektywa v1.0, scena v20):**
    - Anteny satelitarne usunięte; w ich miejscu stacje nadawcze z jaskrawym czerwonym światłem na szczycie. Nie można się o nie rozbić. Przyjąłem sam: wysokość 1,7–2 m (jak wysokie kominy; zbiorniki paliwa mają najwyżej 0,9 m), dawne maszty też zamienione na stacje.
    - Błękitny (#70c4f3) oznacza od teraz obiekty do zestrzelenia: kontenery, zbiorniki, cysterny, pojazdy. Samo strzelanie do nich – później (użytkownik: „nie róbmy tego jeszcze”). Transportowce na lądowiskach zostały granatowe.
    - Pojazdy (łazik, czołg) jeżdżą po głównej drodze, 2 na sekcję.
    - Grunt planety szerszy (16 m zamiast 10 m) i z jednej tekstury, więc nie zmienia koloru po bokach.
    - Nowa jednostka, nazwa robocza „Taran”: leci z góry na dół, co 2 s podwójny pocisk z dwóch działek na skrzydłach, 3 trafienia, 2 razy na sekcję; od 4. sekcji dwie obok siebie strzelają na zmianę (salwa co sekundę). Po zapętleniu mapy sekcje liczą się dalej, więc pary zostają. Przyjąłem sam: 300 punktów, zderzenie z nią niszczy statek gracza i zabiera jej jedno trafienie. Model własny z Blendera (`planeta_modele_v1.py`), prompt do Ideogramu nie był potrzebny.
    - Myśliwce lecą przodem; wybuch przy co drugim zestrzeleniu, dymi 1 na 10, spalenizna w połowie upadków, wrak spadający na błękitny obiekt niszczy go (bez punktów). Stałe na górze `perspektywa.gd` (EXPL_P, SMOKE_P, SCORCH_P, DEATH_W).
    - Uwagi do v0.9: nazwy sekcji prawie bez odprysków (SEC_WEAR), płyty gładkie (bump_k 0, plate_rough 0,1), do tego delikatne smugi światła (streak_k).

12. **Teren w jednym kolorze (2026-12-15, decyzja użytkownika: plansza nie może dominować nad jednostkami powietrznymi):** wszystko na ziemi oprócz planety ma jeden kolor, granat #26265a. Płyty połyskują, wszystkie obiekty są w tym samym kolorze, ale matowe. Napisy, pasy dróg i oznaczenia lądowisk są trochę jaśniejsze od płyt, matowe, ze zniszczoną farbą. Bez rdzy i kurzu. Nazwy sekcji zostają w obecnym kolorze. Przyjąłem sam: w pasach dwukolorowych drugi kolor (czarny, niebieski) = kolor płyty; przetarte krawędzie płyt zostają jako jaśniejszy odcień tego samego koloru; światło lamp na placach białe zamiast pomarańczowego. Skrypt v19, perspektywa v0.9; odcień, jasność farby i połysk zmienia się w `baked.gdshader` bez wypalania.

11. **Spadające myśliwce (2026-12-14; 2026-12-15 v0.8.2: pięć losowych zakończeń – rozbicie, ciche spadanie z dymem, wybuch w powietrzu, rozpad na kawałki, korkociąg; szanse w DEATH_W; prośba użytkownika: zestrzelone myśliwce mają spadać na ziemię i się tam rozbijać; perspektywa v0.8; v0.8.1 po uwadze „za wielkie rozbłyski, za dużo dymu”: efekty ok. 2× słabsze, wrak dymi 2,5 s):** przyjąłem sam: myśliwiec po trafieniu leci dalej siłą rozpędu, koziołkuje (obrót wokół osi kadłuba i kursu, dziób w dół), ciemnieje, ciągnie dym i ogień; upadek ok. 1,4 s („grawitacja” 4 m/s²). Na ziemi: kula ognia, iskry, odłamki, dym, ciemna plama i zwęglony wrak dymiący ok. 4,5 s, przewijany z mapą. Punkty jak dotąd w chwili trafienia; spadający wrak nikogo nie rani i nie niszczy obiektów na ziemi (do rozważenia razem z niszczeniem obiektów, pytanie 2). Parametry na górze `perspektywa.gd` (GROUND_Y, FALL_G, FALL_DRAG, WRECK_SMOKE, MAX_FX). Komputer 60 FPS.

10. **Myśliwiec v2 (2026-12-14, uwaga użytkownika do v1: „spróbuj jeszcze raz”, z rysunkiem technicznym korwety w kilku widokach):** skrypt `blender/planeta_mysliwiec_v2.py` – nadal własny projekt w tym klimacie (nie kopia korwety): długi kadłub z igłowym dziobem i pierścieniami, kabina, wysoki statecznik odchylony do tyłu, jeden duży silnik z okrągłą dyszą, ciemne wloty z kratkami po bokach kadłuba, cienkie skrzydło podwójnej delty z prowadnicami na końcach, oznaczenia P-1 i znak planety. Długość 0,96 m, ok. 2 tys. trójkątów. Podglądy: z góry, z boku, z przodu, z tyłu, 3/4. Perspektywa v0.7.1, komputer 60 FPS, APK ok. 61 MB.

9. **Nowy myśliwiec gracza „Strzała” (2026-12-14, prośba użytkownika, perspektywa v0.7):** użytkownik pokazał korwetę Bogusława Polcha jako klimat, w jakim ma być statek. Przyjąłem: własny projekt w tym stylu, nie kopia – płaskie kanciaste skrzydło w kształcie grotu, długi grzbiet od dzioba po ogon, dwa ciemne bloki silników z kratkami i dyszami, stateczniki na końcach skrzydeł, kaczki przy dziobie, czerwone pierścienie na grzbiecie, światełka paneli, okrągła kratka; oznaczenia własne: numer „P-1” i znak planety z pierścieniem. Statek symetryczny (gra pokazuje go z góry). Skrypt `blender/planeta_mysliwiec_v1.py` (parametry na górze: długość 0,92 m, rozpiętość 0,84 m – dawny trójkąt 0,70 × 0,78 m, kolory, numer) zapisuje `godot/assets/mysliwiec/mysliwiec.glb` (ok. 2 tys. trójkątów, bez tekstur, 130 KB) i z `--render` podglądy `blender/render/mysliwiec/`. W grze model oświetla słońce gry i rzuca prawdziwy cień; strefa trafienia bez zmian. Test: komputer 60 FPS, zrzut `godot/zrzut_mysliwiec.png`; APK perspektywy ok. 61 MB.

8. **Światło na żywo odrzucone, zostaje światło wypalone v0.5 (2026-12-14, decyzja użytkownika):** próba v0.6 (osobna aplikacja „PLANETA światło”, skrypt v18 z samymi materiałami, słońce, niebo i odbicia liczone w grze) na telefonie: spadek do 55 FPS, zysk jakości niezauważalny, w kilku miejscach wygląda gorzej. Kod próby zostaje w repozytorium (perspektywa.gd z --live, eksport „Android swiatlo”, skrypt v18), ale dalej rozwijamy v0.5 (skrypt v17).

7. **Głębia sceny 3D (2026-12-14, decyzja użytkownika):** po teście v16 na telefonie (60 FPS, ale bez „efektu wow”) użytkownik wybrał nierówne płyty (wgniecenia, rysy) i mocniejszy kontrast materiałów (przetarte krawędzie, większe różnice odcienia). Odrzucił niższe słońce i dłuższe cienie (zmieniłyby rzut cienia jednostek powietrznych) oraz pełne światło na żywo. Dodatkowo połysk liczony w grze na żywo (odbicie nieba i błysk słońca) – skrypt v17, perspektywa v0.5. Pełne wypalenie v17 zrobione na komputerze użytkownika w nocy (ok. 5 h, w tym przerwa na uśpienie komputera). Test użytkownika na telefonie: „tak, jest znacznie lepiej” – v0.5 przyjęta.

6. **Przedpole jako scena 3D z Blendera (2026-12-14, zgoda użytkownika na skrypt v16):**
    - Skrypt `blender/planeta_przedpole_v16.py` buduje tę samą planszę co v15 (SEED 1) i zapisuje ją do Godota jako `godot/assets/przedpole/przedpole.glb` – zamiast kafli PNG.
    - Światło i cienie CYCLES wypalone w teksturach (słońce, niebo, lampy placów, odbite światło); połysk metalu wypalony z kierunku kamery gry (72°). Plansza w 9 kawałkach po 19 m (`ST_01…`), tekstura 2048 px na kawałek (ok. 150 px/m na płytach), 128 próbek (przy wypalaniu odszumianie nie działa).
    - Obiekty do zniszczenia (kontenery, pojazdy, statki, zbiorniki, cysterny) osobno, nazwy `DS_<rodzaj>_<nr>`, punkt obrotu w środku podstawy; lista z pozycjami w `przedpole_godot.json`. Ich cienie rzuca Godot na żywo (nie są wypalone w planszy), więc po zniszczeniu nie zostaje cień.
    - Założenia przyjęte samodzielnie: spody i grunt pod płytami pominięte (niewidoczne); w grze 1 m przewijania = 1,064 m gruntu Blendera (jak kafle z kamerą pochyloną 20°); pliki sceny poza repozytorium (ok. 25 MB, odtwarzalne skryptem); kafle PNG dla gry HTML nadal z v15.
    - Próba (wypalanie w niskiej jakości): komputer i emulator 60 FPS; scena w grze `próba perspektywy v0.4`.

5. **Perspektywa gry (2026-12-14, decyzja użytkownika):** widok w perspektywie zamiast z góry – zaakceptowana próba v0.3: kamera 25 m nad gruntem, pochylona 72°, kąt widzenia 24° (w poziomie), pole gry na cały ekran (od dołu do paska wyniku), statek i myśliwce 3,5 m nad gruntem, cienie ze słońca z renderu v15. Wcześniejsze próby: 56° (za nisko, gra na połowie ekranu), 62° (myśliwce u góry za małe). Konsekwencja: tło trzeba przenieść z Blendera jako scenę 3D (płaskie kafle mają płaskie ściany).

4. **Przejście na Godota (2026-12-14, decyzja użytkownika):** po teście na telefonie (60 FPS) gra przechodzi z HTML na Godot 4 (projekt `godot/`); wersja HTML zostaje jako wzór. Na razie bez ekranu startowego – gra zaczyna się od razu po uruchomieniu aplikacji (ekran startowy później). Użytkownik chce, żeby Godot czerpał z Blendera – sposób do ustalenia.

3. **Próba w silniku Godot 4 (2026-12-14):**
    - Godota nie było na komputerze; za zgodą użytkownika pobrany przenośny Godot 4.8 (oficjalne wydanie z GitHuba) do `godot_bin/` – poza repozytorium (`.gitignore`).
    - Projekt próbny w `godot/` (osobno, wersja HTML bez zmian): Przedpole z kafli + grunt z paralaksą + cień płyt + dym, statek gracza, eskadry T1–T3 na zmianę, cień statków w shaderze z map wysokości (te same liczby co HTML: `PP_ALT` 3,5 m, `PP_SUN` (36,9; 63,0), zakres map −0,3…3,5 m). Opis i instrukcja APK: `godot/PROBA_GODOT.md`.
    - Założenia: renderer „Compatibility” (najszersza zgodność z telefonami), ekran 900 jednostek szerokości, wysokość dopasowana do telefonu; Przedpole zapętlone; bez menu, pauzy i dźwięku. Kafle skopiowane do `godot/assets`.
    - Test na komputerze: 60 FPS, wszystko działa (zrzut `godot/zrzut_proby.png`).
    - APK (decyzja użytkownika: test na telefonie): `godot/build/planeta_proba.apk`, klucz debug, tylko ARM 64-bit. Pierwsza wersja cienia (maska w osobnym buforze) nie działała na Androidzie – zamiana na sylwetki liczone wprost w shaderze (do 12 myśliwców + statek). Test na emulatorze: 60 FPS, cienie działają.
    - Test użytkownika na telefonie (2026-12-14): gra działa bardzo płynnie, 60 FPS.
    - `godot/build/` (APK) poza repozytorium – za duży, odtwarzalny z projektu.
2. **Przeniesienie do folderu i repozytorium PLANETA (2026-12-14):**
    - Gra (`index.html` v0.1.0 + `sm/`) skopiowana z podglądu roboczego „PLANETA – podgląd roboczy” (pliki zgodne co do bajtu); `music/`, `music.mp3`, `apple-touch-icon.png` z `GALAXY/prototyp` (identyczne z podglądem).
    - Skrypty Blendera `planeta_przedpole_v13–v15.py` skopiowane do `blender/`, rendery do `blender/render/przedpole/`. W GALAXY nic nie skasowano – stare kopie użytkownik usuwa ręcznie.
    - Pełne rendery PNG (`przedpole_01–09.png`, `przedpole_01B.png`, `przedpole_grunt.png`, ok. 7 MB każdy) są tylko na dysku – wyłączone z repozytorium (`.gitignore`), żeby każdy nowy render nie powiększał historii o ~70 MB. W repozytorium są `przedpole_info.json` i mapy wysokości.
    - Repozytorium: `github.com/piotrslodzinka/planeta`, gałąź `main`.

1. **Wydzielenie PLANETY z GALAXY (2026-12-13) – streszczenie wcześniejszych decyzji:**
    - Decyzja użytkownika: kampania „Planeta (BETA)” z GALAXY (stan v0.111.3) staje się osobną grą, nazwa robocza PLANETA; wersje od v0.1.0. Tryb w GALAXY nie jest już aktualizowany.
    - Koncepcja: zamiast statku-matki – powierzchnia nieznanej, militarnie uprzemysłowionej planety. Strefy: 1 Przedpole, 2 Kopalnie i rafinerie, 3 Elektrownie, 4 Bazy lotnicze, 5 Pas fortyfikacji, 6 Cytadela.
    - Przedpole: 4 sekcje × 37,8 m gruntu = 4 × 54 s; eskadry wg scenariusza (wzorce E1–E9, T1–T3); nic na ziemi nie strzela (decyzja użytkownika); pojazdów nie zwiększać i nie dodawać (decyzja użytkownika).
    - Render (skrypt `planeta_przedpole_v15.py`): CYCLES, 64 próbki + odszumianie (decyzja użytkownika); 200 px/m, kafle 1800 × 3600 px (w grze 900 × 1800 jednostek, 1 m = 100 jednostek); kamera ortograficzna pochylona 20° (`CAM_TILT`), kafel = 19,16 m gruntu, strefa = 8 kafli.
    - Słońce `SUN_DIR` (0,6; −0,5; −1,63) – ok. 0,48 m cienia na 1 m wysokości (wyżej niż pierwotnie, dla grywalności – decyzja użytkownika); `SUN_ANGLE` 4.
    - Zawartość kafli: grafitowe płyty (moduł 1,5 m), bordowy grunt w prześwitach, kręte drogi z połączeniami „na zakładkę”, łączniki w szachownicę, lądowiska, place kontenerów (STORAGE), składy paliwa (FUEL), pojazdy, podniesione/obniżone płyty, kominy, estakady, maszty, anteny, brud; napisy SECTION #NN + nick testera + nazwa obszaru; numery płyt S#NN.P#NNN.
    - Gra: przewijanie 70·cos 20° jednostek/s; grunt 0,93 × prędkości płyt (co drugi kafel odbity), przyciemniony; cień płyt na gruncie; dym/mgła 1,55 × prędkości.
    - Cień statków: lot 3,5 m nad gruntem (`PP_ALT`); przesunięcie = (3,5 − h) × (36,9; 63,0) jednostek (`PP_SUN`); liczony punkt po punkcie z map wysokości `sm/pph01–08.png` (216 × 432, jasność = wysokość −0,3…3,5 m). Mapy działają tylko ze strony WWW, nie z pliku lokalnego.
    - Nicki testerów: Marcus Aurelius, Kajtoni11, Aga, Leo, Katy Shape, MJisGOAT, Jerry Germaniec, Adam Krówka, Climat. Nick nigdy nie występuje sam.
