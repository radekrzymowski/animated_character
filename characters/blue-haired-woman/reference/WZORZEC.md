# Wzorzec wyglądu i pomiary referencyjne — 01.05 / 01.06
Status: robocze decyzje produkcyjne, 2026-12-13. Obejrzano kontaktowy arkusz dziewięciu oryginalnych grafik z archiwum i pełny obraz A-pose.
## Hierarchia referencji
- REF-01: nadrzędny wzorzec twarzy, koloru i charakteru włosów, okularów oraz stylu półrealistycznego anime. Nie służy do pomiaru sylwetki.
- REF-06: nadrzędny wzorzec sylwetki z przodu, pozy technicznej, pełnego stroju i rozmieszczenia dodatków. Głowa ma zachować cechy REF-01, a nie być kopiowana bezkrytycznie.
- REF-04: kontrola neutralnego przodu, bez narzucania pozy.
- REF-05a/b/c: pomocnicze referencje grubości sylwetki, profilu twarzy, tyłu płaszcza i włosów. Nie wolno ich traktować jako rzutów tego samego modelu.
- REF-03 i REF-02: kontekst i sposób noszenia stroju, nie geometria.
- REF-07: wyłącznie pomocniczy model sheet. Nie przyjmować podziałki, wzrostu 170 cm, proporcji ani zmodyfikowanych guzików za obowiązujące. Brakuje przeciwnego profilu w tej samej A-pose.
## Weryfikacja obrysu
Automatyczne obliczenie prostokąta pikseli o alfa >=200. Współrzędne (x_min,y_min,x_max,y_max) włącznie, początek lewy górny róg. Wszystkie poniższe obrazy 1086×1448:
| REF | Obrys alfa | Wysokość w px |
|---|---|---:|
| 04 | 277,8,807,1443 | 1436 |
| 05a | 380,11,711,1439 | 1429 |
| 05b | 277,8,803,1440 | 1433 |
| 05c | 336,8,671,1438 | 1431 |
| 06 | 119,7,965,1437 | 1431 |
Różnica wysokości neutralnych ujęć maks. 7 px (~0,49% wysokości), ale jest to obrys włosów i butów, nie dowód zgodności anatomicznej. Profile mają różny kontur fryzury, twarzy, klatki i płaszcza. W widokach neutralnych nogi i ręce są zasłonięte przez płaszcz. Nie wymuszać zgodności niezależnym skalowaniem X/Y.
## Proporcje robocze REF-06
H_img = 1430 px (od y=7 do y=1437, bez liczenia obu końców). Poniższe y odczytane ręcznie z obrazu i zaokrąglone; nie są pomiarami kości. Z=(1437-y)/1430; wysokość względem podstawy z butami i fryzurą, nie rzeczywista wysokość anatomiczna.
| Punkt widoczny lub orientacyjny | y [px] | Z/H_img | Pewność |
|---|---:|---:|---|
| Czubek włosów | 7 | 1,000 | obrys alfa |
| Linia oczu | 145 | 0,903 | widoczny obszar za okularami |
| Broda | 225 | 0,848 | widoczna |
| Środek barków | 310 | 0,788 | przybliżony pod płaszczem |
| Środki łokci | 485 | 0,666 | przybliżone pod rękawami |
| Środek paska | 535 | 0,631 | widoczny, nie staw biodrowy |
| Nadgarstki | 660 | 0,543 | okolica mankietów |
| Krok spodni | 705 | 0,512 | widoczny, nie środek miednicy |
| Końce palców | 780 | 0,459 | przybliżone |
| Górna krawędź butów | 1350 | 0,061 | widoczna, nie kostka |
| Spód butów | 1437 | 0,000 | obrys alfa |
Szacowane odwiedzenie ramion w projekcji czołowej ok. 32–35° od pionu na podstawie linii bark–nadgarstek (nie pomiar rotacji stawu). W projekcie robocze 40° może zostać zmienione po sprawdzeniu riggu. Nie wyprowadzać wysokości czaszki z czubka włosów. Położenie kolan, stawów biodrowych, kostek oraz objętość miednicy i klatki pozostają niezmierzone. Doprecyzować w etapie 02 na bazie anatomicznej w dopasowanej odzieży.
## Zakres ruchu — cel testów, nie sztywne limity stawów
Neutralny bezruch, przeniesienie ciężaru, pojedynczy krok, chód, uniesienie i zgięcie ręki, skręt tułowia, obrót/pochylenie głowy, mruganie i podstawowa mimika. Włosy i trencz mają reagować wtórnie; nie rozciągać twarzy. Dokładne zakresy ruchu i wzrost fizyczny pozostają niezatwierdzone. Dla bazy użyć skali względnej do chwili dopasowania.

## Arkusz parametrów etapu 02 — 2026-12-14
Status: zdefiniowana metoda; bez nowego modelu i pomiarów. H = wysokość anatomiczna od płaszczyzny podeszwy bosej stopy do wierzchołka głowy, bez włosów i butów, w ustalonej pozie stojącej. Nie utożsamiać H z H_img. Proponowana konwencja Blendera: Z do góry, X poprzecznie, przód -Y, podłoże Z=0, symetria bazowa X=0; orientację importu potwierdzić. Pomiar długości segmentu 3D między punktami, nie różnica wysokości w A-pose.
| Parametr | Definicja / metoda | Jednostka | Wartość / status |
|---|---|---|---|
| H | podłoże–wierzchołek głowy | m | nieustalona |
| H głowy/H | vertex–broda / H | stosunek | do pomiaru na bazie |
| Szerokość barków/H | odległość acromion L–R / H | stosunek | do pomiaru; nie pivoty |
| Klatka/H | maks. szerokość i głębokość na oznaczonym poziomie, osobne wartości | stosunki | poziom i wartości do ustalenia |
| Miednica/H | szerokość między oznaczonymi punktami kostnymi, osobno zewnętrzna szerokość bioder | stosunki | nieznana pod płaszczem |
| Ramię/H | centrum barku–centrum łokcia | stosunek | do dopasowania na bazie |
| Przedramię/H | centrum łokcia–centrum nadgarstka | stosunek | do dopasowania |
| Dłoń/H | punkt nadgarstkowy–koniec palca środkowego, ustalona poza | stosunek | do pomiaru |
| Udo/H | centrum stawu biodrowego–centrum kolana | stosunek | do dopasowania |
| Podudzie/H | centrum kolana–centrum stawu skokowego | stosunek | do dopasowania |
| Stopa/H | pięta–najdłuższy palec, rzut na podłoże | stosunek | do pomiaru bez butów |
| Pozycje stawów | XYZ/H, L/R oraz metoda oszacowania | stosunki | do zapisania na bazie |
| A-pose | odwiedzenie ramienia względem pionu tułowia, osobno rotacja i zgięcie | stopnie | 40° roboczo; REF-06 ok. 32–35° w rzucie, nie pomiar riggu |

Źródła definicji anatomicznych i porównawczych danych: [anatomia](../../../docs/anatomia.md). Definicje długości riggu powyżej są konwencjami projektowymi, nie definicjami ANSUR II. Wszystkie parametry liczbowe poza dotychczasowym kątem roboczym pozostają otwarte. Po zbudowaniu bazy zapisać wartość, źródło, tolerancję dobraną do ujęć, rzeczywiste odchylenie i status. Pomiar cyfrowy można zapisywać np. do 0,001 H, co jest rozdzielczością zapisu, nie tolerancją odbioru. Odbiór dopiero po porównaniu widoków i kontroli geometrii.
