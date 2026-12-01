---
name: ssb-statistikk
description: Bruk når brukeren ber om norsk statistikk fra SSB (Statistisk sentralbyrå), f.eks. befolkning, priser eller nøkkeltall, via PxWebApi-tabeller. Kun aggregert statistikk, ingen persondata.
---

# SSB statistikk (PxWebApi)

> Endepunkter dokumentert **fra minne, ikke verifisert live**.

## Hva å kalle

- Tabellmetadata (variabler og koder): `GET https://data.ssb.no/api/v0/no/table/<tabellnr>`
- Hente data: `POST https://data.ssb.no/api/v0/no/table/<tabellnr>` med JSON-spørring.
- Tabellnummer finnes i SSB sitt tabellkatalog. Slå opp metadata først, ikke gjett.

Eksempel på spørring (form fra minne, verifiser variabelnavn i metadata):

```json
{
  "query": [
    {"code": "Region", "selection": {"filter": "item", "values": ["0301"]}}
  ],
  "response": {"format": "json-stat2"}
}
```

## Lese svar

- `json-stat2` gir `dimension`, `value` og `size`. Verdier er flatt nummerert over dimensjonene.
- Bruk metadata-koder, ikke visningsnavn, i spørringen.

## Rate-limit og fair use

- Grenser er ikke verifisert. Antatt grense per minutt og per spørring (cellegrense). Ved 429: vent og prøv igjen senere.
- Hent én tabell én gang, cache lokalt.

## Må ikke gjøre

- Ingen forsøk på å koble statistikk til enkeltpersoner eller identifisere personer.
- Ingen tabeller med små celler for å utlede individdata.
