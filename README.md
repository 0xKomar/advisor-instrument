# Instrument Advisor

Instrument Advisor to system ekspercki pomagający wybrać instrument muzyczny na podstawie odpowiedzi na pytania. Projekt odtwarza schemat „Instrument Flow Chart” z materiałów laboratoryjnych. Reguły, pytania i rekomendacje znajdują się w CLIPS, a interfejs napisano w Pythonie z użyciem Tkintera i biblioteki clipspy.

## Autorzy

- Igor Komar
- Wiktor Sinkiewicz

## Uruchomienie na Windows

Pobierz plik [InstrumentAdvisor.exe](InstrumentAdvisor.exe) z głównego katalogu repozytorium i uruchom go. Program nie wymaga instalacji Pythona ani dodatkowych plików.

## Uruchomienie ze źródeł

Potrzebny jest Python 3.12 z modułem Tkinter. W systemie Linux może być konieczna instalacja pakietów `python3-tk` i `python3-venv`.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

W systemie Windows aktywuj środowisko poleceniem `.venv\Scripts\activate` w wierszu poleceń lub `.venv\Scripts\Activate.ps1` w PowerShellu.

Po zakończeniu ankiety zamknij okno. Aby rozpocząć ponownie, uruchom program jeszcze raz.

## Budowanie programu

Na systemie, dla którego ma powstać program wykonywalny, zainstaluj zależności i uruchom PyInstaller:

```bash
python -m pip install -r requirements-dev.txt
python -m PyInstaller --noconfirm --clean InstrumentAdvisor.spec
```

Wynik znajduje się w katalogu `dist/InstrumentAdvisor/`. Do uruchomienia potrzebny jest cały katalog, w tym `_internal`. Na Windows główny plik będzie miał nazwę `InstrumentAdvisor.exe`.

## Testy

```bash
python -m unittest discover -s tests -v
```

Testy porównują działanie reguł z transkrypcją schematu w `docs/chart.json`: obejmują 24 pytania, 53 odpowiedzi, 66 pełnych ścieżek i 23 wyniki. Testy okna wymagają środowiska graficznego; test gotowego pakietu wymaga dodatkowej konfiguracji opisanej w `tests/test_executable.py`.

## Struktura

- `app.py` i `gui.py` — uruchomienie i interfejs aplikacji.
- `engine.py` — połączenie interfejsu z silnikiem CLIPS.
- `knowledge/model.clp` — pytania, odpowiedzi i szablony faktów.
- `knowledge/rules.clp` — reguły pytań i rekomendacji.
- `docs/chart.json` — transkrypcja schematu używana w testach.
- `docs/REQUIREMENTS.md` — zestawienie wymagań projektu.
- `tests/` — testy logiki, interfejsu i pakietu.
