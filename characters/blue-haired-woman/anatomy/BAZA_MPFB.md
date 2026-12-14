# Procedura przygotowania bazy — 02.03–02.05
2026-12-14 | Instrukcja wykonawcza, jeszcze bez modelu .blend.
## Wejście
REF-01 i REF-06 z manifestu, KONSTRUKCJA.md, ANTROPOMETRIA.csv. MPFB z katalogu rozszerzeń Blender. Najpierw wykonać tools/check_blender.py i zanotować wersje; MPFB wymaga Blender 4.2 LTS lub nowszego według katalogu, ale sprawdzić konkretną wersję.
## Wykonanie
1. W MPFB utworzyć nową dorosłą kobiecą bazę (New Human / From Scratch, nazwy zależne od wersji). Zacząć od neutralnej dorosłej sylwetki; dopasować parametry w Model do referencji. Zmieniać pojedyncze grupy cech i oceniać przód/profil. Wartości suwaków są wagami morfów, nie cm, latami ani percentylami. Nie wpisywać rzekomo uniwersalnych suwaków dla tej kobiety. Zachować roboczą bazę bez zmiany topologii i wersję przed modyfikacją. 
2. Dopasować kolejno wysokość i proporcje głowy, szyi, tułowia, miednicy, długości i objętości kończyn, następnie dłonie i stopy. Nie ustalać twarzy przez domysły o niewidocznych cechach. MPFB ma symetryczne modyfikowanie targetów; zachować możliwość późniejszego wprowadzenia kontrolowanych asymetrii. Dla czytelności dodać neutralny dopasowany strój jako osobny asset (licencję sprawdzić). Ciało mierzyć niezależnie od stroju. 
3. Zachować preset MPFB i .blend; dopasowanie zasobów podrzędnych/riggu po zmianach morfów wymaga refit wg dokumentacji MPFB. Rigify na etapie riggu po akceptacji bazy; nie zastępuje walidacji anatomii.
4. W neutralnej pozie pomiarowej uzupełnić CSV; w osobnej A-pose przygotować kontrolne ujęcia ortograficzne z jednej geometrii (przód, oba profile, tył, półprofile). Wartości kąta A-pose i rozstawu stóp do etapu 03; wcześniejsze 40° pozostaje robocze.
5. Kontrola siatki: policzyć wierzchołki, krawędzie, ściany, trójkąty; sprawdzić niezamierzone duplikaty, normalne, samoprzecięcia, otwarte granice i krawędzie niemanifold w kontekście funkcji siatki (np. zamierzone granice oczu/ust). Nie usuwać automatycznie helper geometry MPFB ani shape keys; zmiana topologii może unieważnić targety i dopasowanie assetów. Weryfikować pętle barków, łokci, kolan, ust i powiek. Kontrola ręczna jest obowiązkowa, liczby nie dowodzą jakości.
6. Zapis: baza .blend, preset, wersje rozszerzeń, pomiary, współrzędne stawów z metodą, obrazy kontrolne, raport różnic i licencja. Nie oznaczać 02.03–02.05 bez modelu i wyników. Jeżeli MPFB nie działa, użyć sprawdzonej gotowej siatki Blender Studio; nie budować przypadkowego generatora.
## Status
Brak uruchomionego Blender/bpy w środowisku roboczym tej sesji (sprawdzono lokalnie). Wersja docelowa i instalacja MPFB/Rigify niepotwierdzone. Nie utworzono ani nie przetestowano .blend. Nie ustalono fizycznego wzrostu. 
## Dokumentacja
- https://extensions.blender.org/add-ons/mpfb/
- https://static.makehumancommunity.org/mpfb/docs/getting_started.html
- https://static.makehumancommunity.org/mpfb/docs/characters/modeling.html
- https://github.com/makehumancommunity/mpfb2/blob/master/docs/ui/new_human/newhuman.md
- https://github.com/makehumancommunity/mpfb2/blob/master/docs/ui/model/model.md
- https://studio.blender.org/training/realistic-human-research/use-of-base-meshes/

## Pierwszy podgląd geometryczny (2026-12-14)
Dostępny [HM08 v0.1](../assets/base_v01/README.md) wykonany bez bpy z oryginalnych danych MakeHuman. To eksport siatki ciała, nie pełna baza MPFB. Dostarcza pierwszej rzeczywistej geometrii i punktów kostek stawowych; dalszy plan MPFB i kryteria odbioru pozostają aktualne.
