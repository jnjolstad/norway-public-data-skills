---
name: norges-bank-valuta
description: Bruk når brukeren spør om valutakurser, NOK-kurs eller historiske kurser fra Norges Bank, f.eks. EUR/NOK eller USD/NOK, via Norges Banks SDMX-API. Kun offentlige kursdata.
---

# Norges Bank valutakurser

> Endepunkter dokumentert **fra minne, ikke verifisert live**.

## Hva å kalle

- Serie: `GET https://data.norges-bank.no/api/data/EXR/<nøkkel>?format=sdmx-json&lastNObservations=<n>`
- Nøkkel har formen `FREQ.BASE.QUOTE.TYPE`, f.eks. `B.EUR.NOK.SP` (daglig, spot, EUR i NOK).

Eksempel (ikke kjørt):
`https://data.norges-bank.no/api/data/EXR/B.EUR.NOK.SP?format=sdmx-json&lastNObservations=5`

Alternativt for periode: `startPeriod=YYYY-MM-DD&endPeriod=YYYY-MM-DD`.

## Lese svar

- SDMX-JSON: observasjoner ligger under `data.dataSets[0].series` med tidsdimensjon i `structure`.
- Helgedager og helligdager mangler verdier. Det er ikke feil.

## Rate-limit og fair use

- Grenser er ikke verifisert. Hent kun det som trengs og cache kursene.

## Må ikke gjøre

- Ikke bruk kursene som bindende kurs for faktura eller skatt uten å si at de er veiledende.
- Ingen innsending til Altinn eller Skatteetaten.
