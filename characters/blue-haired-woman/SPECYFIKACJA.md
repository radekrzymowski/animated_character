# Specyfikacja postaci — kobieta o niebieskich włosach
Wersja 0.4 | 2026-12-15 | ROBOCZY
## Cel
Wielokrotnie używalna postać do filmu animowanego w Blenderze, zachowująca wygląd dotychczasowej koncepcji i umożliwiająca rzeczywisty ruch kończyn oraz mimikę. Nie deformować całej ilustracji w zastępstwie ruchu.
## Utrwalone cechy koncepcji
Dorosła kobieta, jasna skóra, smukła sylwetka, niebieski falowany bob z asymetryczną grzywką, pomarańczowe okulary w złotych oprawkach, drobne kolczyki; czarny golf, długi beżowy trencz, beżowe spodnie, czarny pasek ze złotą klamrą i jasne sneakersy. Styl półrealistyczny anime. Wiek wizualny 25–30 lat jest szacunkiem, nie zatwierdzonym parametrem. Nie zmieniamy wyglądu bez uzasadnienia.
## Geometria i poza
A-pose jako główna poza robocza, zgodnie z wyborem użytkownika. Proponowany kąt 40° od tułowia pozostaje parametrem roboczym do weryfikacji z wybranym narzędziem. Symetryczna pozycja kończyn, neutralna miednica, głowa prosto, stopy na wspólnej płaszczyźnie. Asymetrie fryzury i twarzy zachować. Przygotować referencję anatomii w dopasowanej, neutralnej odzieży technicznej, bez płaszcza i okularów; oddzielnie pełny kostium. Wspólna geometria dla wszystkich widoków, w razie potrzeby poprzez model bazowy 3D.
## Parametry otwarte
Wzrost, wymiary, proporcje liczbowe, dokładny wiek, kolor oczu, szczegóły niewidoczne na referencjach, docelowa technika animacji 2D/2.5D/3D, wersja Blendera, zakres mimiki i ruchu. Nie przyjmować 170 cm jako ustalonego wzrostu. Do czasu decyzji używać proporcji względnych. Nie zamrażać kroju i palety na podstawie niespójnych wygenerowanych profili.
## Decyzje robocze z etapu 01
Twarz i styl: REF-01; sylwetka i kostium: REF-06; pozostałe widoki pomocnicze. Skala względna wg WZORZEC.md; wymagane testy ruchu: krok, przenoszenie ciężaru, gest ręki, obrót głowy i mimika. Baza 3D: w pierwszej kolejności MPFB, alternatywnie Blender Studio Human Base Meshes; Rigify po weryfikacji. Nie zatwierdzono ostatecznej techniki filmu. Szczegóły i blokady: [narzędzia](../../docs/narzedzia-bazy-postaci.md).
## Warunek odbioru
Komplet referencji, jednolita sylwetka i wygląd, możliwość niezależnej animacji stawów, poprawna mimika stosownie do zakresu i krótki test w Blenderze. Szczegóły: [PLAN_ZADAN.md](PLAN_ZADAN.md).
## Podstawa
[Rejestr dotychczasowych grafik](README.md), [anatomia](../../docs/anatomia.md), [CTS](../../docs/turnaround.md), [pozy](../../docs/pozy-bazowe.md), [kontrola jakości](../../docs/kontrola-jakosci.md). Szczegóły wyboru referencji, pomiary względne i ich ograniczenia: [WZORZEC.md](reference/WZORZEC.md). Dane o wzroście anatomicznym i zakrytych stawach pozostają otwarte.

## Etap 02
Konstrukcja i układ osi: [KONSTRUKCJA.md](anatomy/KONSTRUKCJA.md). Dane porównawcze: [ANTROPOMETRIA.csv](anatomy/ANTROPOMETRIA.csv), metodologia i ograniczenia: [ANTROPOMETRIA.md](anatomy/ANTROPOMETRIA.md). Nie są to zatwierdzone wymiary postaci. H pozostaje niezatwierdzony; nie przyjmować mediany ANSUR jako wzrostu bohaterki. Istnieje próbna siatka [HM08 v0.1](assets/base_v01/README.md) z pomiarami helperów; pomiary powierzchniowe, dopasowanie do referencji, pełna baza MPFB/.blend i odbiór anatomii pozostają otwarte. [Audyt](../../docs/audyt-2026-12-15.md).
