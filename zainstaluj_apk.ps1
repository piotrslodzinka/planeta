# Instaluje APK gry PLANETA na telefonie przez Wi-Fi (adb, Debugowanie bezprzewodowe).
#
# Uzycie:
#   .\zainstaluj_apk.ps1                         -> instaluje godot\build\planeta_perspektywa.apk
#   .\zainstaluj_apk.ps1 godot\build\inny.apk    -> instaluje wskazany plik
#   .\zainstaluj_apk.ps1 -Paruj                  -> jednorazowe parowanie telefonu (kod z telefonu)
#   .\zainstaluj_apk.ps1 -Polacz 34309           -> po restarcie telefonu: port z ekranu Debugowanie bezprzewodowe
#                                                   (albo pelny adres IP:port, gdy zmienilo sie IP)
#
# Telefon i PC musza byc w tej samej sieci Wi-Fi, a na telefonie wlaczone
# Opcje programisty > Debugowanie bezprzewodowe.

param(
    [string]$Apk = "godot\build\planeta_perspektywa.apk",
    [switch]$Paruj,
    [string]$Polacz
)

$ErrorActionPreference = "Stop"
$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
if (-not (Test-Path $adb)) { throw "Nie znaleziono adb: $adb" }

function Get-Urzadzenia {
    (& $adb devices) | Select-Object -Skip 1 | Where-Object { $_ -match "\tdevice$" } | ForEach-Object { ($_ -split "\t")[0] }
}

$plikIp = Join-Path $PSScriptRoot "godot_bin\telefon_ip.txt"

# Laczy sie z podanym adresem, ustawia staly port 5555 (dziala do restartu telefonu) i zapamietuje IP.
function Connect-Telefon([string]$adres) {
    $adres = $adres.Trim().Replace(",", ".")
    if ($adres -match "^\d+$" -and (Test-Path $plikIp)) {
        $adres = ((Get-Content $plikIp) -split ":")[0].Trim() + ":" + $adres
    }
    & $adb connect $adres | Out-Host
    if (@(Get-Urzadzenia) -notcontains $adres) { return }
    $staly = ($adres -split ":")[0] + ":5555"
    if ($adres -ne $staly) {
        & $adb -s $adres tcpip 5555 | Out-Null
        Start-Sleep -Seconds 3
        & $adb connect $staly | Out-Host
        & $adb disconnect $adres | Out-Null
    }
    Set-Content $plikIp $staly
}

if ($Paruj) {
    Write-Host "Na telefonie: Debugowanie bezprzewodowe > Sparuj urzadzenie za pomoca kodu parowania."
    $adres = Read-Host "Adres IP:port z okienka parowania (np. 192.168.1.23:37115)"
    $kod = (Read-Host "Szesciocyfrowy kod parowania").Replace(" ", "")
    & $adb pair $adres $kod
    Write-Host ""
    Write-Host "Teraz adres z glownego ekranu Debugowania bezprzewodowego (inny port niz przy parowaniu)."
    $adresPol = Read-Host "Adres IP:port (Enter = sprobuj znalezc automatycznie)"
    if ($adresPol) { Connect-Telefon $adresPol }
}

if ($Polacz) { Connect-Telefon $Polacz }

# Telefon podlaczony kablem (Debugowanie USB) albo sam znaleziony w sieci przez adb: przelaczamy adb na Wi-Fi (port 5555)
# i zapamietujemy IP, zeby nastepnym razem kabel nie byl potrzebny.
$usb = @(Get-Urzadzenia | Where-Object { $_ -notmatch ":" })
if ($usb.Count -gt 0) {
    $ip = ((& $adb -s $usb[0] shell ip -f inet addr show wlan0) | Select-String "inet (\d+\.\d+\.\d+\.\d+)").Matches.Groups[1].Value
    if ($ip) {
        & $adb -s $usb[0] tcpip 5555 | Out-Null
        Start-Sleep -Seconds 2
        & $adb connect "${ip}:5555" | Out-Null
        Set-Content $plikIp "${ip}:5555"
        Write-Host "Telefon polaczony przez Wi-Fi ($ip). Jesli jest podpiety kabel, mozna go odlaczyc."
    }
}

if (-not (Get-Urzadzenia) -and (Test-Path $plikIp)) {
    & $adb connect (Get-Content $plikIp).Trim() | Out-Null
    Start-Sleep -Seconds 1
}

# Nadal nic: szukamy telefonu w sieci (mDNS).
if (-not (Get-Urzadzenia)) {
    $uslugi = (& $adb mdns services) | Select-String "_adb-tls-connect"
    foreach ($u in $uslugi) {
        if ($u.Line -match "(\d+\.\d+\.\d+\.\d+:\d+)") { Connect-Telefon $Matches[1] }
    }
    Start-Sleep -Seconds 1
}

$urz = @(Get-Urzadzenia)
if ($urz.Count -eq 0) {
    Write-Host "Brak polaczonego telefonu." -ForegroundColor Red
    Write-Host "Sprawdz: ta sama siec Wi-Fi, wlaczone Debugowanie bezprzewodowe."
    Write-Host "Po restarcie telefonu: .\zainstaluj_apk.bat -Polacz PORT (port z ekranu Debugowanie bezprzewodowe)"
    Write-Host "Pierwszy raz? Uruchom: .\zainstaluj_apk.ps1 -Paruj"
    exit 1
}

if (-not (Test-Path $Apk)) { throw "Nie ma pliku APK: $Apk" }
$cel = $urz[0]
Write-Host "Instaluje $Apk na $cel ..."
# --no-incremental: caly plik trafia na telefon od razu, zerwanie Wi-Fi po instalacji niczego nie psuje.
& $adb -s $cel install --no-incremental -r $Apk
if ($LASTEXITCODE -ne 0) { Write-Host "Instalacja nie powiodla sie." -ForegroundColor Red; exit 1 }
Write-Host "Gotowe. Gra jest na telefonie." -ForegroundColor Green
