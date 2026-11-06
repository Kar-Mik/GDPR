#!/usr/bin/env python3
"""Generuje sygnalizacyjne noty wybranych decyzji zagranicznych organów nadzorczych.

Zakres: selekcja (największe kary, zagadnienia nierozstrzygnięte przez UODO), zob.
zrodla/decyzje-organow/README.md. Każda nota podaje źródło, z którego pochodzą fakty;
gdy fakty pochodzą ze źródła wtórnego – status „do weryfikacji” i link do źródła pierwotnego.
Artykuły RODO oznaczone „(przypisanie własne)” nie pochodzą z tekstu decyzji.

Użycie: python3 narzedzia/import_organy_zagraniczne.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "zrodla", "decyzje-organow")
DZIS = "2026-10-15"

# katalog, plik, organ, data, tytuł, kara, artykuły, artykuły_z_decyzji (bool), źródło, źródła pomocnicze,
# weryfikacja, istota (lista), stan w sądzie / po decyzji
D = [
    ("ie-dpc", "2024-10-24-linkedin", "DPC (IE)", "2024-10-24",
     "LinkedIn Ireland – reklama behawioralna bez podstawy prawnej", "310 000 000 EUR",
     ["6(1)", "5(1)(a)", "13(1)(c)", "14(1)(c)"], True,
     "https://www.dataprotection.ie/en/news-media/press-releases/irish-data-protection-commission-fines-linkedin-ireland-eu310-million",
     [], "komunikat DPC (odczyt 2026-10)",
     ["Przetwarzanie danych członków (także pozyskanych od podmiotów trzecich) do analizy behawioralnej i reklamy ukierunkowanej bez ważnej podstawy: zgoda nie była swobodna, wystarczająco poinformowana, konkretna ani jednoznaczna; uzasadniony interes przegrał test wyważenia; podstawa „umowa” nie miała zastosowania.",
      "Naruszenie zasady rzetelności i obowiązków informacyjnych co do podstaw prawnych (art. 13 ust. 1 lit. c, art. 14 ust. 1 lit. c).",
      "Środki: upomnienie, nakaz dostosowania przetwarzania, trzy kary łącznie 310 mln EUR; decyzja po procedurze art. 60."],
     "do sprawdzenia (odwołanie do sądu irlandzkiego)"),
    ("ie-dpc", "2025-05-02-tiktok-transfery-chiny", "DPC (IE)", "2025-05-02",
     "TikTok – zdalny dostęp z Chin do danych użytkowników z EOG", "530 000 000 EUR (485 mln – art. 46 ust. 1; 45 mln – art. 13 ust. 1 lit. f)",
     ["46(1)", "13(1)(f)"], True,
     "https://www.dataprotection.ie/en/news-media/latest-news/irish-data-protection-commission-fines-tiktok-eu530-million-and-orders-corrective-measures-following",
     [], "komunikat DPC (odczyt 2026-10)",
     ["Art. 46 ust. 1: TikTok nie zweryfikował, nie zagwarantował i nie wykazał, że dane użytkowników z EOG, do których zdalnie sięgali pracownicy w Chinach, mają ochronę zasadniczo równoważną unijnej (prawo chińskie, dostęp organów).",
      "Art. 13 ust. 1 lit. f: polityka prywatności z 2021 r. nie wskazywała państw trzecich ani charakteru operacji (zdalny dostęp) – naruszenie 29.07.2020–1.12.2022; polityka z grudnia 2022 r. uznana za zgodną.",
      "Nakaz dostosowania w 6 miesięcy pod rygorem zawieszenia transferów do Chin. Projekt decyzji z art. 60 bez sprzeciwów innych organów (21.02.2025)."],
     "do sprawdzenia (odwołanie); DPC zapowiedziała dalsze działania po informacji, że część danych była przechowywana na serwerach w Chinach"),
    ("nl-ap", "2024-08-26-uber-transfery-usa", "AP (NL)", "2024-08-26",
     "Uber – przekazywanie danych kierowców do USA bez mechanizmu transferu", "290 000 000 EUR",
     ["44", "46"], False,
     "https://www.autoriteitpersoonsgegevens.nl/actueel/ap-legt-uber-boete-op-van-290-miljoen-euro-om-doorgifte-data-chauffeurs-naar-vs",
     ["https://www.njb.nl/nieuws/bestuurlijke-boete-van-290-miljoen-euro-voor-uber-vanwege-delen-chauffeursgegevens/"],
     "do weryfikacji – fakty z NJB (26.08.2024); komunikat i decyzja AP nie zostały odczytane",
     ["Ponad dwa lata Uber przekazywał dane europejskich kierowców (m.in. dokumenty, dane o lokalizacji, w części dane wrażliwe) do centrali w USA, nie stosując od sierpnia 2021 r. standardowych klauzul umownych ani innego narzędzia z rozdziału V – „poważne naruszenie” art. 44 wg AP.",
      "Sprawa z kompleksowej współpracy: skargi kierowców francuskich, AP jako organ wiodący."],
     "Uber zapowiedział sprzeciw (bezwaar); dalszy tok – do sprawdzenia"),
    ("nl-ap", "2024-05-16-clearview", "AP (NL)", "2024-05-16",
     "Clearview AI – baza zdjęć twarzy do rozpoznawania", "30 500 000 EUR + nakazy pod rygorem kar okresowych",
     ["5", "6(1)(f)", "9(1)", "12", "14", "15"], True,
     "https://www.autoriteitpersoonsgegevens.nl",
     ["https://www.loc.gov/item/global-legal-monitor/2024-10-16/netherlands-face-recognition-company-clearview-ai-fined-for-violating-eus-general-data-protection-regulation/"],
     "do weryfikacji – fakty z Global Legal Monitor (Library of Congress, 16.10.2024); decyzja AP nieodczytana; ogłoszenie 3.09.2024",
     ["Pozyskiwanie zdjęć z internetu i tworzenie wzorców biometrycznych bez podstawy prawnej – uzasadniony interes (art. 6 ust. 1 lit. f) nie wchodzi w grę; dane biometryczne objęte zakazem z art. 9 ust. 1.",
      "Brak przejrzystości i informacji (art. 12, 14) oraz nierealizowanie żądań dostępu (art. 12, 15).",
      "Cztery nakazy zaprzestania naruszeń pod rygorem kar okresowych – w praktyce zakaz działalności wobec osób w UE."],
     "do sprawdzenia"),
    ("fr-cnil", "2025-09-01-google-gmail-cookies", "CNIL (FR)", "2025-09-01",
     "Google – reklamy w Gmailu i cookies przy zakładaniu konta", "325 000 000 EUR (Google LLC 200 mln, Google Ireland 125 mln)",
     ["4(11)", "7"], False,
     "https://cnil.fr/en/node/167508",
     ["https://cnil.fr/fr/publicites-inserees-entre-les-courriels-et-cookies-la-cnil-sanctionne-google-dune-amende-de-325"],
     "komunikat CNIL (odczyt 2026-10); podstawa: art. 82 ustawy Informatique et Libertés (cookies) i art. L.34-5 CPCE (marketing e-mail) – przepisy krajowe wdrażające dyrektywę 2002/58, nie RODO; art. RODO – przypisanie własne (standard zgody)",
     ["Reklamy wyświetlane między e-mailami w zakładkach „Promocje” i „Społeczności” Gmaila to marketing bezpośredni drogą elektroniczną – wymaga uprzedniej zgody.",
      "Zgoda na cookies reklamowe przy zakładaniu konta Google nie była swobodna (odmowa trudniejsza niż akceptacja) ani poinformowana (brak informacji, że dostęp do usług zależy od tych cookies). Skala: >74 mln kont; 53 mln odbiorców reklam w Gmailu; uwzględniono wcześniejsze kary z 2020 i 2021 r.",
      "Nakaz w 6 miesięcy pod rygorem 100 000 EUR dziennie dla każdej spółki."],
     "do sprawdzenia (odwołanie do Conseil d'État)"),
    ("fr-cnil", "2024-01-amazon-france-logistique", "CNIL (FR)", "2024-01",
     "Amazon France Logistique – nadmierny monitoring pracowników magazynów", "32 000 000 EUR",
     ["5(1)(c)", "6(1)(f)", "12", "13", "32"], False,
     "https://cnil.fr/en/employee-monitoring-cnil-fined-amazon-france-logistique-eu32-million",
     [],
     "do weryfikacji – kwota i przedmiot z tytułów publikacji CNIL i prasy; komunikatu CNIL nie udało się odczytać; data, numer decyzji i artykuły – do potwierdzenia",
     ["Monitoring pracowników magazynów za pomocą danych ze skanerów (wskaźniki wydajności i bezczynności) uznany za nadmiernie inwazyjny; dotyczył też monitoringu wizyjnego i informowania pracowników (szczegóły do potwierdzenia w decyzji)."],
     "do sprawdzenia"),
    ("it-garante", "2024-11-02-openai-chatgpt", "Garante (IT)", "2024-11-02",
     "OpenAI – ChatGPT (podstawa trenowania, przejrzystość, weryfikacja wieku, naruszenie z 2023 r.)", "15 000 000 EUR + kampania informacyjna (art. 166 ust. 7 Codice)",
     ["33", "6(1)", "5(1)(a)", "12", "13", "8", "24", "25(1)"], False,
     "https://www.garanteprivacy.it/home/docweb/-/docweb-display/print/10085432",
     ["https://www.garanteprivacy.it/garante/doc.jsp?ID=10085455"],
     "komunikat Garante (docweb 10085432, odczyt 2026-10) – decyzja nr 755 z 2.11.2024, komunikat 20.12.2024; artykuły – przypisanie własne wg opisu naruszeń (decyzji nie odczytano)",
     ["Niezgłoszenie naruszenia ochrony danych z 20.03.2023; trenowanie modeli na danych użytkowników bez odpowiedniej podstawy prawnej; naruszenie zasady przejrzystości i obowiązków informacyjnych; brak weryfikacji wieku (dzieci < 13 lat).",
      "Pierwszy nakaz kampanii informacyjnej (6 miesięcy: radio, TV, prasa, internet) o działaniu ChatGPT i prawach do sprzeciwu, sprostowania i usunięcia."],
     "Tribunale di Roma – wyrok nr 4153/2026 (opubl. 18.03.2026) uwzględnił sprzeciw OpenAI (wg komunikatu Garante); decyzja czasowo usunięta ze strony Garante. Wg doniesień prasowych powodem była niewłaściwość Garante po ustanowieniu głównej jednostki OpenAI w Irlandii (15.02.2024) – mechanizm kompleksowej współpracy; do potwierdzenia w wyroku"),
    ("it-garante", "2024-11-22-foodinho-riderzy", "Garante (IT)", "2024-11-22",
     "Foodinho – algorytmy zarządzania pracą dostawców (riderów), biometria, geolokalizacja", "5 000 000 EUR",
     ["22(3)", "5(1)(a)", "13", "9(1)", "88"], False,
     "https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/10074840",
     ["https://www.dottrinalavoro.it/notizie-c/garante-privacy-rider-no-allalgoritmo-incontestabile-dai-lavoratori"],
     "do weryfikacji – fakty z omówienia (dottrinalavoro.it, 25.11.2024) komunikatu Garante; data decyzji i artykuły – przypisanie własne, do potwierdzenia",
     ["Automatyczna dezaktywacja/blokada kont riderów standardowym komunikatem, bez informacji, jak zakwestionować decyzję; automatyczne przydzielanie zleceń i system oceny bez zabezpieczeń (interwencja człowieka, prawo do wyrażenia stanowiska i zakwestionowania).",
      "Udostępnianie danych (w tym geolokalizacji, także poza pracą i przy nieaktywnej aplikacji) podmiotom trzecim bez informacji; zakaz dalszego przetwarzania danych biometrycznych (rozpoznawanie twarzy) do weryfikacji tożsamości.",
      "Nakazy: zmiana komunikatów o dezaktywacji, weryfikacja decyzji algorytmicznych przez przeszkolony personel, ikona aktywnego GPS, wyłączenie GPS w tle."],
     "do sprawdzenia"),
    ("lu-cnpd", "2021-07-15-amazon-europe-core", "CNPD (LU)", "2021-07-15",
     "Amazon Europe Core – reklama ukierunkowana", "746 000 000 EUR (decyzja uchylona w 2026 r.)",
     ["6(1)(f)", "12", "13", "14", "15", "17", "21"], False,
     "https://en.paperjam.lu/article/eu746m-fine-cnpd-decision-against-amazon-overturned",
     ["https://cnpd.public.lu"],
     "do weryfikacji – fakty z Paperjam (wyrok Cour administrative z 12.03.2026); artykuły – przypisanie własne",
     ["Przetwarzanie do reklamy ukierunkowanej nie mogło opierać się na uzasadnionym interesie; naruszenie przejrzystości i praw osób – te ustalenia merytoryczne sądy utrzymały."],
     "Tribunal administratif 18.03.2025 – oddalił skargę Amazon; Cour administrative 12.03.2026 – uchyliła decyzję w całości i przekazała sprawę CNPD: organ nie ocenił winy (umyślność/niedbalstwo – C-807/21 Deutsche Wohnen) i nałożył karę niemal automatycznie, bez rozważenia innych środków; nakazy stały się bezprzedmiotowe (przejście na zgodę)"),
    ("se-imy", "2023-06-13-spotify-prawo-dostepu", "IMY (SE)", "2023-06-13",
     "Spotify – realizacja prawa dostępu", "58 000 000 SEK",
     ["15", "12"], False,
     "https://www.imy.se/nyheter/sanktionsavgift-mot-spotify/",
     [], "komunikat IMY (odczyt 2026-10); artykuły – przypisanie własne (komunikat mówi o prawie dostępu)",
     ["Spotify wydawał dane na żądanie, ale nie wyjaśniał wystarczająco konkretnie, jak i w jakich celach je przetwarza; dane techniczne należy objaśniać także w języku użytkownika, nie tylko po angielsku.",
      "Warstwowy model udostępniania kopii danych dopuszczalny, jeśli użytkownik rozumie zawartość warstw i wie, jak o nie wystąpić. Uchybienia oceniono jako niskiej wagi; decyzja we współpracy z innymi organami UE."],
     "do sprawdzenia"),
    ("de-hmbbfdi", "2020-10-01-hm-pracownicy", "HmbBfDI (DE)", "2020-10-01",
     "H&M – profilowanie pracowników centrum serwisowego w Norymberdze", "ok. 35 300 000 EUR",
     ["5(1)(a)", "5(1)(c)", "6(1)", "9(1)", "88"], False,
     "https://datenschutz-hamburg.de",
     ["https://www.lto.de/recht/nachrichten/n/datenschutzbeauftragter-hamburg-bussgeld-h-und-m-35-millionen-euro"],
     "do weryfikacji – fakty z LTO (1.10.2020); komunikatu HmbBfDI nie odczytano; dokładna kwota i artykuły – do potwierdzenia",
     ["Przełożeni zapisywali szczegóły z życia prywatnego pracowników (urlopy, objawy i diagnozy chorób po „rozmowach powitalnych”, problemy rodzinne, wyznanie) i na bieżąco ich aktywność; dane służyły tworzeniu profili do decyzji kadrowych i były dostępne dla kadry kierowniczej.",
      "Sprawa wyszła na jaw, gdy plik przez błąd był przez chwilę dostępny dla całej firmy. H&M przeprosił i wypłacił pracownikom odszkodowania."],
     "do sprawdzenia"),
]


def main():
    wiersze = []
    for kat, plik, organ, data, tytul, kara, arts, z_dec, zrodlo, pom, weryf, istota, stan in D:
        os.makedirs(os.path.join(OUT, kat), exist_ok=True)
        status = "wydana" if "uchyl" not in stan.lower() else "uchylona"
        pom_txt = "".join(f"\n- źródło pomocnicze: {u}" for u in pom)
        arts_uw = "" if z_dec else "\n\n*Artykuły RODO w nagłówku – przypisanie własne (nie z tekstu decyzji).*"
        tekst = f"""---
id: {kat}-{plik}
typ: decyzja
tytul: "{tytul}"
sygnatura: –
organ: {organ}
data: {data}
status: {status}
podstawa: RODO
artykuly_rodo: [{", ".join(arts)}]
kara: {kara}
zrodlo: {zrodlo}
jezyk_tekstu: pl (nota)
weryfikacja: "{weryf}"
---

# {organ}, {data} – {tytul}

**Kara:** {kara}

## Istota (sygnalizacyjnie)

""" + "\n".join(f"- {x}" for x in istota) + f"""{arts_uw}

## Dalszy tok

{stan}

## Źródła

- {zrodlo}{pom_txt}

Przed powołaniem się na decyzję sprawdź jej tekst i stan w sądzie (zob. też [CMS Enforcement Tracker](../bazy-zewnetrzne.md)).
"""
        with open(os.path.join(OUT, kat, plik + ".md"), "w", encoding="utf-8") as f:
            f.write(tekst)
        wiersze.append(f"| {organ} | {data} | [{tytul}]({kat}/{plik}.md) | {kara.split(' (')[0]} | {', '.join(arts)} |")
    print("\n".join(wiersze))


if __name__ == "__main__":
    main()
