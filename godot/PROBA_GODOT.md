# PLANETA – próba w Godot 4 (v0.1, 2026-12-14)

Mała próba, czy przenieść grę z HTML do silnika Godot. Wersja HTML (`PLANETA\index.html`) zostaje bez zmian.

## Co jest w próbie

- Przewijane Przedpole z 8 kafli (`pp01–08`), grunt pod spodem z paralaksą (`ppg`), cień płyt na gruncie, dym/mgła.
- Statek gracza: strzela sam; palec – przeciąganie, mysz – statek za kursorem, strzałki/WASD.
- Eskadry myśliwców (jedna naraz, stopnie T1 → T2 → T3 na zmianę): wlot łukiem do szyku, kołysanie, nurkowania na gracza, strzały. Zestrzelenie całej eskadry = bonus 50 × liczba myśliwców.
- Cień statku i myśliwców liczony na karcie graficznej (shader `obj_shadow.gdshader`) z map wysokości `pph01–08` – ta sama zasada i te same liczby co w HTML (lot 3,5 m nad gruntem, to samo słońce).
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

## Jak zrobić APK

1. W Godocie: Edytor → Zarządzaj szablonami eksportu → Pobierz i zainstaluj (ok. 1,3 GB, jednorazowo).
2. Edytor → Ustawienia edytora → Eksport → Android: ścieżka Android SDK `C:\Users\Piotr\AppData\Local\Android\Sdk`, ścieżka Java SDK `C:\Program Files\Android\Android Studio\jbr`.
3. Projekt → Eksportuj → „Android” → Eksportuj projekt → plik `build\planeta_proba.apk`.
4. Plik APK skopiuj na telefon i zainstaluj (trzeba zezwolić na instalację z nieznanych źródeł).

## Test (2026-12-14)

Uruchomione na tym komputerze (Godot 4.8, karta NVIDIA RTX 2060): 60 FPS, kafle, grunt, eskadra, strzelanie, bonus i cienie działają; cień przesuwa się zależnie od wysokości terenu (na lądowiskach i kontenerach bliżej statku).
