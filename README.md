# systech.ee

Süsteemitehnika OÜ koduleht. Iga muudatus harus `main` ehitab lehe uuesti ja avaldab selle ise, umbes minutiga (`.github/workflows/avalda.yml`).

## Uue loo lisamine

1. Fotod kausta `pildid/`, kindlasti selle käsuga, sest see eemaldab fotost ka asukoha:
   `python3 src/foto.py sisend.jpg pildid/nimi.jpg [x1 y1 x2 y2]`
2. Fail `lood/nimi.md`. Kõige lihtsam on kopeerida mõni olemasolev:

```
---
et: uv-valgustus                   aadress eesti keeles, systech.ee/uv-valgustus/
en: uv-lighting                    aadress inglise keeles, systech.ee/en/uv-lighting/
aeg: 2025-12                       millal töö tehti (aasta või aasta-kuu), selle järgi ka järjekord
avaldatud: 2026-12-30              millal lugu lehele pandi (muutmisel lisa rida muudetud:)
otsing: ... | ...                  pealkiri otsingumootorile, eesti | inglise
pilt: fail.jpg | ... | ...         põhifoto ja kirjeldus, eesti | inglise
lisa: fail.jpg | ... | ...         lisafoto, võib olla mitu rida
paneel: fail.jpg                   teine foto liini paneelile (pole kohustuslik)
fookus: 50 50                      mis koht fotost jääb kärpimisel alles, protsentides (pole kohustuslik)
meie: ... | ...                    mis selles töös meie teha oli, komadega
mustand: jah                       jääb avalikult lehelt välja
---
# Pealkiri
> Üks lause, mis on ka paneelil.

Kaks või kolm lühikest lõiku.

# Title
> One line.

Two or three short paragraphs.
```

3. Kontroll enne avaldamist: `python3 src/ehita.py --kohalik --mustandid`, siis ava `_eelvaade/index.html`.

Kõik muu tuleb ise: lood mõlemas keeles, paneel liinil, pildisuurused, jagamispilt, andmed otsingumootoritele ja tehisarudele, `sitemap.xml` ja teade IndexNow kaudu.

## Kuidas lood kirjutatakse

- Sellest, mida klient saab ja mis oli raske. Lühidalt ja lihtsate sõnadega.
- Kliendi nime ei kirjuta ilma loata, ametinimetusi ei kasuta.
- Hoidla on avalik: ka mustand ja fotod on siin kõigile näha.

## Mis kus on

- `src/ehita.py` paneb lehe kokku (Python ja Pillow), `src/leht.html` on mall, `src/esileht.html` avaleht, `src/stiil.css` kujundus.
- `src/silm.js` on silm, `src/liin.js` konveier, `src/valgus.js` ja `src/saal.py` räägitav valgus.
- `avalik/` läheb lehele muutmata: ikoonid, jagamispilt, `robots.txt`.
- Domeeni nimeserverid on Zone'is, leht GitHub Pagesis.

Kirjatüüp D-DIN Exp, Copyright (c) 2017 Datto Inc., SIL Open Font License 1.1.
