# Niezależne przeliczenie — 2026-12-14
Status: rachunki sprawdzone; nie odbiór anatomii. Snapshot 8eb3a217f97120079b242fa9ff453bec3f8828a6.
## ANSUR II
Ponownie obliczono P5/P50/P95 na 1986 rekordach publicznego pliku kobiecego ANSUR II z kopii https://github.com/jocimarcan/antopometric-database/blob/master/ANSUR_II_FEMALE_Public.csv (blob c0e8ad6668f006281aa6c7ec93084038cfb6692d). Kopia publicznego zbioru, nie porównano jej bajtowo z oryginalnym plikiem armii. Nie zapisano danych jednostkowych. Wykorzystano jedynie kolumny pomiarowe. Definicje i jednostki: https://ergoassessment.cam/ansur-2-data-explorer/ oraz https://www.openlab.psu.edu/datasets/ansur2/. Kwantyl: interpolacja liniowa, indeks (n-1)*p. Wszystkie 30 wymiarów przeliczono z kompletem 1986 dodatnich wartości. D16 = eyeheightsitting + stature - sittingheight; D29 = trochanterionheight - lateralfemoralepicondyleheight; D6 = lateralfemoralepicondyleheight - lateralmalleolusheight. Standardowe długości w mm dzielono przez 10, interpupillarybreadth (0,1 mm) przez 100 do cm. 
Maksymalna różnica względem ANTROPOMETRIA.csv: 0.05000 cm. Różnice wynikają z precyzji tabeli wtórnej lub konwencji kwantyla/zaokrąglenia; nie zastępowano pierwotnej tabeli. D16 P5/P50/P95: 142.125 / 151.700 / 162.600 cm; rozstaw źrenic: 5.550 / 6.200 / 6.750 cm.
Nowy plik [ANSUR_PRZELICZENIE.csv](ANSUR_PRZELICZENIE.csv) zawiera też rzeczywiste percentyle indywidualnych stosunków wymiar/wzrost, liczone dla każdej osoby przed kwantylem. To inna statystyka niż wcześniejszy iloraz median. Nie traktować ich jako niezależnych parametrów generowania sylwetki. Porównania antropometryczne wymagają tej samej definicji punktów i pozy.
## Model OBJ i helpery
Ponownie odczytano zapisany OBJ i CSV, a nie tylko raport. V=13380, F=13378, E=26756, triangulacja=26756, H=1.589787 m. Z=0. Charakterystyka Eulera V-E+F=2 (nie dowodzi braku samoprzecięć).
| Odcinek L | Przeliczony cm | Zapis cm |
|---|---:|---:|
| ramię | 23.236439 | 23.236 |
| przedramię | 21.058890 | 21.059 |
| dłoń do helpera końca palca | 16.749419 | 16.749 |
| udo | 37.130383 | 37.130 |
| podudzie | 37.912468 | 37.912 |
Maks. różnica długości w obu stronach 0.000507 cm, proporcji segmentów 0.000004859, znormalizowanych współrzędnych helperów 0.000000799. Kąt w rzucie XZ z zaokrąglonych punktów L/R 42.481664° / 42.481846°, zgodny z 42.48°. To nie jest pełna orientacja ramienia ani kąt bark–nadgarstek z REF-06. Nie wnioskować o błędach anatomii z samej różnicy długości pomiarów powierzchniowych i helperów.
## Referencje
Wysokości obrysów z zapisanych granic włącznie: 1436,1429,1433,1431,1431 px; zakres 7 px, 7/1436=0.4875%. Wszystkie 11 wartości (1437-y)/1430 zaokrąglono poprawnie do 3 miejsc; max błąd 0.000496503. H_img 1430 to różnica współrzędnych, a 1431 to liczba pikseli włącznie; nie sprzeczność. Oryginałów grafik nie odczytano w tym audycie, nie weryfikowano ręcznych punktów y ani pierwotnego obrysu alfa.
## Decyzja
Rachunki nie uzasadniają zmiany siatki. Model nadal wymaga pomiarów powierzchniowych, dopasowania wizualnego, potwierdzenia położenia stawów oraz testu w Blenderze. Nie zamknięto nowych zadań.
