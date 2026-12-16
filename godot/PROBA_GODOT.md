# PLANETA – próba w Godot 4 (v0.1, 2026-12-14)

Mała próba, czy przenieść grę z HTML do silnika Godot. Wersja HTML (`PLANETA\index.html`) zostaje bez zmian.

## Co jest w próbie

- Przewijane Przedpole z 8 kafli (`pp01–08`), grunt pod spodem z paralaksą (`ppg`), cień płyt na gruncie, dym/mgła.
- Statek gracza: strzela sam; palec – przeciąganie, mysz – statek za kursorem, strzałki/WASD.
- Eskadry myśliwców (jedna naraz, stopnie T1 → T2 → T3 na zmianę): wlot łukiem do szyku, kołysanie, nurkowania na gracza, strzały. Zestrzelenie całej eskadry = bonus 50 × liczba myśliwców.
- Cień statku i myśliwców liczony na karcie graficznej (shader `obj_shadow.gdshader`) z map wysokości `pph01–08` – ta sama zasada i te same liczby co w HTML (lot 3,5 m nad gruntem, to samo słońce). Sylwetki cieni liczy sam shader z pozycji statków (bez dodatkowego bufora – wersja z buforem nie działała na Androidzie).
- 3 statki, koniec gry, licznik FPS. Przedpole jest zapętlone (bez ekranu startowego, pauzy, dźwięku – to nie było celem próby).

## Pliki

| Plik | Co to |
|---|---|
| `project.godot` | ustawienia projektu (ekran pionowy 900 szer., renderer „Compatibility” – działa na większości telefonów) |
| `main.gd` | cała logika i rysowanie |
| `obj_shadow.gdshader` | cień statków z map wysokości |
| `plate_shadow.gdshader` | cień płyt na gruncie |
| `assets/` | kopie kafli i grafik z `sm/` |
| `export_presets.cfg` | ustawienia eksportu na Androida (APK) |

## Jak uruchomić na komputerze

1. Uruchom `PLANETA\godot_bin\Godot_v4.8-stable_win64.exe`.
2. „Importuj” → wskaż `PLANETA\godot\project.godot` → „Importuj i edytuj”.
3. Klawisz F5 (lub ▶ w prawym górnym rogu) – gra startuje w oknie.

## Gotowy APK

`godot\build\planeta_proba.apk` (ok. 37 MB, wersja testowa podpisana kluczem debug, telefony ARM 64-bit). Skopiuj na telefon i zainstaluj (trzeba zezwolić na instalację z nieznanych źródeł).

## Jak samemu zrobić APK

1. Szablony eksportu (Android) są już w `godot_bin\editor_data` – Godot w `godot_bin` działa w trybie przenośnym (plik `._sc_`), więc ustawienia i szablony trzyma obok siebie.
2. Ścieżki są już ustawione (Android SDK `C:\Users\Piotr\AppData\Local\Android\Sdk`, Java `C:\Program Files\Android\Android Studio\jbr`, klucz debug `~\.android\debug.keystore`). Do Android SDK doinstalowane: build-tools 36.1.0, platforma android-36, cmdline-tools (oficjalne paczki Google, licencja SDK była już zaakceptowana).
3. Projekt → Eksportuj → „Android” → Eksportuj projekt → plik `build\planeta_proba.apk`.
4. Plik APK skopiuj na telefon i zainstaluj (trzeba zezwolić na instalację z nieznanych źródeł).

## Test (2026-12-14)

Uruchomione na tym komputerze (Godot 4.8, karta NVIDIA RTX 2060): 60 FPS, kafle, grunt, eskadra, strzelanie, bonus i cienie działają; cień przesuwa się zależnie od wysokości terenu (na lądowiskach i kontenerach bliżej statku).

Android (emulator Medium Phone API 35 z kartą graficzną komputera): gra działa, 60 FPS, cienie statków widoczne (zrzut `godot/zrzut_android.png`). Emulator nie zastąpi telefonu – płynność i sterowanie palcem trzeba sprawdzić na prawdziwym urządzeniu.

## Próba perspektywy (2026-12-14)

Osobna aplikacja `PLANETA perspektywa` (`build\planeta_perspektywa.apk`, instaluje się obok pierwszej próby). Scena `perspektywa.tscn` / `perspektywa.gd` – te same zasady gry, ale świat w 3D: obecne kafle leżą na ziemi, kamera 19 m nad gruntem pochylona 56° (kąt widzenia 32°), statek i myśliwce 3,5 m nad gruntem, cienie ze słońca (kierunek jak w renderze v15). Ściany obiektów są jeszcze płaskie – docelowo scena 3D z Blendera z oświetleniem zapisanym w teksturach. Na komputerze: `Godot ... --path godot -- --persp`. Emulator: 60 FPS, cienie działają (zrzut `zrzut_perspektywa.png`).


v0.2 (2026-12-14, uwagi użytkownika: kąt trochę wyższy, gra działa tylko na połowie ekranu): kamera pochylona 62°; pole gry liczone z kadru – od dołu ekranu do paska wyniku (szyk eskadry u góry ekranu, statek na dole).

v0.3 (2026-12-14, uwagi użytkownika: jeszcze większy kąt, myśliwce za małe): kamera 25 m nad gruntem, pochylona 72°, kąt widzenia 24° – myśliwce u góry ekranu ok. 1/4 mniejsze niż na dole (w v0.2 o połowę); pole gry nadal na cały ekran.

v0.4 (2026-12-14): zamiast płaskich kafli prawdziwa scena 3D z Blendera – skrypt `blender/planeta_przedpole_v16.py` zapisuje `godot/assets/przedpole/przedpole.glb`:
- ta sama plansza co w v15 (SEED 1), światło i cienie z CYCLES wypalone w teksturach (9 kawałków planszy `ST_01…ST_09` po 19 m);
- obiekty do zniszczenia osobno, z nazwami: `DS_cont_C20_0001`, `DS_veh_truck_003`, `DS_ship_002`, `DS_tank_004`, `DS_fueltruck_005` (lista z pozycjami w `przedpole_godot.json`);
- w grze: shader `baked.gdshader` – kolor z tekstury, Godot dokłada tylko cienie na żywo (statek, myśliwce, obiekty do zniszczenia).
Pliki sceny (`assets/przedpole/`) nie trafiają do repozytorium (duże, odtwarzalne skryptem); bez nich gra pokazuje płaskie kafle jak w v0.3.
Test na scenie próbnej (wypalanie w niskiej jakości, 3 min): komputer i emulator 60 FPS, cienie statku i myśliwców na płytach działają.
Pełne wypalenie u użytkownika (2026-12-14, Blender 5.0, ok. 15 min): czyste światło bez szumu, na komputerze 60 FPS; APK z pełną sceną ok. 96 MB (tekstury w dwóch formatach dla różnych telefonów).

v0.5 (2026-12-14, uwaga użytkownika: brak odbić światła i głębi jak w podglądzie Blendera; wybrane punkty 1 i 3, słońce bez zmian): skrypt v17 – w teksturze tylko światło rozproszone, obok mapa materiału (_mat: siła odbicia, chropowatość, słońce) i mapa nierówności (_nrm); płyty mają wgniecenia, rysy, przetarte jaśniejsze krawędzie i większe różnice odcienia. Gra liczy na żywo odbicie nieba (city.exr z Blendera, odbarwione) i błysk słońca (shader baked.gdshader). Mapy _mat/_nrm i tekstury obiektów do zniszczenia w grze zmniejszone do 1024 px (APK ok. 109 MB). Komputer 60 FPS. Porównanie: godot/porownanie_v16_v17.png.

Mniejszy APK (2026-12-14, wygląd v0.5 bez zmian): 109 → ok. 57 MB. APK perspektywy nie zawiera płaskich kafli i map wysokości 2D (gra ich nie wczytuje, gdy jest scena 3D); tekstury światła sceny zapisane jako WebP (jakość 0,85) zamiast bezstratnie; mapy połysku i nierówności obiektów do zniszczenia 512 px. APK próby 2D nie zawiera sceny 3D. Ustawienia importu tekstur sceny (pliki .import w assets/przedpole) są w repozytorium. Test: komputer i emulator 60 FPS, zrzut prawie identyczny (średnia różnica 3/255).

v0.6 – próba światła na żywo (2026-12-14, prośba użytkownika: sprawdzić światło jak w podglądzie Blendera; słońce w tym samym kierunku): osobna aplikacja PLANETA światło (build/planeta_swiatlo.apk, ok. 81 MB, eksport Android swiatlo, cecha swiatlo; na komputerze --persp --live). Skrypt Blendera v18 (BAKE_MODE PBR) wypala tylko materiały: kolor, mapę ORM (zacienienie szczelin, chropowatość, metal) i nierówności – do assets/przedpole_live (41 min). Światło liczy gra: słońce 2,0, niebo city.exr jako światło otoczenia 1,5 i odbicia 3,0, tonowanie AgX. Mapy ORM i nierówności 1024 px. Komputer i emulator 60 FPS; na telefonie do sprawdzenia. v0.5 bez zmian. Porównanie: godot/porownanie_swiatlo_na_zywo.png.

v0.7 – nowy myśliwiec gracza (2026-12-14, prośba użytkownika: statek w klimacie korwety Bogusława Polcha): zamiast trójkąta model 3D z Blendera – skrypt `blender/planeta_mysliwiec_v1.py` zapisuje `assets/mysliwiec/mysliwiec.glb` (własny projekt: skrzydło-grot, długi grzbiet, ciemne bloki silników, stateczniki, czerwone pierścienie, oznaczenia P-1 i znak planety). Model oświetla słońce gry, rzuca cień. Gdy modelu brak – trójkąt jak dotąd. Komputer 60 FPS, zrzut `zrzut_mysliwiec.png`, APK perspektywy ok. 61 MB.

v0.7.1 – myśliwiec v2 (2026-12-14, uwaga użytkownika: „spróbuj jeszcze raz”): skrypt `blender/planeta_mysliwiec_v2.py` – smukły kadłub z igłowym dziobem, wysoki statecznik, jeden silnik z dyszą, wloty po bokach, skrzydło podwójnej delty. Komputer 60 FPS, zrzut `zrzut_mysliwiec.png`.

v0.8 – spadające myśliwce (2026-12-14, prośba użytkownika: zestrzelone myśliwce mają spadać na ziemię i się rozbijać): zestrzelony myśliwiec nie znika – leci dalej siłą rozpędu, koziołkuje, ciemnieje, ciągnie dym i ogień, a jego cień zbiega się z nim przy ziemi. Upadek ok. 1,4 s („grawitacja” 4 m/s², mniejsza niż prawdziwa, żeby było go widać). Na ziemi (0,22 m, wierzch płyt): kula ognia, iskry, odłamki, kłęby dymu, ciemna plama i zwęglony wrak, który dymi ok. 4,5 s i odjeżdża razem z mapą. Punkty jak dotąd w chwili trafienia. Dym i ogień jako kwadraty zwrócone do kamery (MultiMesh), najwyżej 900 naraz. Komputer 60 FPS, zrzut `zrzut_zestrzelenie.png`, APK perspektywy ok. 61 MB. Test zrzutów: `-- --persp --shot=<folder> --times=3,5.6,7.2`.

v0.8.1 – słabszy efekt zestrzelenia (2026-12-14, uwaga użytkownika: „za wielkie rozbłyski, za dużo dymu”): kula ognia przy uderzeniu ok. 2× mniejsza i bledsza (4 kłęby zamiast 10), o połowę mniej iskier i odłamków, smuga dymu za spadającym ok. 2× cieńsza i rzadsza, wrak dymi 2,5 s zamiast 4,5 s i słabiej. Zrzut `zrzut_zestrzelenie.png`, komputer 60 FPS.

v0.8.2 – różne zestrzelenia (2026-12-15, prośba użytkownika: „nie każdy niech tak kończy”): zakończenie losowane (nie dwa razy z rzędu to samo), szanse w `DEATH_W`: rozbicie z wybuchem i wrakiem jak v0.8.1 (30%), ciche spadanie – szary dym bez ognia, wolny ślizg, na ziemi kurz, mała plama i wrak dymiący krótko (20%), wybuch w powietrzu – kula ognia, iskry i odłamki spadające na ziemię, bez wraku (20%), rozpad na 4 kawałki (ćwiartki grafiki myśliwca), każdy koziołkuje i spada osobno z cienkim dymem (15%), korkociąg – spirala w dół, potem rozbicie z wybuchem (15%). Test pojedynczego zakończenia: `-- --persp --death=N` (0–4). Komputer 60 FPS.

v1.0 – błękitne obiekty, pojazdy, „Taran” (2026-12-16, decyzja 13): scena ze skryptu v20 (grunt osobno: GR_NN; `przedpole_godot.json` podaje drogę i stacje nadawcze), modele z `planeta_modele_v1.py` w assets/modele. Komputer 60 FPS, APK 71 MB. Zrzut: `zrzut_v10.png`. Próby na komputerze: `--scroll=10700` (start na początku 4. sekcji; sekcja = 3552), `--pair` (Tarany zawsze parami), `--aim_ds` (wraki lecą na błękitne obiekty), `--streak_k= --gloss_k=` (smugi i połysk). Próba jednej sekcji w Blenderze: `-- --test --all --chunks=6,7,8 --out=<folder>` (ok. 3 min).

v0.9 – teren w jednym kolorze (2026-12-16, decyzja 12): skrypt v19 (MONO) wypala światło na neutralnej szarości do assets/przedpole_mono (32 min), a granat #26265a nakłada gra w `baked.gdshader`: plate_col (kolor), mono_k (jasność terenu), paint_k (napisy i pasy), gloss_k (połysk płyt), planet_k (planeta i nazwy sekcji). Strojenie na komputerze bez zmian w plikach: `-- --persp --mono_k=0.3 --paint_k=1.5`. Mapa _mat: R = farba, G = rodzaj powierzchni, B = słońce. Komputer 60 FPS, APK ok. 62 MB. Porównanie: `porownanie_granat_v09.png`. Poprzednia scena (v17) zostaje w assets/przedpole, poza APK.
