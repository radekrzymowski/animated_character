# Narzędzia do wspólnej bazy anatomicznej — 01.07
Data weryfikacji dokumentacji: 2026-12-13. Nie instalowano ani nie uruchamiano narzędzi w docelowym Blenderze; dokładna wersja użytkownika nieznana. Poprzednie błędy enumów sugerują nowsze API, lecz nie identyfikują jednoznacznie wersji.
| Narzędzie | Funkcja i zgodność według dokumentacji | Licencja / ograniczenie | Rola w projekcie |
|---|---|---|---|
| MPFB (MakeHuman Plugin for Blender) | Generator człowieka, parametry sylwetki, rig; Blender 4.2 LTS lub nowszy wg katalogu rozszerzeń | kod GPLv3+, podstawowe assety CC0; licencje assetów zewnętrznych sprawdzać oddzielnie | pierwsza próba — baza anatomii, skalowanie, punkty stawowe |
| Blender Studio Human Base Meshes v1.4.1 | gotowe siatki, m.in. realistyczna i stylizowana kobieta | paczka CC0 wg dokumentacji Blender; odrębny wcześniejszy realistic_human_base.blend w kursie ma CC BY | alternatywa, porównanie topologii i kształtu |
| Rigify | generowanie kontrolerów szkieletu; katalog: Blender 4.2 LTS lub nowszy | rozszerzenie open source; sprawdzić konkretną wersję i wymagania | rig ciała po dopasowaniu bazy; nie zastępuje testu wag |
| Mixamo | automatyczny rig humanoida i biblioteka animacji; wymaga Adobe ID | użycie w filmach dozwolone wg FAQ; nie zakładać prawa do publicznego redystrybuowania surowych assetów | opcjonalne źródło testów ruchu, nie do tworzenia anatomii |
## Robocza decyzja
Najpierw jedna edytowalna baza 3D w MPFB, z alternatywą Human Base Meshes, niezależnie od docelowej metody filmu. To umożliwi render widoków z jednej geometrii oraz sprawdzenie anatomii bez płaszcza. Dostosować sylwetkę i twarz do wzorców, nie zastępować ich standardowym awatarem. Rigify dopiero po dopasowaniu i weryfikacji bazy. Nie budować od podstaw własnego generatora. Nie zatwierdza to jeszcze końcowego stylu 2D/2.5D/3D.
## Warunek wdrożenia
Odczytać bpy.app.version_string z docelowego Blendera; sprawdzić wymagania wersji konkretnego rozszerzenia, zainstalować MPFB i Rigify zgodnie z dokumentacją; sprawdzić tworzenie kobiecej bazy, możliwość ustawienia A-pose, zapis .blend i ortograficzny render przodu/profilu. Dopiero wtedy oznaczyć 01.07 jako wykonane. Skrypt odczytujący środowisko: tools/check_blender.py (nie modyfikuje sceny).
## Źródła
- https://extensions.blender.org/add-ons/mpfb/
- https://extensions.blender.org/add-ons/mpfb/versions/
- https://static.makehumancommunity.org/about/license.html
- https://static.makehumancommunity.org/mpfb/docs/getting_started.html
- https://static.makehumancommunity.org/mpfb/docs/rigging_posing/rigify.html
- https://www.blender.org/download/demo-files/
- https://projects.blender.org/blender/blender/commit/4c4293010c2e21122b54681cd22556b727efbb11 (CC0 bundle v1.4.1)
- https://studio.blender.org/training/realistic-human-research/use-of-base-meshes/ (starszy plik CC BY)
- https://extensions.blender.org/add-ons/rigify/versions/
- https://developer.blender.org/docs/features/animation/rigify/
- https://helpx.adobe.com/creative-cloud/faq/mixamo-faq.html
- https://docs.blender.org/api/5.0/bpy.app.html
