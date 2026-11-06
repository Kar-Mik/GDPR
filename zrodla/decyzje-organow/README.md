# Decyzje organów nadzorczych

Jeden podkatalog na organ: `kod-państwa-skrót` (np. `pl-uodo`, `at-dsb`, `de-bfdi`, `ie-dpc`, `fr-cnil`). Wiążące decyzje EROD: `edpb-art65`.

Nazwa pliku: `RRRR-MM-DD-krotki-opis.md` (UODO: `RRRR/<sygnatura>-<rok sprawy>.md`). Nagłówek wg `METADANE.md`, dodatkowo pole `kara` (kwota i waluta), gdy nałożono karę.

## Zakres

| Organ | Zakres |
|---|---|
| UODO (PL) | wszystkie decyzje z portalu orzeczenia.uodo.gov.pl – metadane (585, stan 2026-10-08); pełne teksty – do decyzji |
| Organy zagraniczne | selekcja: (1) zagadnienia nierozstrzygnięte przez UODO (dashcamy, Sentry, inteligentne dzwonki, AI), (2) największe kary, (3) decyzje ilustrujące tezy z indeksu |
| EROD – art. 65 i 66 ust. 2 | wszystkie wiążące decyzje (12, stan 2026-10-08) – noty sygnalizacyjne |

## Źródła

- UODO: https://orzeczenia.uodo.gov.pl
- EROD: https://www.edpb.europa.eu
- Bazy zewnętrzne do przeglądania (CMS Enforcement Tracker, rejestry EROD, dsgvo-portal) – nie importujemy, skill tylko o nich przypomina: [`bazy-zewnetrzne.md`](bazy-zewnetrzne.md). Przy dodawaniu pojedynczej decyzji zawsze podać źródło pierwotne (decyzja lub komunikat organu).

## Rejestr

| Organ | Data | Plik | Kara | Artykuły |
|---|---|---|---|---|
| UODO (PL) | 2018–2026 | [rejestr 585 decyzji](pl-uodo/rejestr.md) | 136 decyzji z karą | zob. rejestr |
| EROD | 2020–2026 | [12 wiążących decyzji](edpb-art65/README.md) | zob. rejestr | zob. rejestr |
| DSB (AT) | 2025-09-29 | [Tesla – tryb Sentry](at-dsb/2025-09-29-tesla-sentry.md) | 600 EUR | 2(2)(c), 5(1)(a)(c)(e), 6(1), 12, 13 |
| DPC (IE) | 2024-10-24 | [LinkedIn – reklama behawioralna](ie-dpc/2024-10-24-linkedin.md) | 310 mln EUR | 6(1), 5(1)(a), 13(1)(c), 14(1)(c) |
| DPC (IE) | 2025-05-02 | [TikTok – dostęp z Chin](ie-dpc/2025-05-02-tiktok-transfery-chiny.md) | 530 mln EUR | 46(1), 13(1)(f) |
| AP (NL) | 2024-08-26 | [Uber – transfery do USA](nl-ap/2024-08-26-uber-transfery-usa.md) | 290 mln EUR | 44, 46 |
| AP (NL) | 2024-05-16 | [Clearview AI](nl-ap/2024-05-16-clearview.md) | 30,5 mln EUR | 5, 6(1)(f), 9(1), 12, 14, 15 |
| CNIL (FR) | 2025-09-01 | [Google – Gmail i cookies](fr-cnil/2025-09-01-google-gmail-cookies.md) | 325 mln EUR | (ePrivacy) |
| CNIL (FR) | 2024-01 | [Amazon France Logistique – monitoring pracowników](fr-cnil/2024-01-amazon-france-logistique.md) | 32 mln EUR | do weryfikacji |
| Garante (IT) | 2024-11-02 | [OpenAI – ChatGPT](it-garante/2024-11-02-openai-chatgpt.md) | 15 mln EUR (uchylona przez sąd) | 33, 6, 5(1)(a), 13 |
| Garante (IT) | 2024-11-22 | [Foodinho – riderzy](it-garante/2024-11-22-foodinho-riderzy.md) | 5 mln EUR | 22(3), 9, 88 |
| CNPD (LU) | 2021-07-15 | [Amazon – reklama ukierunkowana](lu-cnpd/2021-07-15-amazon-europe-core.md) | 746 mln EUR (uchylona 2026) | 6(1)(f), 12–15, 21 |
| IMY (SE) | 2023-06-13 | [Spotify – prawo dostępu](se-imy/2023-06-13-spotify-prawo-dostepu.md) | 58 mln SEK | 15, 12 |
| HmbBfDI (DE) | 2020-10-01 | [H&M – profilowanie pracowników](de-hmbbfdi/2020-10-01-hm-pracownicy.md) | ok. 35,3 mln EUR | 5, 6, 9, 88 |
