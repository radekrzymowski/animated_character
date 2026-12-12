# Modelowanie i rigging 3D
## Model bazowy
Wykorzystaj sprawdzony model anatomiczny lub rzeźbę. Najpierw proporcje i sylwetka, potem detale. Retopologia pod deformacje; pętle wokół oczu, ust, barków, łokci, kolan i bioder. UV, materiały i tekstury z uwzględnieniem renderera. Nie wyznaczaj liczby trójkątów bez celu produkcyjnego.
## Rig
Armatura zgodna z anatomią, odrębne kości deformujące i kontrolery. Root, pelvis, spine, neck, head, clavicle, upper/lower limbs, dłonie i palce. Wagi znormalizowane; automatyczne wagi są początkiem, nie odbiorem. IK nóg do kontaktu z ziemią, FK lub IK/FK rąk; kontrola skrętu przedramienia i stabilność pole targets. Korekcyjne shape keys dla trudnych zgięć.
## Ubiór i włosy
Płaszcz to osobny asset: wagi przy barkach i tułowiu, kości pomocnicze lub symulacja do połów, sprawdzanie kolizji z ciałem. Okulary i kolczyki przypięte do głowy lub odpowiednich kontrolerów. Włosy: test zderzeń i ruch wtórny. Mimika: gałki, powieki, żuchwa, blend shapes/FACS zależnie od wymagań.
## Testy
A/T, uniesienie i zgięcie ręki, skręt tułowia, przysiad, krok, zwrot głowy, mruganie i mimika. Kontrola przenikania i objętości. Render ortograficznych widoków z jednego modelu.
Źródła: https://studio.blender.org/training/realistic-human-research/use-of-base-meshes/ ; https://studio.blender.org/tools/pipeline-overview/asset-creation/rigging ; https://studio.blender.org/training/realistic-human-research/what-are-facs/
