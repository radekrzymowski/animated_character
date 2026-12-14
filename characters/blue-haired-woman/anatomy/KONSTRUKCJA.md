# Konstrukcja anatomiczna — 02.01
2026-12-14 | Projekt techniczny v0.1 | Opracowanie konstrukcji, nie gotowa siatka ani diagnoza medyczna.
## Zasada
Jedna siatka bazowa MPFB (alternatywa Blender Studio Human Base Meshes). Odtworzyć dorosłą smukłą kobietę zgodną z REF-01 (twarz) i REF-06 (charakter sylwetki). Nie zamieniać modelu w zbiór kul/cylindrów; nie kopiować konturów płaszcza na ciało. Najpierw bryły kostne i układ stawów, potem mięśnie i tkanka podskórna, w końcu stylizacja i odzież.
## Konstrukcja w trzech wymiarach
| Region | Konstrukcja | Kontrola przed odbiorem |
|---|---|---|
| Czaszka | Zachować objętość mózgoczaszki i potylicy, oddzielić twarz i ruchomą żuchwę. Oczodoły, kości jarzmowe, łuk żuchwy; gałki w oczodołach. | Profil: potylica nie jest płaska; żuchwa ma miejsce na obrót i translację. Oczy w osi, wielkość i rysy dopasowane do REF-01, bez automatycznego powiększania głowy. |
| Szyja | Podstawa czaszki połączona z odcinkiem szyjnym; mięśnie mostkowo-obojczykowo-sutkowe i czworoboczne budują przejście do barków. | Nie osadzać szyi na samej linii brody; w profilu zachować przejście do klatki. |
| Kręgosłup | 7 kręgów szyjnych, 12 piersiowych, 5 lędźwiowych, kość krzyżowa i guziczna. Naturalne krzywizny strzałkowe: lordoza szyjna i lędźwiowa, kifoza piersiowa i krzyżowa. | Nie zastępować ich prostym pionowym prętem. Neutralna pozycja nie oznacza zerowego pochylenia wszystkich segmentów. Rig może agregować kręgi. |
| Klatka piersiowa | 12 par żeber z mostkiem i połączeniami z kręgosłupem. Przekroje zmieniają się z wysokością; żebra i mostek są bazą pod tkanki piersi i mięśnie. | Kontrola przód/tył/profil; porównać szerokość i głębokość; nie traktować zewnętrznej głębokości piersi jako wymiaru klatki kostnej. |
| Obręcz barkowa | Obojczyki i łopatki, z których wynikają położenie panewki barku i obrys barku. Naramienny i mięśnie klatki oraz grzbietu płynnie łączą ramię z tułowiem. | Acromion nie jest środkiem głowy kości ramiennej. Unoszenie ramienia wymaga później koordynacji łopatki i obojczyka. |
| Miednica | Dwie kości miedniczne, kość krzyżowa i guziczna; panewki biodrowe po bokach; grzebienie biodrowe, ASIS, PSIS, spojenie łonowe. Kształt i głębokość zależą od indywidualnej budowy. | Osadzić głowy kości udowych w panewkach; nie umieszczać bioder w pasie spodni ani na zewnętrznym obrysie pośladków. Neutralna miednica i stabilna podstawa. |
| Kończyny górne | Kość ramienna, promieniowa i łokciowa, nadgarstek, śródręcze i paliczki. Przedramię ma dwie kości i mechanizm pronacji/supinacji. | Sprawdzić długości segmentów i zbieżność osi łokcia. Kciuk przeciwstawny, nie równoległy do pozostałych palców. |
| Kończyny dolne | Głowa i szyjka kości udowej, trzon, kolano z rzepką, piszczel/strzałka, stęp/śródstopie/palce. | W widoku przednim kość udowa może kierować się dośrodkowo; kolano i stopa zgodne z osią kończyny, bez wymuszania identycznych kątów u wszystkich ludzi. Pięta, łuk stopy i przodostopie budują podporę. |
## Układ projektu (propozycja techniczna)
Blender: Z w górę, postać zwrócona w kierunku -Y, X dodatnie po anatomicznej lewej stronie postaci (w tym układzie lewa widoczna po prawej z przodu kamery). Z=0 pod bosymi stopami. X=0 płaszczyzna pośrodkowa. H = rzeczywista wysokość od podłoża do vertex głowy bez włosów i butów, nie H_img. Metry w Blenderze; do porównań z danymi w cm mnożyć jednostki świata przez skalę jednostek i 100. Wzrost fizyczny niezatwierdzony; pracować na relacjach do H, zachować skalę oryginalnej bazy do czasu pomiaru.
## Osie stawów – instrukcja dla przyszłego riggu
| Staw | Lokalizacja osi/centrum | Wymaganie |
|---|---|---|
| Głowa/szyja | okolica kłykci potylicznych i C1/C2 | rozdzielić obrót głowy od zgięcia szyi |
| Żuchwa | para stawów skroniowo-żuchwowych przed uszami | obrót i przesunięcie żuchwy |
| Bark | głowa kości ramiennej w panewce łopatki | 3 osie, dodatkowy ruch obręczy |
| Łokieć | okolica bloczka/główki kości ramiennej; oś przez okolice nadkłykci | zgięcie/wyprost; skręt przedramienia osobno |
| Nadgarstek | kompleks stawowy przy dalszym końcu przedramienia | zgięcie, wyprost i odchylenia |
| Biodro | środek głowy kości udowej, wewnątrz panewki | 3 osie; nie przy krętarzu |
| Kolano | okolica kłykci udowych względem plateau piszczeli | głównie zgięcie; oś funkcjonalna zmienia się z ruchem |
| Skokowy | okolica bloczka kości skokowej między kostkami | osobna kontrola stopy; kostka boczna nie jest środkiem |
| Palce | okolice głów kości śródręcza/śródstopia i stawów międzypaliczkowych | dopasować do realnej długości paliczków |
Powyższe wskazówki nie są współrzędnymi punktów naszej postaci. Wyznaczyć współrzędne XYZ i długości head→tail po uzyskaniu rzeczywistej bazy i jej dopasowaniu; zapisać osobno znaczniki powierzchniowe i wewnętrzne centra. Sprawdzić obie strony. Nie obliczać środka stawu wyłącznie z wysokości punktu zewnętrznego.
## Podstawa źródłowa
OpenStax Anatomy & Physiology 2e, sekcje 7.1–7.4, 8.1–8.4, 9.5 (linki w docs/anatomia.md i [ANTROPOMETRIA.md](ANTROPOMETRIA.md)). Zasady produkcyjne: MPFB i Blender Studio z poprzedniej analizy. Przypisanie układu współrzędnych jest decyzją projektową, nie standardem anatomicznym.
