# SHOTNES

## Publiser på GitHub Pages

1. Åpne Settings → Pages i GitHub-repositoriet og velg GitHub Actions under Source.
2. I GitHub Desktop velger du nettsidefilene, images, .gitignore, build.py, requirements.txt og .github/workflows/pages.yml. La løse bilder utenfor images være avkrysset bare hvis du vil dele dem.
3. Velg Commit to main og Push origin. Under Actions → SHOTNES finner du kjøringen og lenken til siden når den er publisert.

Legg til eller fjern bilder i images og gjenta commit og push. Undermapper støttes. Bildene sorteres fra nyest til eldst etter opptaksdato i EXIF, med digitaliseringsdato som reserve. For bilder uten EXIF-dato brukes opprettelsesdatoer fra Mac lagret i photo-dates.json. Bilder uten noen kjent dato kommer til slutt. Ved lik dato sorteres bildene etter filsti i omvendt alfabetisk rekkefølge. For animerte filer brukes første bilde.

Bare _site publiseres på Pages. WebP-filene har ingen EXIF-data. I et offentlig repositorium kan alle likevel laste ned originalene med eventuelle GPS-data. Sjekk dem før du deler.

## Lokal forhåndsvisning

Kjør fra prosjektmappen med Python 3.12 eller nyere på Mac.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build.py
open _site/index.html
```

Gjenta de to siste linjene etter endringer. Rediger kildefilene i rotmappen. Byggeskriptet oppdaterer _site når alle bildene er klare.

## shotnes.no

Når domenet er klart, legg det til under Settings → Pages → Custom domain og konfigurer DNS hos domeneleverandøren. Alle lenker på siden er relative.

## GitHub Actions

Workflowen i `.github/workflows/pages.yml` bygger fra kildefilene med Python 3.12. Den sjekker HTML, CSS, JavaScript og at galleriet inneholder minst ett bilde før den laster opp `_site`. Bare publiseringsjobben har skrivetilgang til Pages. Mappen `_site` skal ikke sjekkes inn i Git.

Du kan også starte publiseringen fra Actions → SHOTNES → Run workflow. Velg `main`.
