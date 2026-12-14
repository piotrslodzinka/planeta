# PLANETA – decyzje i pytania

Najnowsze wpisy na górze. Historia sprzed wydzielenia gry: `GALAXY/DECYZJE_I_PYTANIA.md`, wpisy 357–368 (streszczenie poniżej, wpis 1).

## Otwarte pytania (kolejność do ustalenia z użytkownikiem)

1. Przeniesienie Przedpola z Blendera do Godota jako sceny 3D (oświetlenie wypalone w tekstury) – propozycja czeka na zgodę.
2. Niszczenie obiektów na ziemi – rekomendacja: zwykłe strzały, na początek nakładka (wybuch + wrak). Kapsuły z kontenerów: zestaw z GALAXY czy własny?
3. Miększe cienie w renderze (`SUN_ANGLE` 8–12).
4. Cokół komina – jaśniejszy beton albo usunąć.
5. Ostateczna nazwa gry.
6. Kolejne strefy planety.

## Decyzje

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
