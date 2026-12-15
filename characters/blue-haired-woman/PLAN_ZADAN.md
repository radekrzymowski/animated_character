# Plan zadań — postać kobiety
Wersja 1.4 | 2026-12-15
Cel: spójna, edytowalna i animowalna postać w Blenderze, zgodna z dotychczasową koncepcją.
Statusy: [x] wykonane i udokumentowane; [ ] do wykonania (także rozpoczęte, lecz jeszcze nieodebrane). Aktualizować po każdym zadaniu. Nie oznaczać jako wykonane bez wyniku.
## 01. Specyfikacja i materiały
- [x] 01.01 Odczytać repo i dotychczasowe ustalenia.
- [x] 01.02 Zapisać specyfikację roboczą (SPECYFIKACJA.md).
- [x] 01.03 Utworzyć niniejszą listę zadań.
- [ ] 01.04 Zebrać oryginalne grafiki i skrypty; zachować niezmienione pliki z identyfikatorami, wersjami i źródłami; wskazać braki.
- [x] 01.05 Wybrać wzorzec twarzy, fryzury, sylwetki i kostiumu; oznaczyć rozbieżności wcześniejszych widoków.
- [x] 01.06 Ustalić proporcje względne, ewentualnie wzrost i zakres ruchów; nie wymyślać zatwierdzonych wymiarów.
- [ ] 01.07 Sprawdzić dostępne modele bazowe, wtyczki i narzędzia; zweryfikować licencje, wersję Blendera, metodę i możliwość uzyskania spójnych widoków.
**Odbiór:** jednoznaczny wzorzec, rejestr źródeł i decyzja o metodzie tworzenia bazy.
Wyniki 01.04–01.06: [manifest materiałów](reference/MANIFEST.md), [wzorzec i proporcje](reference/WZORZEC.md). 01.04: zebrano i sprawdzono oryginalne materiały w ZIP; brak przesłania samych binariów do repo. 01.05–01.06 wykonane na poziomie wymagań roboczych: wzrost bezwzględny opcjonalny i niezatwierdzony, punkty zasłonięte do etapu 02. 01.07: [weryfikacja narzędzi](../../docs/narzedzia-bazy-postaci.md) zakończona dokumentacyjnie, brakuje wersji docelowej i testu w Blenderze.
## 02. Anatomia i baza postaci
- [x] 02.01 Opracować konstrukcję czaszki, szyi, klatki piersiowej, kręgosłupa i miednicy.
- [ ] 02.02 Wyznaczyć proporcje ramion, przedramion, dłoni, ud, podudzi i stóp oraz punkty stawowe.
- [ ] 02.03 Przygotować bazę w neutralnej dopasowanej odzieży technicznej, bez płaszcza i akcesoriów; anatomia czytelna.
- [ ] 02.04 Sprawdzić proporcje, równowagę, naturalny obrys przodu, tyłu i profili.
- [ ] 02.05 Utrwalić parametry i wersję bazową.
**Odbiór:** wspólna konstrukcja anatomiczna, nie zestaw niezależnych ilustracji.
02.01: wykonano projekt konstrukcji i lokalizacji osi ([KONSTRUKCJA.md](anatomy/KONSTRUKCJA.md)); nie oznacza to odbioru modelu. 02.02: zapisano 30 miar porównawczych oraz metodykę ([ANTROPOMETRIA.md](anatomy/ANTROPOMETRIA.md), [CSV](anatomy/ANTROPOMETRIA.csv)); istnieją robocze współrzędne 125 helperów HM08, lecz pomiary powierzchniowe i weryfikacja środków/osi stawów są otwarte. 02.03–02.05: procedura [BAZA_MPFB.md](anatomy/BAZA_MPFB.md); istnieje próbny OBJ, brak zatwierdzonej bazy MPFB/.blend, stroju i weryfikacji.
## 03. A-pose i pozycje techniczne
- [ ] 03.01 Ustalić kąty ramion, rozstaw stóp, orientację dłoni i neutralną pozycję głowy.
- [ ] 03.02 Wykonać A-pose bez zmian długości kończyn i proporcji twarzy.
- [ ] 03.03 Sprawdzić osie stawów, położenie łopatek i rotację przedramion.
- [ ] 03.04 Przygotować T-pose tylko jeżeli wymaga jej wybrany rig/retargeting; zapisać różnicę między rest pose a retarget pose.
**Odbiór:** jedna powtarzalna poza referencyjna.
## 04. Character Turnaround Sheet
- [ ] 04.01 Ustalić stałą skalę, oś obrotu, kamerę ortograficzną i neutralne światło.
- [ ] 04.02 Wykonać przód, lewy profil, tył, prawy profil z jednej bazy.
- [ ] 04.03 Wykonać dodatkowe półprofile co 45° (roboczy cel: 8 widoków).
- [ ] 04.04 Wyznaczyć wspólne linie stóp, czaszki, oczu, brody, barków, łokci, miednicy, kolan i kostek.
- [ ] 04.05 Porównać obrysy i punkty w px oraz % wysokości; zapisać rzeczywiste odchylenia i poprawić niezgodności.
- [ ] 04.06 Zapisać osobne widoki i arkusz zbiorczy; zaznaczyć które są rzeczywiście ortograficzne.
**Odbiór:** zgodność geometryczna z jednej bazy albo jawnie oznaczona referencja koncepcyjna, bez udawania precyzji.
## 05. Wygląd i kostium
- [ ] 05.01 Utrwalić twarz, oczy bez okularów, brwi, usta, uszy i kształt fryzury.
- [ ] 05.02 Przygotować detale dłoni, stóp oraz paletę.
- [ ] 05.03 Opracować osobno golf, spodnie, pasek, buty, trencz i dodatki; zachować istniejący styl.
- [ ] 05.04 Przygotować pełny ubrany turnaround z tej samej bazy, kontrolując krój, guziki i asymetrie.
- [ ] 05.05 Przygotować neutralną twarz i arkusz podstawowych ekspresji.
**Odbiór:** spójny wygląd we wszystkich widokach, bez zmiany tożsamości postaci.
## 06. Asset produkcyjny (wybór techniki przed wykonaniem)
- [ ] 06.01 Porównać 2D cut-out, 2.5D i 3D względem wymaganych ruchów i ujęć; zapisać decyzję.
- [ ] 06.02 Dla 2D: przygotować warstwy RGBA, zasłonięte powierzchnie, kolejność i pivoty. Dla 3D: zbudować/pozyskać siatkę bazową, retopologię, UV i materiały; sprawdzić geometrię. Dla hybrydy połączyć odpowiednie elementy.
- [ ] 06.03 Oddzielić ciało, włosy, odzież, okulary i dodatki na poziomie właściwym dla wybranej techniki.
- [ ] 06.04 Uporządkować nazwy, skalę, ścieżki i zależności; sprawdzić import/zapis w Blenderze.
**Odbiór:** edytowalny asset, komplet materiałów, bez brakujących tekstur.
## 07. Rig i deformacje
- [ ] 07.01 Zbudować hierarchię ciała z pivotami/kośćmi na stawach.
- [ ] 07.02 Ustawić niezależny ruch głowy, tułowia, ramion i nóg, kontrolę dłoni oraz stóp; w 3D wagi i IK/FK, w 2D kontrola warstw i lokalnych deformacji.
- [ ] 07.03 Skonfigurować mimikę (oczy, powieki, usta, żuchwa).
- [ ] 07.04 Ustawić ruch wtórny włosów i płaszcza, kontrolę kolizji.
- [ ] 07.05 Przetestować skręt, zgięcia, barki, kolana i zachowanie objętości; poprawić wagi/warstwy.
**Odbiór:** kończyny poruszają się niezależnie, twarz nie rozciąga się, brak rażących przenikań.
## 08. Testy animacji
- [ ] 08.01 Krótki test przy nieruchomej kamerze: obrót głowy w obsługiwanym zakresie i mruganie.
- [ ] 08.02 Test podniesienia ręki, zgięcia łokcia i naturalnego opuszczenia.
- [ ] 08.03 Test kroku i przeniesienia ciężaru; kontrola kontaktu stóp z podłożem.
- [ ] 08.04 Test połączonego ruchu z odzieżą i włosami (3–6 s).
- [ ] 08.05 Zapisać klip, wyniki i poprawki; sprawdzić faktyczny render w Blenderze przed dłuższą animacją.
**Odbiór:** zaakceptowany podgląd ruchu, nie falująca fotografia.
## 09. Finalizacja i archiwizacja
- [ ] 09.01 Sprawdzić kompletność projektu, wersję Blendera, zależności, zgodność eksportu i licencje.
- [ ] 09.02 Zapisać plik .blend oraz wymagane assety, referencje, rig, skrypty i podglądy.
- [ ] 09.03 Zaktualizować dziennik, bazę wiedzy, checklisty i instrukcję odtworzenia.
- [ ] 09.04 Zweryfikować commit na main, zaznaczyć ewentualne braki binarne i odbiór.
## Bieżące zadanie
01.04 — dołączenie oryginałów do repo; 01.07 — weryfikacja wersji i test MPFB/Rigify w docelowym Blenderze. Etap 01: 5/7 zadań zakończonych; dwa otwarte z konkretnych przyczyn. Robocza metoda bazy: MPFB (alternatywa Human Base Meshes) i Rigify. Etap 02: 1/5; opracowanie 02.01 zapisane; 02.02 rozpoczęte dokumentacyjnie, istnieją punkty pomocnicze i wstępne odcinki HM08, brakuje pomiarów powierzchniowych oraz zatwierdzenia centrów i osi stawowych. Następny krok praktyczny: uruchomić MPFB w zgodnym Blenderze i dopasować bazę wg procedury. Łącznie 6/45 zakończonych zadań. Nie przechodzić do długiej animacji bez testu ruchu.

### Uzupełnienie dokumentacyjne — 2026-12-14 (research równoległy)
Przygotowano podstawy do 02.01/02.02: [konstrukcja anatomii i źródła antropometryczne](../../docs/anatomia.md) oraz [arkusz parametrów](reference/WZORZEC.md#arkusz-parametrów-etapu-02--2026-12-14). W chwili tego researchu zadania pozostawały otwarte. Po uzupełnieniu projektu konstrukcji odnotowano 02.01 jako opracowane dokumentacyjnie; fizyczny model, współrzędne stawów i pomiary pozostają do wykonania. Dla 07.05 przygotowano [testy deformacji i narzędzia](../../docs/rigging-3d.md). Blokady etapu 01 bez zmian.

### Pierwsza rzeczywista geometria — 2026-12-14
[HM08 v0.1](assets/base_v01/README.md): wyeksportowano siatkę OBJ, pomierzono wysokość roboczą i odległości między kostkami stawowymi, zapisano współrzędne i raport topologii. 02.02 i 02.03 rozpoczęte praktycznie poza Blenderem, nadal otwarte: brak dopasowania do referencji, pomiarów powierzchniowych, stroju i kontroli w Blenderze. Liczba odebranych zadań pozostaje 6/45.

### Audyt HM08 v0.1 — 2026-12-14
[Wyniki audytu](assets/base_v01/AUDYT.md): potwierdzono liczby, odtwarzalność i spójność siatki, zgodność 30 trójek percentyli ze źródłem wtórnym. Zidentyfikowano ograniczenia mapowania helperów do riggu, potrzebę pomiarów powierzchniowych oraz brak kontroli wizualnej. Nie zmieniono statusów 02.02–02.05.

### Audyt 2026-12-15
[Raport](../../docs/audyt-2026-12-15.md). Rachunki zgodne w granicach zaokrągleń; podstawowa siatka spójna, dwa wydłużone trójkąty do lokalnej oceny. Nie odbierano anatomii, riggu ani nowych zadań. Status 6/45.
