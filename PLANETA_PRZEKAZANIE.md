# PLANETA – dokument przekazania (stan na 2026-12-13, v0.1.0)

Ten dokument otwiera każdą nową rozmowę o PLANECIE. Użytkownik: Piotr, Product Lead (nie programista), pisze po polsku – odpowiadaj po polsku, zwięźle.

## 1. Czym jest PLANETA

- Osobna gra (nazwa robocza), wydzielona 13.12.2026 z trybu „Planeta (BETA)” gry GALAXY (stan z GALAXY v0.111.3).
- Pionowy shooter: statek gracza leci nad powierzchnią nieznanej, militarnie uprzemysłowionej planety; strzela sam; sterowanie palcem (przeciąganie), myszą (statek za kursorem) albo strzałkami/WASD.
- Strefy planety (plan): 1 **Przedpole** (gotowe), 2 Kopalnie/rafinerie, 3 Elektrownie, 4 Bazy lotnicze, 5 Fortyfikacje, 6 Cytadela.
- Przedpole: 4 sekcje po 54 s (37,8 m gruntu każda), eskadry myśliwców wg scenariusza (wzorce E1–E9, stopnie T1–T3), żółty trójkąt ostrzega przed wlotem eskadry, zestrzelenie całej eskadry = bonus 50 × liczba myśliwców, 3 statki, pauza (przycisk / Esc / P), na końcu „Przedpole zaliczone!”.
- Obiekty na ziemi (kontenery, zbiorniki, cysterny, statki, pojazdy) jeszcze NIE są do zniszczenia. Nic na ziemi nie strzela (decyzja użytkownika).

## 2. Gdzie co jest

| Co | Gdzie |
|---|---|
| Folder projektu na dysku | `C:\Users\Piotr\Desktop\PLANETA` (użytkownik zakłada; trzeba poprosić o dostęp do folderu) |
| Gra | `PLANETA\index.html` (jeden plik) + `sm\` (kafle i grafiki) + `music\`, `music.mp3`, `apple-touch-icon.png` |
| Podgląd roboczy (prywatny) | „PLANETA – podgląd roboczy”, slug `9854c9fe-c2fd-4d74-b19c-0fccdd803edb` – publikować każdą zmianę |
| Repozytorium / testerzy | GitHub `piotrslodzinka/planeta` (użytkownik zakłada; potem GitHub Pages) – „wydaj” = wypchnięcie wersji dla testerów |
| Skrypty Blendera | na razie `GALAXY\blender\planeta_przedpole_v13–v15.py` (najnowszy v15) – przenieść do `PLANETA\blender` |
| Rendery | `GALAXY\blender\render\przedpole\` (przedpole_01–08.png, przedpole_grunt.png, przedpole_wys_01–08.png, przedpole_info.json) |
| Historia decyzji sprzed wydzielenia | `GALAXY\DECYZJE_I_PYTANIA.md`, wpisy 357–368 |
| Dokumenty PLANETY | `CHANGELOG.md`, `DECYZJE_I_PYTANIA.md`, `POMYSLY_ROZWOJU.md` (wersje startowe gotowe – do zapisania w folderze PLANETA) |

GALAXY: tryb „Planeta (BETA)” zostaje w GALAXY w stanie v0.111.3 i NIE jest już aktualizowany.

## 3. Tło – Przedpole (Blender → gra)

- Skrypt `planeta_przedpole_v15.py` (Blender, domyślnie **CYCLES**, 64 próbki + odszumianie – decyzja użytkownika). Parametry na górze skryptu.
- Render: 200 px/m, kafle 1800 × 3600 px (w grze 900 × 1800 jednostek; 1 m = 100 jednostek), szerokość ekranu 9 m.
- Kamera ortograficzna pochylona 20° do przodu (`CAM_TILT`) – widać boki płyt i konstrukcji; kafel = 18 / cos 20° = 19,16 m gruntu; strefa = 8 kafli. Pozycje w `przedpole_info.json` są w metrach gruntu: y na ekranie = y·cos 20° + wysokość·sin 20°.
- Słońce: `SUN_DIR` (0,6; −0,5; −1,63) – wysoko (cienie o połowę krótsze niż wcześniej, dla grywalności). `SUN_ANGLE` 4 = ostre cienie; do sprawdzenia 8–12 dla miękkości.
- Zawartość: grafitowe płyty (moduł 1,5 m, scalone wzdłuż dróg), bordowy grunt w prześwitach, kręte drogi z połączeniami „na zakładkę” (trapez w pasy niebiesko-czerwone), łączniki w szachownicę na końcach dróg, lądowiska (3×3 m lub 4 × 1,5 m, żółte narożniki, okrąg, czerwone H) – część ze statkami i wózkami, place kontenerów (STORAGE: 5 typów, piętrowo, środek pusty, ogrodzenie, lampa w narożniku), składy paliwa (FUEL: zbiorniki w obwałowaniu, rurociąg, pompownia, cysterny), pojazdy na drogach (nie zwiększać i nie dodawać – decyzja użytkownika), podniesione/obniżone płyty, kominy, estakady rur, maszty, anteny, detale płyt, brud i zacieki, napisy SECTION #NN + nick testera + nazwa obszaru (zielone), numery płyt S#NN.P#NNN (bardzo ciemny grafit).
- Dodatkowe wyjścia: `przedpole_grunt.png` (sam grunt – paralaksa), `przedpole_wys_NN.png` (mapy wysokości 216 × 432, jasność = wysokość −0,3…3,5 m).
- W grze: `sm/pp01–08.webp` (kafle, prześwity przezroczyste), `sm/ppg.webp` (grunt), `sm/pph01–08.png` (mapy wysokości).
- Nicki testerów (używać zawsze): Marcus Aurelius, Kajtoni11, Aga, Leo, Katy Shape, MJisGOAT, Jerry Germaniec, Adam Krówka, Climat. Nick nigdy nie występuje sam.

## 4. Gra – najważniejsze mechanizmy

- Przewijanie: 70·cos 20° jednostek/s (sekcja = 54 s); koniec strefy = 4 × 3780 × cos 20°.
- Paralaksa: grunt 0,93 × prędkości płyt (co drugi kafel gruntu odbity lustrzanie), przyciemniony; cień płyt na gruncie (sylwetka kafla przesunięta w prawo-dół); dym/mgła rysowane w grze, 1,55 × prędkości.
- Cień statku i myśliwców: fizycznie z tego samego słońca – statki lecą 3,5 m nad gruntem (`PP_ALT`), przesunięcie = (3,5 − h) × (36,9; 63,0) jednostek; liczony punkt po punkcie: dla każdego piksela terenu wysokość z mapy → czy promień słońca trafia w statek. (Mapy działają tylko ze strony WWW, nie z pliku lokalnego.)
- Kod: przelot = funkcja `SM_make` (z GALAXY), moduł dźwięku `SFX` (z GALAXY, klucze `planeta_*`), własny ekran startowy, pasek, pauza, koniec. Hak testowy: `window.__planeta` (`smStart()`, `SMG`, `state`). W kodzie zostały nieużywane resztki statku z GALAXY (wieżyczki, włazy) – do wyczyszczenia.

## 5. Sposób pracy

- Każda zmiana gry = nowa wersja (`vX.Y.Z`: Y – nowa funkcja, Z – poprawka), numer w `CFG.version`; wpis w `CHANGELOG.md` (język gracza) i w `DECYZJE_I_PYTANIA.md` (szczegóły, liczby, założenia).
- Pomysły nie wdrażane od razu → `POMYSLY_ROZWOJU.md`.
- Przed zmianami wizualnymi – mockup/szkic.
- Test w przeglądarce (Playwright, przez lokalny serwer WWW – mapy wysokości), zrzut ekranu, potem: podgląd roboczy + zapis na dysk + git.
- Zapis na dysk: kopiuj pliki do unikalnych nazw w `/mnt/user-data/outputs/sync/` i commituj z nich; sprawdzaj rozmiary.
- Skrypty Blendera: nowa wersja = nowy plik `..._vN.py`; zostawiamy tylko 3 najnowsze (resztę użytkownik kasuje ręcznie – podaj listę).
- Blender: każdy render puszcza użytkownik („gotowe”), potem stage plików, konwersja do webp, podmiana w grze.
- W kodzie nigdy nie wstawiaj komentarzy `//` w środek jednoliniowego kodu.
- „wydaj” = wersja dla testerów na GitHub Pages (+ ewentualnie wiki).

## 6. Otwarte sprawy (kolejność do ustalenia z użytkownikiem)

1. **Próba w silniku Godot 4** (propozycja zaakceptowana do rozważenia): mała próba – przewijane Przedpole z kafli, statek, jedna eskadra, cień w shaderze z mapy wysokości; użytkownik otwiera projekt u siebie i eksportuje APK (ma Android Studio i JDK). Zapytać o zainstalowaną wersję Godota. Po próbie decyzja: przejście na Godota czy zostajemy przy HTML.
2. **Niszczenie obiektów na ziemi** – rekomendacja: zwykłe strzały; na początek nakładka (wybuch + wrak) na tle, docelowo osobne grafiki/modele; kapsuły z kontenerów (z kampanii GALAXY czy własny zestaw – do decyzji). Liczby w `POMYSLY_ROZWOJU.md`.
3. Miększe cienie w renderze (`SUN_ANGLE` 8–12) – użytkownik wyrenderował kawałek 7 próbnie.
4. Cokół komina (krawędzie wyglądają jak artefakty) – jaśniejszy beton albo usunąć.
5. Ostateczna nazwa gry.
6. Kolejne strefy planety.

## 7. Instalacja APK na telefonie bez kabla (Wi-Fi)
- Skrypt: `zainstaluj_apk.bat` (dwuklik) albo `zainstaluj_apk.ps1` – instaluje `godot\build\planeta_perspektywa.apk` przez `adb install -r` (adb z `%LOCALAPPDATA%\Android\Sdk\platform-tools`). Inny plik: `zainstaluj_apk.ps1 godot\build\inny.apk`.
- Warunki: telefon i PC w tej samej sieci Wi-Fi, na telefonie Opcje programisty > Debugowanie bezprzewodowe włączone.
- Pierwszy raz (albo po zmianie telefonu/resecie): parowanie `zainstaluj_apk.bat -Paruj` lub `adb pair IP:port kod` (kod z „Sparuj urządzenie za pomocą kodu parowania”).
- Skrypt pamięta adres telefonu (`godot_bin\telefon_ip.txt`, port 5555), a gdy on nie działa, szuka telefonu w sieci (mDNS). Restart telefonu wyłącza port 5555: włączyć wtedy Debugowanie bezprzewodowe i uruchomić skrypt. Jeśli nie znajdzie telefonu sam, podać port z głównego ekranu Debugowania bezprzewodowego: `zainstaluj_apk.bat -Polacz PORT`. Parowania nie trzeba powtarzać.
- Po każdym eksporcie APK uruchomić skrypt – nie trzeba już przerzucać pliku przez Dysk.
