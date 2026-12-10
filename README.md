# GDPR – baza wiedzy dla skilla RODO

About (English)
A structured knowledge base on EU data protection law, built as the source layer for my own AI skill that answers GDPR questions. It contains the GDPR (articles and recitals, checksum-verified against EUR-Lex), the Polish Data Protection Act, over 80 CJEU judgments on the GDPR, 585 decisions of the Polish DPA (UODO) with fines and outcomes, 12 binding EDPB decisions and notes on EDPB guidelines. Texts come only from official sources; case summaries are written in my own words. Content is in Polish. Next stages: soft law, the Digital Omnibus in “old vs new wording” mode, and document-review checklists.
Repozytorium przechowuje źródła prawa ochrony danych osobowych, z których korzysta skill `gdpr-rodo` (instrukcje w [`SKILL.md`](SKILL.md)). Skill odpowiada na pytania prawne na podstawie RODO, prawa polskiego, orzecznictwa TSUE i sądów polskich oraz decyzji organów nadzorczych.

**Etap 1 (bieżący):** odpowiedzi na pytania prawne.
**Etap 2:** soft law (wytyczne EROD/WP29, poradniki UODO), kodeksy postępowania i certyfikacja.
**Etap 3:** zmiany w przygotowaniu (Digital Omnibus) w trybie „stare vs nowe brzmienie”; później moduł sprawdzania dokumentów i checklisty wdrożeniowe.

## Struktura

```
SKILL.md                     instrukcje skilla (format odpowiedzi, kolejność źródeł)
METADANE.md                  konwencja nagłówka (frontmatter) każdego pliku źródłowego
zrodla/
  ue/
    rodo/                    RODO – artykuły i motywy (art-001.md … art-099.md, motywy/)
    akty-wykonawcze/         akty wydane na podstawie RODO + odesłania bez aktu
    inne/                    ePrivacy, dyr. 2016/680, rozp. 2018/1725, rozp. 2025/2518, KPP, TFUE
  pl/
    ustawa-odo-2018/         ustawa o ochronie danych osobowych (art-001.md … art-176.md)
    akty-wykonawcze-uodo/    komunikaty Prezesa UODO (wykaz DPIA), rozporządzenia RM, uchwały o powołaniu Prezesa
    kodeks-pracy/            KP art. 22¹–22³ (dane pracowników, monitoring, kontrola trzeźwości)
    prawo-komunikacji-elektronicznej/  PKE art. 398–400 (marketing, cookies)
    rejestr.md               ustawy sektorowe – rejestr
  orzecznictwo/
    tsue/                    wyroki TSUE: wiodące (pełne noty) + wszystkie na gruncie RODO (rejestr-rodo.md)
    nsa-wsa/                 sygnatury wyroków WSA/NSA w sprawach decyzji UODO (rejestr-uodo.md)
  decyzje-organow/
    pl-uodo/                 decyzje Prezesa UODO (RRRR/…, rejestr.md)
    at-dsb/                  austriacka Datenschutzbehörde
    edpb-art65/              wiążące decyzje EROD
    …                        kolejne organy: kod państwa + skrót organu
  wytyczne/                  soft law (etap 2): edpb/, wp29/, zagraniczne/ – źródła i zasady: wytyczne/ZRODLA.md
  kodeksy-certyfikacja/      kodeksy postępowania, certyfikacja (etap 2)
  zmiany/                    projekty zmian (etap 3)
indeksy/
  artykuly.md                artykuł RODO → orzeczenia, decyzje, wytyczne, akty
  klauzule-otwarte.md        klauzule otwarte RODO → przepisy polskie
  art-011.md                 przykład tezy indeksowej (art. 11)
```

## Stan bazy

| Obszar | Stan |
|---|---|
| Tekst RODO | art. 1–99 (wersja skonsolidowana ze sprostowaniami) i motywy 1–173 – zaimportowane i zweryfikowane sumą kontrolną |
| Akty wykonawcze | rejestr gotowy (przegląd EUR-Lex z 2026-10-08) |
| Wyroki TSUE | 22 wyroki wiodące – pełne noty (sentencja z EUR-Lex, suma SHA-256, kluczowe punkty uzasadnienia); 70 dalszych wyroków na gruncie RODO – noty sygnalizacyjne (teza własna, metadane i SHA-256 sentencji z EUR-Lex, link); razem 92 wyroki RODO w `rejestr-rodo.md` (stan 2026-10-15) |
| Wyroki NSA/WSA | 108 sygnatur w sprawach 84 decyzji UODO ze skutkiem wg portalu UODO – sygnalizacyjnie, bez tekstów (odesłanie do CBOSA) |
| Decyzje organów | UODO – 585 decyzji (metadane: status, kara, rozstrzygnięcie, artykuły RODO, sygnatury wyroków; skróty sentencji 136 decyzji z karą; bez pełnych tekstów); EROD – 12 wiążących decyzji (art. 65, 66 ust. 2) – noty; DSB (AT) – Tesla Sentry; bazy zewnętrzne (CMS, EROD) – tylko przypomnienie |
| Prawo polskie | ustawa o ochronie danych osobowych z 2018 r. – zaimportowana (tekst jednolity 2019 + zmiany z 2026 r.), zweryfikowana sumą kontrolną; komunikat Prezesa UODO – wykaz operacji wymagających DPIA (M.P. 2019 poz. 666); Kodeks pracy art. 22¹–22³ (t.j. 2026) i Prawo komunikacji elektronicznej art. 398–400 – zaimportowane; pozostałe ustawy sektorowe – rejestr |
| Soft law | etap 2 w toku – noty z tezami (numery punktów sprawdzone z PDF) dla 23 dokumentów: 16 wytycznych EROD (w tym 1/2024 i 01/2025 jako projekty), rekomendacje 01/2020, opinia 28/2024, wspólna opinia EROD–EIOD 2/2026, WP29: WP243, WP248, WP251, WP260; organy zagraniczne: przewodnik CNIL o ocenie skutków transferu (TIA, 2025) – nota z tezami i skrótem metodyki, numery stron do potwierdzenia z PDF; pozostałe dokumenty EROD/WP29, raporty CEF, opinie z art. 64, poradniki UODO – lista do sygnalizacji `zrodla/wytyczne/pozostale.md`; źródła i zasady: `zrodla/wytyczne/ZRODLA.md` |
| Kodeksy, certyfikacja | etap 2 |
| Digital Omnibus | notatka o stanie prac |

## Zasady

1. Każdy plik ma nagłówek zgodny z [`METADANE.md`](METADANE.md) – status, daty, źródło URL, powiązane artykuły.
2. Teksty aktów pochodzą wyłącznie ze źródeł urzędowych (EUR-Lex, ISAP/Dziennik Ustaw/api.sejm.gov.pl, CURIA, orzeczenia.uodo.gov.pl, strony organów).
3. Streszczenia orzeczeń i decyzji są pisane własnymi słowami; pole `weryfikacja` mówi, czy zostały sprawdzone z tekstem źródłowym.
4. Nowy dokument = nowy plik + wpis w rejestrze katalogu + wpis w `indeksy/artykuly.md`.
