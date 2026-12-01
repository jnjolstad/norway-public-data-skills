---
name: brreg-enhetsregisteret
description: Bruk når brukeren spør om et norsk foretaks registrering, organisasjonsnummer, navn, organisasjonsform eller næringskode i Brønnøysundregistrenes Enhetsregister. Kun selskapsdata, ingen personoppslag.
---

# Brreg Enhetsregisteret

> Endepunkter dokumentert **fra minne, ikke verifisert live**.

## Hva å kalle

- Søk på navn: `GET https://data.brreg.no/enhetsregisteret/api/enheter?navn=<søkeord>`
- Oppslag på organisasjonsnummer: `GET https://data.brreg.no/enhetsregisteret/api/enheter/<orgnr>` (9 siffer)

Eksempel (ikke kjørt):
`https://data.brreg.no/enhetsregisteret/api/enheter?navn=Equinor&size=5`

## Lese svar

- Søk returnerer typisk `_embedded.enheter` med liste av treff.
- Nyttige felt (fra minne): `organisasjonsnummer`, `navn`, `organisasjonsform.kode`,
  `forretningsadresse`, `naeringskode1.kode`, `stiftelsesdato`, `konkurs`.
- Tom liste/404 betyr normalt at ingen treff finnes. Ikke gjett et orgnr.

## Rate-limit og fair use

- Rate-limit er ikke verifisert. Hold deg til få kall per sekund og cache svar.
- Bruk orgnr-oppslag når du allerede har orgnr, i stedet for å søke på nytt.

## Må ikke gjøre

- Ingen oppslag på personer, roller eller enkeltpersoners data (roller-endepunktet er ikke en del av denne skillen).
- Ingen masse-innhenting av hele registeret.
- Ingen innsending eller endring i registeret, Altinn eller Skatteetaten.
