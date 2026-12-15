# Animacja 2D i 2.5D w Blenderze
## Metody
Grease Pencil: rysunki i klatki, możliwy rig/deformacja. Cut-out: osobne grafiki z alfą, hierarchia i pivoty. Mesh deformation: kontrolowana deformacja lokalna, nie zastępuje niezależnych części. 2.5D: warstwy przestrzenne, parallax, projekcja obrazu na prostą geometrię. Dla obrotów i zasłoniętych powierzchni potrzebne dodatkowe rysunki lub model 3D.
## Warstwy postaci
Głowa, szyja, tułów, miednica, ramiona/przedramiona/dłonie L/R, uda/podudzia/stopy L/R, włosy przód/tył, oczy/powieki, usta, płaszcz przód/tył i poły. Uzupełnij obszary zasłonięte przez inne części. Każdy plik PNG RGBA bez przypadkowych krawędzi i z marginesem roboczym.
## Rig
root > pelvis > torso > neck > head; torso > upper_arm > forearm > hand; pelvis > thigh > shin > foot. Pivots na stawach, części zachodzą na siebie, kolejność warstw może się zmieniać wraz z pozą. Ustal strony anatomiczne. Użyj rotacji segmentów i ogranicz deformacje do okolic stawów. Dla mrugania przygotuj alternatywne rysunki powiek.
## Próba animacji
Najpierw ruch głowy, osobno zgięcie ręki, następnie krok i przeniesienie ciężaru. Kamera nieruchoma na potrzeby testu, żeby nie maskowała błędów. Porównaj proporcje twarzy i długości segmentów z klatką bazową. Cała grafika nie może falować zamiast ruchu kończyn.
Źródła: https://docs.toonboom.com/help/harmony-24/premium/getting-started/character-building.html ; https://docs.toonboom.com/help/harmony-24/advanced/getting-started/deformation.html

## Ostrzeżenie dotyczące historycznych skryptów — 2026-12-15
Oba skrypty experiments/early-2d usuwają zaznaczone po zaznaczeniu wszystkich obiekty aktywnej sceny; uruchamiać wyłącznie w nowym pliku testowym lub kopii. postac_2d.py ma błędne założenie o wspólnym identyfikatorze Eevee (4.2–4.5: BLENDER_EEVEE_NEXT, nowsze 5.1/5.2: BLENDER_EEVEE) i bezwarunkowo korzysta z ekranu, którego może nie być w background. Nie traktować ich jako skryptów produkcyjnych; [audyt](audyt-2026-12-15.md). Zachowano historyczne pliki bez zmian, nie przetestowano poprawionej implementacji.
