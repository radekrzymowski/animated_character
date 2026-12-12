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
