# Antropometria — 02.02
2026-12-14 | v0.1 | Dane porównawcze przygotowane; model i środki stawów jeszcze niezmierzone.
## Dane rzeczywiste
[ANTROPOMETRIA.csv](ANTROPOMETRIA.csv) zawiera 30 parametrów liniowych kobiet z badania ANSUR II (2012, 1986 kobiet w wojsku USA), wraz z numerem wymiaru wg zestawienia, P5/P50/P95 w cm, definicją i kolumnami na późniejsze pomiary modelu. Dane liczbowe przepisano z tabeli zbiorczej ErgoAssessment, a pochodzenie i liczebność potwierdzono w publikacji armii i katalogu raportu. Nie pobrano surowego CSV respondentek, nie przeliczano percentyli od zera. Identyfikatory są lokalne dla projektu, nie zawsze identyczne z nagłówkami surowego ANSUR. Numery D oznaczają miary pochodne.
### Wybrane punkty odniesienia
| Wymiar | P50 w cm | P50 / P50 wzrostu |
|---|---:|---:|
| Wzrost bez obuwia | 162.6 | 100.0% |
| Wysokość barku | 133.2 | 81.9% |
| Wysokość grzebienia biodrowego | 99.3 | 61.1% |
| Wysokość krocza | 78.0 | 48.0% |
| Wysokość bocznego nadkłykcia uda | 46.5 | 28.6% |
| Długość ramienia powierzchniowa | 31.1 | 19.1% |
| Długość przedramienia powierzchniowa | 24.0 | 14.8% |
| Długość dłoni | 18.0 | 11.1% |
| Długość stopy | 24.6 | 15.1% |
| Szerokość kostna barków | 36.5 | 22.4% |
## Interpretacja i granice
P50 jest medianą pojedynczego wymiaru (wzrost 162,6 cm), a iloraz median NIE jest medianą indywidualnych proporcji. Nie składać ciała z niezależnych percentyli (zwłaszcza P5 w obwodzie i P95 w długości), gdyż wymiary są skorelowane. P5–P95 nie jest medycznym zakresem normalności ani tolerancją projektu. Próbka wojskowa nie reprezentuje wszystkich kobiet ani konkretnej narodowości. Wzrost 162,6 cm nie jest wzrostem naszej bohaterki. Preferować spójny model bazowy i proporcje wynikające z jego pomiaru; statystyki służą do wykrywania podejrzanych rozbieżności, a nie do wymuszania przeciętności. Dla stylizacji anime dopuszczalne odstępstwa mają być zapisane i ocenione wizualnie.
## Metoda pomiaru
1. Zapisać model w neutralnej pozie pomiarowej, bez obuwia, włosów i kostiumu. A-pose utrzymywać jako osobną, powtarzalną pozę; miary z różnych pozycji nie są bezpośrednio porównywalne.
2. Ustalić H, jednostki i układ projektu wg KONSTRUKCJA.md. Zaznaczyć punkty odniesienia na modelu. Wymiary pionowe = różnice Z, szerokości = wymiar poprzeczny, głębokości = przód–tył, długości = odległości zgodnie z definicją danej miary. W przypadku miar wykonanych w określonej pozie ANSUR nie wpisywać danych z innej pozy jako porównywalnych; odtworzyć pozycję lub oznaczyć N/A.
3. Dla każdego wiersza uzupełnić model_cm, model_div_H (model_cm/H_cm), status MEASURED lub NOT_COMPARABLE. Zapisać wersję modelu i pozycję. Gdy punkt nie jest dostępny, pozostawić brak, a nie zero. Roboczy próg powtarzalności dwóch pomiarów cyfrowych: 0,002 H (0,2% H) dla tego samego punktu i pozy; to propozycja kontroli procesu, nie norma biologiczna. Rozbieżności sylwetki z referencją oceniać oddzielnie, nie na podstawie rozmiarów obrysu odzieży.
4. Punkty wewnętrzne z modelu/riggu: shoulder, elbow, wrist, hip, knee, ankle, jaw, neck, spine, palce. Zapisać XYZ, orientację osi z opisem i metodą, długości odcinków oraz związek z powierzchnią. Osie i centra nie wynikają bezpośrednio z tabeli ANSUR. Współrzędne dopiero po dopasowaniu modelu.
5. Porównanie z REF-06 wyłącznie po rozdzieleniu różnic odzieży, włosów, obuwia i pozy. H_img z WZORZEC.md nie jest H anatomicznym.
## Źródła (odczyt 2026-12-14)
- Gordon i in., 2012 Anthropometric Survey of U.S. Army Personnel: Methods and Summary Statistics, NATICK/TR-15/007, [katalog NTIS ADA611869](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/ADA611869.xhtml).
- [U.S. Army, publikacja surowych danych i liczebność](https://www.army.mil/article-amp/188601/for_good_measure_natick_releases_raw_data_from_army_wide_anthropometric_survey)
- [Penn State Open Design Lab, zbiór i podręcznik pomiarowy](https://www.openlab.psu.edu/datasets/ansur2/)
- [ErgoAssessment, tabela percentyli wszystkich miar](https://ergoassessment.cam/ansur-2-data-explorer/) — wtórne zestawienie, bez niezależnego ponownego obliczenia.

## Niezależne przeliczenie danych jednostkowych — 2026-12-14
Później uzyskano kopię publicznego CSV kobiet i obliczono wszystkie 30 miar oraz percentyle indywidualnych proporcji. [Wyniki](ANSUR_PRZELICZENIE.csv), [metoda, różnice i źródła](PRZELICZENIA_AUDYT.md). Poprzednia tabela zachowana jako zestawienie wtórne; nie mieszać ilorazów median z medianami indywidualnych ilorazów.
