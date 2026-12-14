# Audyt bazy HM08 v0.1 — 2026-12-14
Status: geometria i odtwarzalność zweryfikowane obliczeniowo; anatomia, referencje i rig NIEODEBRANE.
Sprawdzany snapshot: cf34a377af703f717c7ff1bce03cf568e1296bc9; OBJ blob a5212324602be552d144265b9d3fed9e5b1d0c98. Nie uruchomiono Blendera.
## Wynik ponownego odczytu OBJ (nie tylko raportu)
| Kontrola | Wynik |
|---|---:|
| Wierzchołki | 13380 |
| Ściany (quady) | 13378 |
| Krawędzie | 26756 |
| UV | 14517 |
| Spójne składowe według połączeń krawędzi | 1 |
| Nieprawidłowe indeksy, powtórzone wierzchołki w ścianie, powtórzone ściany | 0 / 0 / 0 |
| Identyczne pozycje wierzchołków | 0 |
| Krawędzie graniczne, krawędzie z ponad 2 ścianami, niezgodny zwrot sąsiadujących ścian | 0 / 0 / 0 |
| Ściany oraz trójkąty z pola poniżej 1e-12 m² (triangulacja wachlarzowa) | 0 / 0 |
| Najmniejsze pole ściany w tej metodzie | 1.3014893e-7 m² |
| Wysokość z zapisanego OBJ | 1.589787 m |
| Objętość zorientowana (triangulacja wachlarzowa) | +0.04597396 m³ |
To nie jest pełna walidacja manifold wierzchołków, UV overlap, samoprzecięć czy lokalnych normalnych. Dodatnia objętość i spójność zwrotu są pozytywnymi wskaźnikami, nie dowodem poprawności wszystkich powierzchni. Nie przeliczano masy.
## Odtworzenie ze źródeł
Pobrano ponownie sześć wejściowych plików z MakeHuman; wszystkie blob SHA zgodne z RECIPE.json. Ponownie zastosowano zapisane wagi targetów i transformację osi. Wszystkie indeksy ścian ciała zgodne z oryginałem; maksymalny błąd pojedynczej współrzędnej OBJ 3.34e-7 m, helperów 5.01e-7 m (zaokrąglenie do sześciu miejsc). 125 nazw punktów, 55 par L/R, maksymalna różnica po odbiciu X 1e-6 m. Odcinki SEGMENTS.csv przeliczone z JOINTS.csv: maksymalna różnica 0.000507 cm, zgodna z zaokrągleniem. Nie zweryfikowano pełnej równoważności z generatorem MPFB; to reprodukowalny eksport zadanych morfów, nie gotowy preset.
## Antropometria
Wszystkie 30 trójek P5/P50/P95 z ANTROPOMETRIA.csv odpowiadają wartościom w źródłowej tabeli wtórnej ErgoAssessment (numery 75, D16, 22, 2, 76, 77, 52, 90, 83, 27, 58, 56, 59, 3, 67, 44, 42, 36, 35, 8, 10, 50, 25, 17, 88, 45, 47, 53, D29, D6). Ilorazy median mają maksymalny błąd zaokrąglenia 0.00004884. Nie przeliczano danych jednostkowych ANSUR II. Rozkład badania nie jest kryterium klinicznym. H=158.98 cm jest wysokością obrysu próbnej siatki w jej pozie, nie zatwierdzonym wzrostem w pozie pomiarowej. 
Ramię helper–helper 23.236 cm, przedramię 21.059 cm. Wartości zwracają uwagę względem powierzchniowych median ANSUR 31.1 i 24.0 cm; nie są bezpośrednio porównywalne z powodu różnic definicji, pozy i punktów. Nie wydłużać kończyn automatycznie. Sprawdzić długości powierzchniowe w neutralnej pozie i zestawić z referencją oraz proporcjami reszty modelu. Kolumny modelu ANTROPOMETRIA.csv pozostają otwarte. 
## Punkty szkieletowe — ważne ograniczenie
Dokumentacja MakeHuman potwierdza kostki pomocnicze, ale domyślny rig korzysta również z własnych zestawów indeksów wierzchołków. Sprawdzono makehuman/data/rigs/default.mhskel (blob b02cbecae00143856410d7561adf006d83bf9b3e). W tym rigu np. jaw____head ma indeksy 14590–14597 (helper joint-mouth), a jaw____tail indeks 991, a nie sam joint-jaw. Upperarm01.L____head odpowiada kostce barku, lecz tail jest wyznaczany z innych wierzchołków. Wrist.L____head korzysta z kostki hand; końcówka finger3-3.L używa kostki finger-3-4. Nie utożsamiać 125 helperów (także cele oczu, palce, ground) z 125 kośćmi lub zweryfikowanymi stawami anatomicznymi. JOINTS.csv jest katalogiem punktów, nie gotowym rigiem. Brak osi, wag, hierarchii i ograniczeń.
## Do poprawy przed odbiorem
1. Odtworzyć pełną bazę w MPFB z targetami i helperami; zachować możliwość modyfikacji. Nie próbować przekształcać okrojonego OBJ w pełną bazę MPFB przez zwykły import.
2. Przywrócić osobne gałki oczne i neutralną odzież techniczną; dopasować twarz i sylwetkę do REF-01/REF-06. Oryginałów referencji nie ma w repo; sam opis nie wystarczy do odbioru wizualnego.
3. Zmierzyć rzeczywiste wymiary powierzchniowe, zaznaczyć punkty i sprawdzić oś stawów. 42.48° to jedynie projekcja ramienia w obecnej pozie, nie pełne ustawienie A-pose.
4. Sprawdzić import w Blenderze (Y Forward, Z Up zgodnie z konwencją Blendera), widoki ortograficzne, kolizje/samoprzecięcia, topologię lokalną, UV i deformacje. Nie zatwierdzać etapu 02 na podstawie samych liczb. 
## Źródła
- https://static.makehumancommunity.org/mpfb/docs/assets/basemesh_and_helpers.html
- https://static.makehumancommunity.org/about/concepts/basemesh.html
- https://github.com/makehumancommunity/makehuman/blob/master/makehuman/data/rigs/default.mhskel
- https://github.com/makehumancommunity/makehuman/blob/master/makehuman/shared/skeleton.py
- https://ergoassessment.cam/ansur-2-data-explorer/
- https://docs.blender.org/manual/en/4.2/files/import_export/obj.html
Weryfikacja dokumentacyjna i obliczeniowa. Nie oznaczono dodatkowych zadań jako wykonane (6/45).

## Dodatkowy audyt rachunkowy
[Przeliczenie OBJ, segmentów, referencji i surowych danych ANSUR](../../anatomy/PRZELICZENIA_AUDYT.md). Rachunki zgodne w granicach zaokrągleń; brak zatwierdzenia anatomii.
