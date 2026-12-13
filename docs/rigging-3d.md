# Modelowanie i rigging 3D
## Model bazowy
Wykorzystaj sprawdzony model anatomiczny lub rzeźbę. Najpierw proporcje i sylwetka, potem detale. Retopologia pod deformacje; pętle wokół oczu, ust, barków, łokci, kolan i bioder. UV, materiały i tekstury z uwzględnieniem renderera. Nie wyznaczaj liczby trójkątów bez celu produkcyjnego.
## Rig
Armatura zgodna z anatomią, odrębne kości deformujące i kontrolery. Root, pelvis, spine, neck, head, clavicle, upper/lower limbs, dłonie i palce. Wagi znormalizowane; automatyczne wagi są początkiem, nie odbiorem. IK nóg do kontaktu z ziemią, FK lub IK/FK rąk; kontrola skrętu przedramienia i stabilność pole targets. Korekcyjne shape keys dla trudnych zgięć.
## Ubiór i włosy
Płaszcz to osobny asset: wagi przy barkach i tułowiu, kości pomocnicze lub symulacja do połów, sprawdzanie kolizji z ciałem. Okulary i kolczyki przypięte do głowy lub odpowiednich kontrolerów. Włosy: test zderzeń i ruch wtórny. Mimika: gałki, powieki, żuchwa, blend shapes/FACS zależnie od wymagań.
### Płaszcz: symulacja na uproszczonej siatce (Cloth + Surface Deform)
Przegląd: 2026-12-13. **Status: zweryfikowane w dokumentacji; bez próby na postaci w Blenderze.**

- **Mała siatka liczy ruch, szczegółowa go przejmuje.** Dodaj Cloth do uproszczonej siatki płaszcza (proxy), a Surface Deform do siatki renderowanej. Wskaż proxy jako Target i wykonaj Bind, gdy obie siatki mają zbliżony kształt i są ustawione w tej samej pozie. Sprawdź topologię proxy: zduplikowane wierzchołki, wklęsłe ściany i krawędzie należące do więcej niż dwóch ścian mogą zablokować wiązanie. [Surface Deform, dokumentacja Blender 5.0](https://docs.blender.org/manual/pt/5.0/modeling/modifiers/deform/surface_deform.html).
- **Góra trzyma się ciała, poły są swobodne.** Jeżeli proxy ma Armature, umieść go przed Cloth i użyj Pin Group do wskazania punktów mocowania, np. przy barkach. Nie włączaj Dynamic Mesh tylko po to, żeby działało mocowanie: ta opcja przelicza kształt spoczynkowy w każdej klatce i wyklucza się z Rest Shape Key. [Cloth: Shape, Blender 5.0](https://docs.blender.org/manual/en/5.0/physics/cloth/settings/shape.html).
- **Kolizje sprawdzaj osobno.** Włącz Collision na obiektach kolidujących; Collision Collection pozwala ograniczyć ich zbiór. Self-Collisions zwiększa koszt i warto ocenić osobno przy nakładaniu się połów. Po edycji symulowanej siatki wyczyść cache przed kolejną próbą. [Collisions](https://docs.blender.org/manual/en/5.0/physics/cloth/settings/collisions.html) · [Cache](https://docs.blender.org/manual/en/5.0/physics/cloth/settings/cache.html).

**Proponowana próba, jeżeli projekt pójdzie w 3D:** na kopii sceny z docelową wersją Blendera porównaj na tej samej krótkiej animacji płaszcz przenoszony samą armaturą i płaszcz na proxy Cloth. Wystarczą krok i zwrot tułowia. Zapisz wersję programu, liczbę wierzchołków proxy, czas bake oraz widoczne przenikanie przy rękawach, biodrach i między połami. Wynik ma pomóc wybrać metodę, nie przesądzać o kostiumie.

### Alternatywa: jeden lekki model z modyfikatorami
2026-12-13 — dokumentacja, bez benchmarku. Low-poly mesh może być właściwym modelem produkcyjnym, a nie osobnym proxy. Dla płaszcza można wypróbować kolejność Armature (jeśli potrzebna) → Cloth → Subdivision Surface → Solidify (jeśli potrzebna grubość). Materiał z normal/bump map zapewnia drobne detale bez dodatkowej geometrii; nie zastępuje jednak obrysu ani dużych fałd. Subdivision zwiększa geometrię na etapie ewaluacji/renderu, nie liczbę wierzchołków bazowej siatki. Siatka symulacji musi być wystarczająco gęsta i regularna, aby odtworzyć potrzebne fałdy i kolizje. Osobny proxy + Surface Deform stosować, gdy model renderowany wymaga niezależnej, szczegółowej geometrii. Porównać obie metody na tym samym ruchu, nie zakładać wyniku wydajności.
Źródła: https://docs.blender.org/manual/en/4.5/modeling/modifiers/physics/cloth.html ; https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/subdivision_surface.html ; https://docs.blender.org/manual/en/latest/render/materials/components/displacement.html

## Testy
A/T, uniesienie i zgięcie ręki, skręt tułowia, przysiad, krok, zwrot głowy, mruganie i mimika. Kontrola przenikania i objętości. Render ortograficznych widoków z jednego modelu.
Źródła: https://studio.blender.org/training/realistic-human-research/use-of-base-meshes/ ; https://studio.blender.org/tools/pipeline-overview/asset-creation/rigging ; https://studio.blender.org/training/realistic-human-research/what-are-facs/
