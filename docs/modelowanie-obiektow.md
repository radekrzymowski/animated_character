# Modelowanie obiektów i scenografii — metody i dobór narzędzi
2026-12-14 | Research dokumentacyjny, nie benchmark. Blender 4.5 LTS jako punkt odniesienia; wersja docelowa nieustalona.

## Dobieraj metodę do obiektu, nie do narzędzia
| Metoda | Zastosowanie | Ograniczenia / odbiór |
|---|---|---|
| Gotowy asset + adaptacja | Meble, lampy, rośliny, rekwizyty tła | Licencja, skala, styl, materiały, pivoty; sprawdzić w docelowym kadrze |
| Modelowanie polygonalne + modyfikatory | Okna, meble, pojazdy, elektronika | Mirror, Array, Bevel, Boolean; zachować parametry edytowalne, sprawdzić normalne i cieniowanie |
| Subdivision Surface | Zaokrąglone rekwizyty, stylizowane elementy | Siatka kontrolna i krawędzie podtrzymujące; sprawdzić obrys przy poziomie renderu |
| Sculpt + retopologia | Organiczne kształty, twarz, dłonie, skały | Rzeźba jako źródło formy; Voxel Remesh nie jest topologią do animacji; QuadriFlow wymaga kontroli pętli i zachowania danych |
| Krzywe | Przewody, poręcze, profile, pasma | Edytowalna ścieżka i przekrój, dopiero później konwersja jeśli potrzebna |
| Geometry Nodes / instancje | Powtarzalne okna, drzewa, wyposażenie, fragmenty miasta | Udostępnić parametry i seed; Realize Instances tylko gdy konieczne, bo zamienia instancje na geometrię |
| Rekonstrukcja / AI image-to-3D | Punkt startowy rekwizytu o skomplikowanym kształcie | Nie gwarantuje prawidłowych zakrytych powierzchni, topologii, wymiarów, UV ani riggu; sprawdzić prawa i wymagania GPU |

Źródła: [Remeshing](https://docs.blender.org/manual/en/4.5/modeling/meshes/retopology.html), [Instances](https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/instances.html), [Instance on Points](https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/instances/instance_on_points.html), [Realize Instances](https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/instances/realize_instances.html).
## Rozszerzenia i zasoby — sprawdzić przed pisaniem własnych generatorów
| Narzędzie | Cel | Uwagi |
|---|---|---|
| [Bool Tool](https://extensions.blender.org/add-ons/bool-tool/) | Wycinanie i łączenie brył hard-surface | Sprawdzić wynik Boolean i cieniowanie |
| [LoopTools](https://extensions.blender.org/add-ons/looptools/) | Wyrównywanie i porządkowanie pętli | Weryfikacja obrysu po operacji |
| [F2](https://extensions.blender.org/add-ons/f2/) | Szybsze ręczne tworzenie ścian | Pomoc przy retopologii |
| [Poly Haven](https://polyhaven.com/en/license) | HDRI, tekstury, modele | Assety CC0; warunki serwisu odrębne |
| [ambientCG](https://docs.ambientcg.com/license/) | Materiały PBR i inne assety | Assety CC0 |
| [Blender Studio — Character Library](https://studio.blender.org/characters/) | Gotowe riggi z filmów, nauka budowy | Każdy plik sprawdzić pod kątem licencji i wymagań; nie wszystkie zasoby muszą być bezpłatnie dostępne |
| [TRELLIS](https://github.com/microsoft/TRELLIS) | Generacja 3D z obrazu, kandydat R&D | Repo deklaruje MIT; sprawdzić osobno wagi i zależności, wymagania sprzętowe. Nie testowano; nie uznawać wygenerowanego człowieka za rig-ready |

## Przykład zastosowania w filmie — propozycja, nie zmiana designu
Apartament i miasto: gotowe materiały i wyposażenie w tle; okna, ramy, meble i fasada jako moduły. Instancje powtarzanych elementów, a nie osobne kopie siatek. Indywidualnie dopracować rekwizyty dotykane przez bohaterkę, elementy w zbliżeniu i obiekty definiujące wygląd sceny. Najpierw szare bryły i kamera, potem detale potrzebne w kadrze.
## Odbiór assetu
Zapisać źródło/licencję, wersję, skalę i jednostki, osie, origin, zależności, podgląd, liczbę wierzchołków/ścian bazowych i geometrii po modyfikatorach (jeśli istotne). Ocenić sylwetkę, UV, brak brakujących tekstur i błędów cieniowania. Nie wymuszać jednej liczby trójkątów na wszystkie obiekty. Test w zbliżeniu oraz docelowej odległości kamery. Dla obiektu animowanego dodatkowo test pivotów, deformacji i kolizji.
