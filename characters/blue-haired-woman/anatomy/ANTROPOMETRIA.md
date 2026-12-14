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

## Pierwsza próba pomiaru w Blenderze — 2026-12-14
Status: procedura oparta na dokumentacji, nie wynik pomiaru HM08. Nie zmieniano OBJ ani jego punktów stawowych.

1. Zaimportuj [HM08 v0.1](../assets/base_v01/README.md) do pustej sceny (Wavefront, Forward Y, Up Z, Scale 1; scena: Metric, Unit Scale 1). W widoku Front sprawdź, czy widać twarz, podłoże wypada przy Z=0, a wysokość obrysu niezmienionej siatki wynosi około **1,589787 m**. To kontrola importu względem [odczytu OBJ](../assets/base_v01/AUDYT.md), nie wzrost postaci ani odpowiednik ANSUR *stature*. Zapisz wersję Blendera i ustawienia importu. Jeśli wynik się nie zgadza, popraw import przed skalowaniem lub porównaniem proporcji.
2. Pracuj na kopii pomiarowej. W widokach ortograficznych zaznacz punkty na faktycznej powierzchni ciała (bez stroju), a ich położenie potwierdź także w profilu lub półprofilu. Narzędzie **Measure** z przytrzymanym Ctrl przyciąga końce do krawędzi i wierzchołków; używaj go do kontroli odległości 3D, nie zamiast różnicy współrzędnych przy pomiarze pionowym lub poprzecznym. Najbliższy wierzchołek nie zawsze jest właściwym punktem. Jeżeli nie da się rzetelnie zlokalizować punktu albo odtworzyć pozy, zapisz przyczynę i zostaw wynik pusty. Nie wstawiaj do tej tabeli punktów z JOINTS.csv.
3. Zacznij od czterech miar. Poniżej skrót służący do rozpoznania właściwej procedury; przed wpisem porównawczym sprawdź pełny opis i ilustrację w raporcie:

| Miara (nr ANSUR II) | Co zaznaczyć i jak przygotować pozę | Strony drukowane |
|---|---|---|
| Szerokość kostna barków (8) | Oba wyrostki barkowe (*acromion*), pozycja siedząca wg protokołu. To nie zewnętrzna szerokość mięśni naramiennych. | 59–60 |
| Acromion–radiale (3) | Wyrostek barkowy i boczny punkt orientacyjny głowy kości promieniowej przy łokciu; pozycja stojąca z opuszczonym ramieniem wg protokołu. | 49–50 |
| Radiale–stylion (67) | Punkt przy łokciu i wyrostek rylcowaty kości promieniowej przy nadgarstku; ręka opuszczona, dłoń skierowana do przodu wg protokołu. | 177–178 |
| Długość dłoni (44) | Stylion i koniec środkowego palca; dłoń oparta na stole wg protokołu. | 131–132 |

4. Powtórz oznaczenie każdego punktu niezależnie i porównaj odczyty wg roboczego progu z metodyki. Zapisz wersję bazy, pozę i stronę ciała oraz widok z markerami. Wynik spoza P5–P95 to wskazówka do sprawdzenia punktu, pozy i zamierzonej stylizacji, nie polecenie zmiany geometrii.

Źródła: [Gordon i in., NATICK/TR-15/007, rozdział IV](https://dacowits.defense.gov/LinkClick.aspx?fileticket=EbsKcm6A10U%3D&portalid=48#page=1), [import OBJ w Blenderze 5.0](https://docs.blender.org/manual/en/5.0/files/import_export/obj.html), [Measure, instrukcja Blender 4.5 LTS](https://docs.blender.org/manual/id/4.5/editors/3dview/toolbar/measure.html). Docelowa wersja programu i próba importu nadal do potwierdzenia.
