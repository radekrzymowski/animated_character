# Kontrola jakości
Statusy: ROBOCZY / SPRAWDZONY / ZAAKCEPTOWANY / ODRZUCONY. Sprawdzenie składni nie jest testem działania. Ocena wizualna nie jest pomiarem.
## Anatomia i baza postaci — obowiązkowy odbiór etapu 02
Wymaganie użytkownika z 2026-12-13: poprawność anatomiczna i praktyki produkcyjne mają pierwszeństwo przed szybkością realizacji.
- [ ] Przed modelowaniem sporządzono tabelę parametrów z jednostkami, definicjami punktów pomiarowych, źródłami, tolerancjami projektowymi i statusem (pomiar, założenie, zatwierdzone).
- [ ] Proporcje dorosłej kobiety oparto na wiarygodnych źródłach anatomicznych i antropometrycznych oraz wzorcu postaci; nie utożsamiać kanonu artystycznego z normą biologiczną.
- [ ] Konstrukcja czaszki, szyi, kręgosłupa, klatki piersiowej, obręczy barkowej i miednicy oraz osadzenie kończyn są anatomicznie uzasadnione. Uwzględniono głębokość brył, nie tylko obrys czołowy.
- [ ] Wyznaczono środki i osie stawów, długości segmentów kończyn, konstrukcję dłoni i stóp; nie wyprowadzano położenia ukrytych stawów wyłącznie z konturu odzieży.
- [ ] Zdefiniowano skalę, układ współrzędnych, podłoże i pozycję bazową; wartości nieustalone są jawnie oznaczone, a anatomia i stylizacja rozróżnione.
- [ ] Użyto sprawdzonej siatki bazowej, o ile spełnia wymagania; skontrolowano topologię pod deformacje, normalne, niezamierzone duplikaty, samoprzecięcia i symetrię zgodnie z projektem.
- [ ] Sprawdzono rzeczywisty model z przodu, tyłu, obu profili i półprofili przy wspólnej skali, porównano punkty anatomiczne i zapisano odchylenia; nie zastępowano kontroli osobno generowanymi ilustracjami.
- [ ] Zapisano plik bazowy i raport kontroli, wykonano testy dostępne w rzeczywistym środowisku. Niewykonane testy pozostają otwarte; błędy poprawiono przed przejściem do następnego zależnego etapu.
Nie ustalać arbitralnie wartości w cm, liczby wielokątów lub dopuszczalnych odchyleń jako norm uniwersalnych. Dobierać je do źródeł, stylu i potrzeb animacji.
## CTS
- [ ] Wszystkie wymagane widoki, wspólna poza i skala
- [ ] Wspólne punkty orientacyjne i linia podłoża
- [ ] Kontury obu profili zgodne z budową postaci, z uwzględnieniem asymetrii
- [ ] Te same ubrania, guziki, okulary, fryzura
- [ ] Wymiary zatwierdzone; pozycja i projekcja zweryfikowane
## Rig i ruch
- [ ] Kończyny niezależne, pivoty na stawach
- [ ] Stabilne proporcje twarzy, brak rozciągania głowy
- [ ] Brak widocznych dziur, przenikania, ślizgu stóp
- [ ] Test w rzeczywistym Blenderze z zapisaną wersją
- [ ] Krótki podgląd ruchu zaakceptowany przed długim renderem
## Skrypty
- [ ] Wersja Blender i Python, wymagane pliki, instrukcja
- [ ] Zgodność enumów silnika i formatu wyjściowego
- [ ] Test uruchomienia, zapis .blend, render jednej klatki i klipu
- [ ] Eksport sekwencji PNG jako możliwy wariant awaryjny
## Raport
Zapisz datę, wersję, identyfikator pliku, metodę testu, wyniki, znane ograniczenia. Nie oznaczaj checkboxów bez dowodu.
