# Materiały referencyjne i archiwum — 01.04
Data kontroli: 2026-12-13. Źródło: wcześniejsze grafiki i skrypty wygenerowane w rozmowie; zebrane w istniejącym ZIP animated_character_materialy.zip. Archiwum zawiera 15 wpisów (14 materiałów i dotychczasowy manifest), kontrola CRC wszystkich wpisów oraz obu zagnieżdżonych ZIP zakończona bez błędu. Poniżej SHA-256 plików z archiwum. Nazwy odnoszą się do ścieżek wewnątrz ZIP, **nie do plików już dostępnych w GitHub**. Binaria pozostają poza repo: konektor nie przyjmuje bezpośrednio pliku z lokalnego kontenera. Dołączyć bez ponownego kodowania. Nie nadpisywać wersji koncepcyjnych.
| ID | Ścieżka w archiwum (względem katalogu reference/) | Rozmiar obrazu | SHA-256 |
|---|---|---|---|
| REF-01 | 01_portret.webp | 1402×1122 RGB | d15789776292e6e482f73f477b216bf415f7fca4d18d965c24f55bbb097c0d1f |
| REF-02 | 02_ulica.png | 1672×941 RGB | 48a9d351cad6a8175bbe2ea3cbe2e83df2d565026ae25f29f2972e7709f756f7 |
| REF-03 | 03_wyodrebniona.png | 1086×1448 RGBA | 4b4f8574d576e4015bf20646016a66742055e1af90c3b1fcdcc953ca10b60d29 |
| REF-04 | 04_przod.png | 1086×1448 RGBA | d9124f88f08935df9f49a99ebed3366ad3cf6890e319d800aaa32e1d7e51e88e |
| REF-05a | 05_profil_1.png | 1086×1448 RGBA | b888c433c56e3c14c7922d039661848b9b136b71df92ef5f41e9c11445af69f4 |
| REF-05b | 05_tyl.png | 1086×1448 RGBA | 7beb08fb4ff374c1c25abc3699f515dab1a08b2daa7848b30d3d1ccc2df8cf79 |
| REF-05c | 05_profil_2.png | 1086×1448 RGBA | cebffdaeb8c1fe9cafe69509668ad992a6fad730f5709295402b7869b1e55058 |
| REF-06 | 06_a_pose.png | 1086×1448 RGBA | 9f29a1c8ed94092fd375b0a31cb64513031ca7f6d080bdfb59d1bdb19a6219e4 |
| REF-07 | 07_cts_roboczy.png | 1774×887 RGBA | 2fef0c2af524283885acf44d29f24beb61f5703dcc4418f1e163a424b50d6654 |
## Eksperymenty
| Ścieżka w ZIP | SHA-256 | Status |
|---|---|---|
| experiments/early-2d/animacja_2d.py | 2e77025eeb1406481a3ea25838bb80e1a825976bc687729c3d34c69b8faa7dcb | historyczny test piłki |
| experiments/early-2d/postac_2d.py | 727c0fdd1ccb324630a3f9f715dc09aa33559230414625bf573d2e13519bc256 | historyczny test cut-out |
| experiments/balkon/animowana_scena.gif | 34c266f39a6adba308933d906f2d46ba17cfa2ca768c4a5cce12d930af53ca23 | 8 klatek, 358×539 |
| experiments/scena30/animacja_miasto_30s.zip | 7f4a75d5fdec3c89074627b0a0f81f06a185a555ea8e65fa27d986d71762e016 | odrzucony sposób animacji; błędy API |
| experiments/scena30/animacja_miasto_30s_v2.zip | c9a94095aa09befce6c91336ebfdbbe01d6895a628ce6d09b9bfe0d81d7bf39a | odrzucony efekt; zachować jako historię |
Oba ZIP sceny zawierają animacja.py oraz obraz.png. Nie zachowano oryginalnego projektu .blend — nie był dostępny. Nie deklarować, że istnieje w repo. Arkusz REF-07 nie jest certyfikowanym CTS.
