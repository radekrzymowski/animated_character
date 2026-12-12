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
