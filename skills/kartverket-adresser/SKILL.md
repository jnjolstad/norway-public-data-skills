---
name: kartverket-adresser
description: Bruk når brukeren trenger å slå opp, validere eller normalisere norske adresser, eller finne nærmeste adresse til koordinater, via Kartverkets adresse-API hos Geonorge. Kun offentlige adresser.
---

# Kartverket adresser (Geonorge)

> Endepunkter dokumentert **fra minne, ikke verifisert live**.

## Hva å kalle

- Adressesøk: `GET https://ws.geonorge.no/adresser/v1/sok?sok=<adressetekst>&treffPerSide=5`
- Punktsøk (nærmeste adresser): `GET https://ws.geonorge.no/adresser/v1/punktsok?lat=<lat>&lon=<lon>&radius=<meter>`

Eksempel (ikke kjørt):
`https://ws.geonorge.no/adresser/v1/sok?sok=Storgata%201%20Oslo&treffPerSide=5`

## Lese svar

- Søk returnerer `adresser` (liste). Nyttige felt (fra minne): `adressetekst`, `postnummer`,
  `poststed`, `kommunenavn`, `representasjonspunkt` (`lat`, `lon`).
- Tomt resultat er normalt for ukjente adresser. Ikke fyll inn postnummer selv.

## Rate-limit og fair use

- Grenser er ikke verifisert. Bruk rimelig pause mellom kall og cache.
- For batch-normalisering: dedupliser adresser først.

## Må ikke gjøre

- Ingen oppslag på en bestemt persons bosted eller adresse knyttet til navn.
- Ingen bulk-nedlasting eller scraping av hele adressedatasettet via dette API-et.
