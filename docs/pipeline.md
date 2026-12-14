# Proces produkcji postaci
Każdy etap ma wejście, wynik i warunek akceptacji. Wybór 2D lub 3D pozostaje otwarty.
| Etap | Wynik | Warunek przejścia |
|---|---|---|
| Brief | styl, wymagane akcje, ujęcia | uzgodnione cechy i zakres |
| Referencje | anatomia, ubiór, proporcje | źródła i prawa do użycia |
| Sylwetka | konstrukcja bez zakrywania stawów | spójne proporcje |
| Model sheet | widoki, mimika, paleta | kontrola wg turnaround.md |
| Asset | warstwy 2D lub model 3D | poprawne części i skala |
| Rig | hierarchia, pivoty, wagi | test pojedynczych stawów |
| Test ruchu | krótki klip 3–6 s | widoczny ruch kończyn, brak nienaturalnych deformacji |
| Produkcja | animacja sceny | akceptacja klipu testowego |
| Render | klatki, montaż, eksport | zweryfikowany plik, liczba klatek i FPS |
## Przed generacją
Sprawdź istniejące narzędzia i zgodność z wersją Blendera. Zapisz wersje, zależności, licencje oraz decyzję o wyborze metody. Nie obiecuj pełnego obrotu z jednej płaskiej grafiki.
## Archiwizacja
characters/<id>/reference, assets, rig, animation, renders; experiments/<id>/ z opisem wejścia i wyniku. Każdy eksperyment: cel, wersja, metoda, kryterium, wynik, ograniczenie, następny krok. Nie duplikować ciężkich danych bez potrzeby.

## Uproszczony pipeline wielokrotnego użytku — 2026-12-14
Inspiracja: [Blender Studio Pipeline](https://studio.blender.org/tools/pipeline-overview/introduction). Nie wdrażać pełnej infrastruktury studia w małym projekcie bez potrzeby.
- Rozdzielić pliki master assetów (postać, scenografia, rekwizyt, biblioteka materiałów, ruch) od plików ujęć. Propozycja struktury: assets/characters, assets/props, assets/environments, assets/materials, assets/motion, shots/SQ010/SH010, renders/SQ010/SH010, edit. To konwencja, nie istniejące foldery ani migracja repo.
- Asset Browser i katalogi: oznaczyć dopracowane kolekcje, materiały, grupy węzłów i pozy; używać spójnych nazw i miniatur. Link zachowuje zależność od pliku źródłowego; Append tworzy lokalne dane. Library Overrides pozwalają na lokalną animację linkowanego riggu; przed zmianą hierarchii master sprawdzić resync na kopii ujęcia. Nie aktualizować zaakceptowanych ujęć na ślepo. Ścieżki względne i spójna wersja Blender. [Link & Append](https://docs.blender.org/manual/en/4.5/files/linked_libraries/link_append.html), [Library Overrides](https://docs.blender.org/manual/nb/4.5/files/linked_libraries/library_overrides.html), [File Paths](https://docs.blender.org/manual/en/4.5/editors/preferences/file_paths.html).
- Przed detalami: storyboard → animatic → layout z prostymi bryłami → akceptacja kadru i czasu → właściwa produkcja assetów → blocking → animacja → symulacje → światło/render → montaż. Jedno ujęcie testowe zamiast całego filmu.
- Automatyzować najpierw to, co powtarzalne: nazewnictwo, importy, raporty walidacji, generowanie ortograficznych widoków, eksport podglądów i render klatek. Używać gotowych funkcji, później skryptów bpy. Wersja, parametry, log błędów i wynik kontroli; żadnego nadpisywania mastera przez niezaufany skrypt.
- Przykład polecenia (po zapisaniu sceny, ścieżki przykładowe): blender -b shot.blend -o //renders/frame_ -F PNG -f 1. Dla zakresu klatek użyć -s START -e END -a zamiast -f. Argumenty wykonywane w kolejności; polecenie renderu ostatnie. Dla skryptów testowych: blender -b shot.blend --python-exit-code 1 --python tools/check_blender.py (ścieżka musi istnieć). [CLI 4.5](https://docs.blender.org/manual/ar/4.5/advanced/command_line/arguments.html). Przykłady nie były uruchomione.
- [Asset Pipeline](https://studio.blender.org/tools/addons/asset_pipeline) i [Blender Kitsu](https://studio.blender.org/tools/addons/blender_kitsu) z Shot Builderem: gotowe rozwiązania dla wersjonowania assetów i zarządzania ujęciami. Kitsu wymaga serwera; na początku wystarczy prosty indeks ujęć i ręczne Link/Override. Rozważyć dopiero przy wielu ujęciach lub osobach.
## Priorytety wdrożenia (propozycja)
P0: potwierdzenie wersji Blendera, baza MPFB/Rigify, jeden asset master, ujęcie testowe. P1: Asset Browser, biblioteka materiałów i póz, gotowe rekwizyty CC0, porównanie renderów. P2: retarget/mocap, Geometry Nodes do wielokrotnych modułów, automatyzacja podglądów. P3: infrastruktura produkcyjna i generatory AI wyłącznie po uzasadnieniu.
Miary efektywności: czas utworzenia i poprawy assetu, czas ponownego użycia, czas klatki i cleanup, błędy oraz jakość w kadrze. Najpierw zmierzyć baseline, potem porównać alternatywę.
