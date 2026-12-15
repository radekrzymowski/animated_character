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

## 2026-12-14 — etap 02, konstrukcja i antropometria
Opracowano konstrukcję anatomiczną i zasady umieszczania stawów na podstawie OpenStax; zapisano 30 miar ANSUR II z percentylami oraz ich relacjami do mediany wzrostu (wyłącznie porównawczo), pustymi polami pomiarowymi i metodyką. Dodano procedurę MPFB i kryteria odbioru. Lokalnie nie znaleziono blender ani bpy; wersja docelowa nadal nieznana. Nie utworzono modelu, nie wyznaczono faktycznych współrzędnych stawów. 02.01 wykonano jako projekt techniczny; 02.02 otwarte do pomiaru bazy. Etap 02: 1/5; łącznie 6/45. Nie zmieniono ustalonego designu.

Scalono dokumentację z równoległym commitem 0f4d154 bez nadpisywania jego zmian dotyczących deformacji, parametrów i źródeł.

## 2026-12-14 — rozszerzenie researchu na cały proces produkcji
Dodano trzy dokumenty: dobór metody modelowania i gotowych zasobów, materiały/render i animacja 3D. Rozszerzono pipeline o Asset Browser, Link/Override, biblioteki wielokrotnego użytku, podział na ujęcia, automatyzację i priorytety. Zweryfikowano dokumentacyjnie kandydatów do wtyczek, mocap i narzędzi Blender Studio oraz źródła CC0. Nie instalowano, nie wykonano renderu ani benchmarku; nie zmieniono statusów odbioru postaci. Decyzje o strukturze, stylu i wdrożeniu pozostają propozycjami.

## 2026-12-14 — pierwszy model HM08 v0.1
Pozyskano CC0 HM08 i źródłowe morfy MakeHuman. Zastosowano mieszankę neutralnych morfów dorosłej kobiety i roboczą redukcję masy; przygotowano rzeczywisty OBJ (13380 wierzchołków, 13378 ścian) oraz 125 kostek stawowych, pomiary odcinków i raport. Nie uruchomiono Blendera; brak dopasowania wizualnego i stroju, nie zamknięto 02.02/02.03. Szczegóły: [baza](../characters/blue-haired-woman/assets/base_v01/README.md).

## 2026-12-14 — audyt HM08 v0.1
Ponownie odtworzono morfy i pozycje helperów ze źródeł, zweryfikowano OBJ, odcinki i wartości ANSUR z tabelą wtórną. Sprawdzono definicję domyślnego riggu MakeHuman; jego pozycje kości nie są zawsze tożsame z pojedynczymi helperami. [Raport](../characters/blue-haired-woman/assets/base_v01/AUDYT.md). Bez odbioru anatomii, testu Blender i zmiany modelu. Status 6/45.

## 2026-12-14 — szeroki research artykułów i tutoriali
Zapisano 233 unikalnych adresów po selekcji wyników wyszukiwania, w tym 4 dodatkowo otwarte teksty źródłowe. To strony, nie odrębne domeny. Nie przeczytano całych 233 materiałów; część to opisy kursów, poradniki z wideo i źródła wtórne. Opracowano wnioski dla modelowania, retopologii, mimiki, odzieży, włosów, scenografii, stylu anime, AI, automatyzacji i plan prób. Wykryto ograniczenie terytorialne licencji Hunyuan3D-2.1. Nie zmieniano assetów ani statusów odbioru.

## 2026-12-14 — audyt rachunkowy
Przeliczono ponownie OBJ, segmenty i zapisane proporcje referencji. Z publicznej kopii 1986 rekordów ANSUR II wyznaczono percentyle 30 miar i indywidualnych ilorazów do wzrostu; uwzględniono odmienną jednostkę rozstawu źrenic. [Raport](../characters/blue-haired-woman/anatomy/PRZELICZENIA_AUDYT.md). Bez zmiany geometrii i odbioru zadań.

## 2026-12-15 — audyt materiałów i spójności
[Raport](../docs/audyt-2026-12-15.md). Ponowny odczyt OBJ: brak niemanifold wierzchołków, zerowych pól i zdegenerowanych UV; dwa symetryczne wydłużone trójkąty w podziale kontrolnym. CSV: zgodność zaokrągleń i statusów. 89 odnośników wewnętrznych prowadzi do istniejących ścieżek. Katalog 233 URL, tylko 4 historyczne T; wyrywkowa weryfikacja dokumentacji, nie pełne sprawdzenie wszystkich stron. Wykryto niezgodność enumu Eevee, ryzyko usuwania sceny, zależność GUI, pominięcie 24 GB VRAM TRELLIS.2. Skorygowano stan planu/specyfikacji, ostrzeżenia i wnioski. Nie zmieniano modelu ani historycznych skryptów, nie testowano Blendera. 6/45.
