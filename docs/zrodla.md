# Rejestr źródeł i narzędzi
Data przeglądu: 2026-12-13. Linki sprawdzone w wynikach wyszukiwania; nie oznacza to przeczytania całych kursów ani testu aplikacji.
| Źródło | Zakres | Status |
|---|---|---|
| [OpenStax](https://openstax.org/books/anatomy-and-physiology-2e/pages/9-5-types-of-body-movements) | biomechanika | źródło edukacyjne |
| [Blender Studio – human research](https://studio.blender.org/training/realistic-human-research/) | modelowanie człowieka | dokumentacja produkcyjna |
| [Base meshes](https://studio.blender.org/training/realistic-human-research/use-of-base-meshes/) | siatki bazowe | udostępniony plik CC BY; sprawdzić warunki przed pobraniem/publikacją |
| [Clothing shapes](https://studio.blender.org/training/realistic-human-research/clothing-shapes/) | odzież, A/T pose | dokumentacja produkcyjna |
| [Rigging](https://studio.blender.org/tools/pipeline-overview/asset-creation/rigging) | rig, wagi, korekty | dokumentacja produkcyjna |
| [Adobe – character sheet](https://www.adobe.com/pl/products/firefly/discover/character-design-sheet.html) | model sheet | poradnik branżowy |
| [Toon Boom – cut-out](https://docs.toonboom.com/help/harmony-24/premium/getting-started/character-building.html) | hierarchia 2D | dokumentacja producenta |
| [Epic – IK retarget](https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-animation-retargeting-in-unreal-engine) | dopasowanie pozy | dokumentacja producenta |
## Uzupełnienie 2026-12-13
Zweryfikowano dokumentację MPFB, Rigify, Human Base Meshes v1.4.1 i Mixamo. Szczegóły kompatybilności, licencji, rozróżnienia CC0/CC BY i decyzja robocza: [narzędzia-bazy-postaci.md](narzedzia-bazy-postaci.md). Test w docelowym Blenderze nadal otwarty.
## Kandydaci do dalszej weryfikacji
Rigify, MPFB/MakeHuman, Mixamo, Blender Grease Pencil, Pose Shape Keys, narzędzia do retopologii i generowania warstw. Przed wyborem sprawdzić aktualną wersję, licencję, kompatybilność, przykładowy wynik i ograniczenia. Nie oznaczono jako zainstalowane ani przetestowane.

## Uzupełnienie 2026-12-14
- OpenStax Anatomy and Physiology 2e, rozdziały 7–8: konstrukcja osiowa i kończyny, rozróżnienie punktów powierzchniowych oraz środków stawów. Odnośniki tematyczne w [anatomia.md](anatomia.md).
- ANSUR II: [Defense Centers for Public Health](https://ph.health.mil/topics/workplacehealth/ergo/Pages/Anthropometric-Database.aspx) oraz [Penn State OPEN Design Lab](https://www.openlab.psu.edu/datasets/ansur2/). Zidentyfikowano populację i pola, nie przeanalizowano CSV.
- Blender Studio: [Generic Retopology](https://studio.blender.org/training/realistic-human-research/retopology/), [Pose Shape Keys](https://studio.blender.org/tools/addons/pose_shape_keys), [EasyWeight](https://extensions.blender.org/add-ons/easyweight/). Dokumentacja i katalog rozszerzeń, bez instalacji.
- Dokumentacja Blender 4.5 LTS: Armature, Bone Roll, Corrective Smooth — linki i procedura testowa w [rigging-3d.md](rigging-3d.md).

- [Raport ANSUR II, NTIS](https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/ADA611869.xhtml) i [publikacja U.S. Army](https://www.army.mil/article-amp/188601/for_good_measure_natick_releases_raw_data_from_army_wide_anthropometric_survey): pochodzenie zbioru.
- [ErgoAssessment](https://ergoassessment.cam/ansur-2-data-explorer/): wtórna tabela P5/P50/P95, 30 miar zapisanych dla projektu; brak ponownej kalkulacji z danych surowych.
- [MPFB Modeling](https://static.makehumancommunity.org/mpfb/docs/characters/modeling.html) i [Model panel](https://github.com/makehumancommunity/mpfb2/blob/master/docs/ui/model/model.md): morfy, symetria i refit po zmianach kształtu. Nie testowano lokalnie.

## Research produkcyjny — 2026-12-14
Nowe dokumenty zawierają źródła przy poszczególnych technikach: [modelowanie obiektów](modelowanie-obiektow.md), [materiały i render](materialy-render.md), [animacja 3D](animacja-3d.md), [pipeline](pipeline.md). Priorytet źródeł: Blender Manual 4.5 LTS, Blender Studio, katalog Blender Extensions, oficjalne dokumentacje narzędzi i licencji (Poly Haven, ambientCG). Kandydaci AI/mocap nie są zatwierdzonymi zależnościami. Weryfikacja na podstawie wyników wyszukiwania dokumentacji; część stron nie otwierała się bezpośrednio. Wersja docelowa, instalacja, kompatybilność praktyczna i benchmarki otwarte.

## Szeroki przegląd 2026-12-14
[Katalog 233 stron](research-katalog.md), [wnioski i priorytety](research-wnioski.md). Status W oznacza przegląd opisu/fragmentu; T oznacza dodatkowe otwarcie tekstu. Nie liczono tłumaczeń jako odrębnych źródeł, nie oglądano pełnych filmów i nie testowano narzędzi. Licencję Hunyuan3D-2.1 sprawdzono bezpośrednio, wyłącza UE. Nie stosować tego wydania w Polsce na podstawie tej licencji.
