# norway-public-data-skills

Skills (SKILL.md) for norske offentlige åpne data:

| Skill | Kilde | Bruk |
|---|---|---|
| `brreg-enhetsregisteret` | Brønnøysundregistrene | Selskapsopplysninger fra Enhetsregisteret |
| `ssb-statistikk` | Statistisk sentralbyrå | Statistikktabeller via PxWebApi |
| `kartverket-adresser` | Kartverket / Geonorge | Adressesøk og punktsøk |
| `norges-bank-valuta` | Norges Bank | Valutakurser (SDMX) |

## Endepunkter er IKKE verifisert live

Alle endepunkter er dokumentert **fra minne, ikke verifisert live**. Bygget uten kall til
noe API. Sjekk alltid mot den offisielle dokumentasjonen før bruk i produksjon.

## Regler

- Kun offentlige, aggregerte eller bedriftsrelaterte data.
- Ingen oppslag på personer (f.eks. roller/personer i Brreg), ingen persondata.
- Ingen innsending til Altinn eller Skatteetaten.
- Respekter fair use: cache svar, ikke hamre API-ene.

## Struktur

```
skills/<navn>/SKILL.md     # frontmatter: name (== mappenavn), description (<=1024 tegn, starter med "Bruk når")
scripts/validate_skills.py # frontmatter-validator (regler kopiert, ikke avhengig av annet prosjekt)
tests/test_skills.py       # enhetstester; gjør ingen nettverkskall
```

## Test

```
python3 -m unittest discover -s tests -v
```

Ingen eksterne avhengigheter (kun standardbibliotek).
