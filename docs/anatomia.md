# Anatomia dla animatora
Status: v0.1, notatki techniczne; nie atlas medyczny.
## Konstrukcja
Najpierw bryły czaszki, klatki piersiowej i miednicy oraz oś kręgosłupa. Dopiero potem powierzchnia ciała, mięśnie, tłuszcz, ubranie. Ustal indywidualne proporcje; kanon 7–8 głów jest konwencją artystyczną, nie normą kliniczną. Wysokość głowy mierz od wierzchołka czaszki do brody, bez fryzury.
## Punkty orientacyjne
| Obszar | Punkty kontrolne | Znaczenie |
|---|---|---|
| Głowa | czubek czaszki, broda, oczodoły, ucho | obrót wokół szyi, spójność twarzy |
| Barki | obojczyki, wyrostki barkowe, łopatki | ruch obręczy barkowej przy unoszeniu ramion |
| Klatka | mostek, łuk żebrowy | oddech i rotacja tułowia |
| Miednica | grzebienie biodrowe, kolce biodrowe | przenoszenie ciężaru, osadzenie nóg |
| Ręce | łokcie, nadgarstki, kostki palców | zgięcie, skręt, chwyt |
| Nogi | stawy biodrowe, rzepki, kostki | chód, przysiad, kontakt z podłożem |
| Stopy | pięta, śródstopie, palce | przetaczanie stopy |
## Biomechanika
Zgięcie/wyprost, odwiedzenie/przywiedzenie, rotacja, pronacja/supinacja, zgięcie grzbietowe/podeszwowe. Bark i biodro są wieloosiowe; kolano i łokieć głównie zginają się i prostują, z dodatkowymi ruchami zależnymi od ustawienia. Przedramię skręca się dzięki stawom promieniowo-łokciowym, nie przez sam nadgarstek. Kręgosłup rozkłada ruch na odcinki. Kąt stawu nie jest uniwersalny: limity dobiera się do anatomii i zadania, testuje bez wymuszania nienaturalnej pozycji.
## Forma i ruch
Mięśnie istotne wizualnie: naramienny, piersiowy większy, czworoboczny, najszerszy grzbietu, biceps/triceps, brzuch, pośladkowe, czworogłowy, grupa kulszowo-goleniowa i łydka. Zachowuj objętość w zgięciach, sprawdzaj fałdy po stronie ściskanej. W chodzie miednica i barki przeciwstawnie rotują, ciężar przechodzi na nogę podporową; stopa nie ślizga się w fazie podporu.
## Głowa, dłonie, stopy
Szczęka ma osobny ruch; oczy obracają się w oczodołach, powieki podążają za gałką. Dłoń: cztery palce i przeciwstawny kciuk, osie stawów zgodne z ułożeniem kości. Stopa: łuk, pięta, palce. Zachować asymetrie postaci, nie wymuszać idealnej symetrii twarzy.
## Materiały
- OpenStax Anatomy and Physiology 2e: https://openstax.org/books/anatomy-and-physiology-2e/pages/9-5-types-of-body-movements
- Blender Studio: https://studio.blender.org/training/realistic-human-research/design-sculpting/

## Konstrukcja do modelowania i riggu — 2026-12-14
Status: wnioski ze źródeł i procedura robocza, nie pomiar postaci. Nie wymaga budowania pełnego szkieletu medycznego jako osobnego assetu.
| Obszar | Konstrukcja i konsekwencja produkcyjna |
|---|---|
| Czaszka i szyja | Oddziel objętość mózgoczaszki od części twarzowej, uwzględnij oczodoły i żuchwę. Oś głowy umieść względem podstawy czaszki, a nie środka twarzy. Żuchwa obraca się i przesuwa w stawach skroniowo-żuchwowych; prosty zawias jest przybliżeniem riggu. |
| Tułów | W profilu zachowaj naturalne krzywizny szyjne, piersiowe i lędźwiowe. Klatka to przestrzenna bryła z mostkiem i żebrami, nie płaska elipsa; modeluj ją oddzielnie od miednicy, z elastycznym przejściem brzucha. |
| Barki | Obojczyk i łopatka współpracują z ramieniem. Punkt acromion jest powierzchniowym landmarkiem, nie środkiem głowy kości ramiennej. Przy uniesieniu ręki kontroluj łopatkę, obojczyk i pachę. |
| Miednica i biodra | Udo łączy się z panewką miednicy przez głowę kości udowej; krętarz większy leży bocznie od tego środka. Nie umieszczaj pivotu na obrysie biodra, pasku ani w kroku spodni. |
| Kończyny górne | Łokieć i nadgarstek wyznacz na bazie kości; przedramię wymaga skrętu rozłożonego wzdłuż segmentu. Dłoń kontroluj w chwycie, w tym przeciwstawienie kciuka. |
| Kończyny dolne | Kość udowa kieruje się ku kolanu; rzepka nie jest środkiem obrotu. Ustal kierunek zgięcia kolana i ustawienie stawu skokowego względem pięty. Osobno kontroluj przetaczanie przodostopia. |

Źródła anatomiczne (OpenStax Anatomy and Physiology 2e, przegląd 2026-12-14): [czaszka](https://openstax.org/books/anatomy-and-physiology-2e/pages/7-2-the-skull), [kręgosłup](https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column), [klatka](https://openstax.org/books/anatomy-and-physiology-2e/pages/7-4-the-thoracic-cage), [barki](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-1-the-pectoral-girdle), [ręce](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-2-bones-of-the-upper-limb), [miednica](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-3-the-pelvic-girdle-and-pelvis), [nogi](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-4-bones-of-the-lower-limb).

## Antropometria: dane zamiast uniwersalnych proporcji
ANSUR II obejmuje 93 pomiary oraz 1986 kobiet i 4082 mężczyzn z personelu armii USA. Badanie 2010–2012. To próba zawodowa, nie norma dla wszystkich kobiet ani dla stylizowanej postaci. Używać do sprawdzania wiarygodności i zależności wymiarów, nie do narzucania wyglądu.
- Oficjalne informacje i słownik: https://ph.health.mil/topics/workplacehealth/ergo/Pages/Anthropometric-Database.aspx
- Dostęp do tabel i zastrzeżenia: https://www.openlab.psu.edu/datasets/ansur2/
- Przed obliczeniami potwierdzić jednostki, definicje i pozycje pomiarowe; używać zmierzonego stature, nie deklarowanego Heightin. Przykładowe kolumny: acromionradialelength, radialestylionlength, biacromialbreadth, hipbreadth. Powierzchniowe długości segmentów nie są automatycznie długościami kości riggu.
- Proponowana analiza: dla każdej osoby podzielić wybrany wymiar liniowy przez jej stature; obliczyć medianę i percentyle 5/95 stosunków, zapisać n, brakujące rekordy i metodę kwantyla. Nie składać sylwetki z niezależnych percentyli: współzmienność wymiarów ma znaczenie. Nie mieszać obwodów i szerokości. Nie porównywać projekcji A-pose do pomiaru ramion w innej pozycji bez korekty.
- **Stan na 2026-12-14:** pierwotna [tabela 30 miar](../characters/blue-haired-woman/anatomy/ANTROPOMETRIA.csv) zachowuje wartości z zestawienia wtórnego. Późniejszy [audyt danych jednostkowych](../characters/blue-haired-woman/anatomy/PRZELICZENIA_AUDYT.md) przeliczył te same miary na publicznej kopii 1986 rekordów i osobno policzył percentyle indywidualnych proporcji. Wyniki są w [ANSUR_PRZELICZENIE.csv](../characters/blue-haired-woman/anatomy/ANSUR_PRZELICZENIE.csv). Nie mylić percentyli indywidualnych proporcji z ilorazami median z pierwszej tabeli.
- **Model:** [HM08 v0.1](../characters/blue-haired-woman/assets/base_v01/README.md) ma zmierzony obrys i wyliczone punkty pomocnicze. To nie są jeszcze porównywalne pomiary powierzchniowe. [Metoda i pierwsza próba pomiaru](../characters/blue-haired-woman/anatomy/ANTROPOMETRIA.md), [projekt konstrukcji anatomicznej](../characters/blue-haired-woman/anatomy/KONSTRUKCJA.md) i [wzorzec postaci](../characters/blue-haired-woman/reference/WZORZEC.md). Bez odbioru anatomii i bez testu w Blenderze.
