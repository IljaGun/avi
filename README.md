# askavi svetainė

Vieno puslapio svetainė: tekstinė upė, kuri nuteka logotipo bangelės forma. Viena spalva (`#10211f`) ant popieriaus fono (`#edf1ee`).

- `index.html` – pats puslapis, sugeneruotas. Ranka nekeisti.
- `saltinis/index.tmpl.html` – išvaizda, vaga ir judesys.
- `saltinis/upe.py` – žodžiai ir raidės. Perkurti: `pip install uharfbuzz fonttools brotli markdown`, tada `python3 saltinis/upe.py`.
- `saltinis/tekstas.md` – tekstas, kurį skaito AI ir ekrano skaitytuvai; iš jo gaunami puslapio tekstas ir `llms.txt`.
- `saltinis/skill.md` – instrukcija AI agentams. Iš jos ir teksto `upe.py` sukuria `index.md`, `sitemap.xml` ir `.well-known/` failus, ranka jų nekeisti.
- `.htaccess` – nukreipimai, `Link` antraštės ir tekstinė versija agentams, kurie prašo `text/markdown`.
- `pasiulymas.php` – klientų pasiūlymai adresu `askavi.lt/<vardas>`. Kiekvienas atnaujinimas ištrina serverio aplankus, kurių nėra saugykloje, todėl pasiūlymai laikomi kitur, o čia tik parodomi.
- `avi.svg`, `favicon.svg` – bangelė iš dizaino sistemos. Ragai su užrašu „askávi“ įrašyti tiesiai į šabloną.

Paspaudus puslapį arba tarpo klavišą upė sustoja. Jei įrenginyje išjungtas judesys, upė stovi.

Šriftas: Hanken Grotesk, SIL OFL (`saltinis/OFL-HankenGrotesk.txt`).
