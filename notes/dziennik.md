# Dziennik projektu
## 2026-12-12/13 – doświadczenia
- Test 2D piłki i postaci wektorowej: skrypty przygotowane, brak udokumentowanego testu renderu.
- Próba 30 s ze zdjęcia: deformacja teksturowanej siatki dała nienaturalne rozciąganie głowy zamiast ruchu postaci. Metoda odrzucona dla tego celu.
- Błędy API: enum BLENDER_EEVEE_NEXT nieobsługiwany w środowisku użytkownika; FFMPEG nie był w enumie file_format w aktualnym kontekście. Zaproponowano dobór silnika i konfigurację media_type VIDEO, fallback PNG. Brak potwierdzonego testu wykonania poprawionej wersji; dokładna wersja Blendera nieustalona.
- Wyodrębniono kobietę, wygenerowano neutralny przód, profile, tył, A-pose i arkusz referencyjny. Brak pełnej zgodności geometrycznej; nie traktować ich jako precyzyjnego zestawu ortograficznego.
- Użytkownik wymaga rzetelnej weryfikacji i ujawnienia istotnych wymagań przed realizacją. Krótkie odpowiedzi; pełna dokumentacja w repo. Nie łączyć z innymi projektami.
## 2026-12-13 – inicjalizacja repo
Utworzono bazę wiedzy, rejestr źródeł, checklisty, brief i indeks. Materiały binarne z rozmowy nie zostały jeszcze przesłane. Repo publiczne; uwzględnić licencje i prywatność.

## 2026-12-13 – realizacja etapu 01
Odzyskano 9 grafik referencyjnych, GIF, 2 skrypty i 2 ZIP scen; archiwum i zagnieżdżone ZIP przeszły CRC. Zapisano rejestr SHA-256 w reference/MANIFEST.md. Binaria nieprzesłane. Wybrano REF-01 jako wzorzec twarzy i REF-06 jako wzorzec sylwetki. Porównano rozmiary obrysu i oszacowano proporcje widocznych punktów, bez zgadywania położenia zasłoniętych stawów. Wybrano roboczo MPFB + Rigify oraz alternatywną bazę Blender Studio. Dokumentacja producentów sprawdzona; docelowa wersja Blendera i test narzędzi niepotwierdzone. Etap 01: 5/7.

## 2026-12-14 — research anatomii, antropometrii i deformacji
Sprawdzono dotychczasowe dokumenty i wyniki wyszukiwania źródeł OpenStax, ANSUR II, Blender Studio i Blender Manual. Rozwinięto konstrukcję anatomiczną, rozróżnienie landmarków od pivotów, metodę przyszłej analizy antropometrycznej oraz arkusz parametrów postaci (bez wymyślania wartości). Dodano procedurę porównania deformacji i dwa gotowe rozszerzenia do rozważenia. Część stron była dostępna tylko przez wyniki wyszukiwania; nie analizowano pełnego CSV ani nie testowano programu. Nie zmieniono stylu, techniki filmu, wersji Blendera, modelu ani statusów odbioru. Następnie: pozyskać bazę i wersję programu, zmierzyć parametry, przetestować ortograficzne widoki i ruch. 
