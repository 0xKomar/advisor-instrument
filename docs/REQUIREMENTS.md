# Kontrola wymagań eKursów

Źródło: „Wymagania do projektu systemu regułowego [2026]”, moduł 3112254. Poniżej zakres implementacji, nie dodatkowe wymagania.

1. **Modularność**: `gui.py` i `engine.py` nie zawierają pytań, instrumentów ani enumów dziedzinowych. `model.clp` zawiera dane, `rules.clp` logikę. Brak dodatkowych zasobów potrzebnych w aplikacji. Gdyby powstały, wymagane byłoby oddzielenie ich od GUI i CLIPS. Transkrypcja w `docs/chart.json` jest tylko wyrocznią testów, nie bazą aplikacji.
2. **Ograniczone fakty sterujące**: brak numerów kroków i połączeń następnikowych. Jedyny techniczny fakt `active-question` oznacza oczekiwanie na odpowiedź i nie wyznacza dalszej ścieżki.
3. **Kontekst dialogu**: lewa strona każdej reguły pytania sprawdza istniejące odpowiedzi dziedzinowe. Nie ma stałego formularza ani sekwencji pytań sterowanej przez Pythona; nie użyto `salience`.
4. **Spójna reprezentacja**: nazwy symboliczne o czytelnym znaczeniu; ich mapowanie na pełne etykiety jest w `.clp`. Adapter zachowuje `clips.Symbol`, nie wysyła do CLIPS indeksów przycisków. Grupy wieku to oryginalne przedziały wyboru, nie sztuczne kody liczbowe.
5. **Decyzje przedmiotowe wyłącznie w warunkach reguł**: akcje reguł tylko ogłaszają pytanie albo tworzą konkluzję. Brak dziedzinowych `if`, `while` i innych pętli po prawej stronie.
6. **Rozwiązania nie są statycznymi faktami**: stan po `reset` zawiera jedynie opisy pytań. Instrument końcowy jest tworzony przez regułę, nie pobierany z tabeli kandydatów za pomocą filtrowania.
7. **Naturalny wybór**: pytania w źródłowym schemacie mają wzajemnie alternatywne warianty, zatem użyto radiobuttonów. Wielokrotny wybór wymagany byłby tylko dla pytania, którego natura go wymaga; nie dodajemy takiego pytania. Nie ma rozwijanych list.
8. **Postać oddania**: źródła, pliki wykonywalne Linux oraz instrukcja i wersje w README, `requirements.txt`. Przed oddaniem do uzupełnienia pozostają prawdziwi pozostali autorzy i potwierdzenie zgodności systemu odbiorcy. Nie twierdzimy, że pakiet Linux jest pakietem Windows.
9. **Sposób dostarczenia**: preferencja prowadzącego to link do repozytorium; repozytorium `0xKomar/instrument-advisor` jest prywatne, a źródła i pakiet Linux są w wydaniu `v1.0.0`. Przed przekazaniem linku należy zapewnić prowadzącemu dostęp. Alternatywa e-mail wymaga zabezpieczenia archiwum hasłem i szyfrowania nazw plików dla ZIP; prowadzący zaleca inny format. Nie wysyłano pocztą.
10. **Czas**: strona podaje 2 tygodnie realizacji oraz utratę 25% za każdy rozpoczęty tydzień spóźnienia. Folder projektu podaje termin L4: 17 grudnia 2026, 23:59; nie potwierdzono indywidualnego przydziału autorów do L4.

## Ryzyka punktowe zapisane przez prowadzącego
- Modularność: do 50%.
- Fakty sterujące: do 20%.
- Kontekst: do 20%.
- Reprezentacja: do 20%.
- Decyzje w warunkach: do 50%.
- Statyczne rozwiązania: projekt do poprawy.
- Forma odpowiedzi: do 20%.

Nie sumować tych wartości jako jednej liniowej skali punktowej — źródło ich w ten sposób nie definiuje.
