# Animacja 3D — wielokrotne użycie ruchu i mimika
2026-12-14 | Research dokumentacyjny. Wersja odniesienia Blender 4.5 LTS; nie uruchamiano programu.

## Metody
| Metoda | Zastosowanie | Ograniczenia |
|---|---|---|
| Ręczne keyframes i IK/FK | Gra aktorska, gesty, precyzyjny kontakt z przedmiotem | Wymaga kontroli timing, łuków, ciężaru i stóp |
| Pose Library | Neutralna poza, gesty dłoni, mimika, charakterystyczne ustawienia | Pose asset to jednoklatkowa Action; zgodność kontrolerów/slotów |
| Actions i NLA | Cykle chodu, siadanie, gesty, powtarzalne klipy i przejścia | Warstwy mogą nadpisywać niepożądane kanały; kontrola root motion, zakresu i przejść |
| Retargeting gotowych klipów | Ruchy całego ciała i baza do edycji | Dopasować szkielet, rest pose, skalę, mapowanie kości; nie mylić z samym importem FBX |
| Mocap z wideo/kamer | Złożony naturalny ruch, przyspieszenie blocking | Okluzje, niedokładność dłoni/twarzy i kontaktu stóp; cleanup obowiązkowy |
| Constraints, drivers | Przytrzymanie rekwizytu, przełączanie rodzica, spojrzenie | Unikać skoków i cyklicznych zależności; sprawdzić bake |
| Symulacje | Ruch wtórny włosów, płaszcza i dodatków | Dopiero po stabilizacji animacji ciała; cache i kolizje wg rigging-3d.md |

Źródła: [Actions](https://docs.blender.org/manual/ja/4.5/animation/actions.html), [Action Editor i slots](https://docs.blender.org/manual/en/4.5/editors/dope_sheet/modes/action.html), [Pose Library](https://docs.blender.org/UATEST/manual/en/4.5/animation/armatures/posing/editing/pose_library.html), [workflow Blender Studio](https://studio.blender.org/tools/artist-guide/shot-production/animation).
## Gotowe narzędzia
- [FreeMoCap](https://github.com/freemocap/freemocap/blob/main/freemocap-docs/docs/intro.mdx): markerless capture, eksport do Blender. Sprawdzić wymagania kamer, kalibrację, licencje komponentów, aktualny eksport; nie zakładać zgodności z riggiem. [Instrukcja eksportu](https://github.com/freemocap/freemocap/blob/main/freemocap-docs/docs/guides/blender-export.mdx).
- [Rokoko Studio Live](https://support.rokoko.com/hc/en-us/articles/4410463492241-How-to-install-the-Blender-plugin): retarget i streaming; [warunki planów](https://www.rokoko.com/pricing) — zweryfikować funkcje bezpłatne/płatne przed wyborem. [Retargeting](https://support.rokoko.com/hc/en-us/articles/4410463481489-Retarget-an-animation-in-Blender).
- [CloudRig](https://studio.blender.org/tools/addons/cloudrig/introduction): generator riggu i interfejs kontrolerów Blender Studio; alternatywa do porównania z dotychczasowym Rigify, nie zmiana wyboru bez testu.
- [Anim Cupboard](https://studio.blender.org/tools/addons/overview): zbiór narzędzi dla animatorów. Sprawdzić zgodność i przydatność przed instalacją.
- Mixamo już opisano w narzedzia-bazy-postaci.md; nie redystrybuować surowych klipów bez prawa do tego.

## Mimika i lip sync
FACS opisuje ruchy mięśni jako Action Units, nie jest obowiązkowym kompletem shape keys. Zacząć od zakresu ujęć: spojrzenie, mruganie osobno L/R, brwi, uśmiech, ruch żuchwy, zamknięcie ust. Dla dialogu dodać visemy dopiero po ustaleniu języka i ścieżki audio. Osobne gałki, dopasowanie powiek do gałek i test kombinacji. Shape keys względne od Basis; przed produkcją zamrozić topologię. W razie potrzeby korekty kombinacji i sterowniki zależne od pozy; mimika nie może zmieniać tożsamości postaci ani rozciągać całej głowy. Źródła: [FACS Blender Studio](https://studio.blender.org/training/realistic-human-research/what-are-facs/), [Creating Facial Shapes](https://studio.blender.org/training/realistic-human-research/creating-facial-shapes/), [Shape Keys](https://docs.blender.org/manual/en/4.5/animation/shape_keys/introduction.html).
## Kolejność pracy dla ujęcia 3–6 s
1. Wideo referencyjne lub storyboard, kamera, FPS, intencja i kluczowe kontakty.
2. Blocking: pozy kluczowe, timing, przemieszczenie root. Nie dopracowywać włosów, kiedy ruch ciała nie jest zaakceptowany.
3. Breakdown/spline: przejścia, łuki kończyn, ciężar, kontakt stóp i dłoni, synchronizacja wzroku.
4. Polish: drobne ruchy, asymetria, palce, twarz; potem symulacje i cleanup.
5. Podgląd w docelowej kamerze, osobno widok techniczny. Zapis Action i wersji riggu, nie wypalać jedynego edytowalnego źródła.
Próba A/B: ręcznie wykonany krok kontra retarget klipu na tej samej postaci. Zmierzyć czas przygotowania + cleanup, poślizg stóp, przenikanie, stabilność barków, czytelność gestu. Wybierać po wyniku.
