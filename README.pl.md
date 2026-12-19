![RGL AI Photo Sort](docs/banner.svg)

# RGL AI Photo Sort

[English](README.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Bramka zgodności dwóch odpowiedzi modelu wizyjnego, wydzielona z klasyfikatora zdjęć sprzętu. Niejednoznaczne lub błędne odpowiedzi nie kwalifikują zdjęcia automatycznie.

![Workflow](docs/flow.svg)

## Uruchomienie

Python 3.9+, biblioteka standardowa. Dwie odpowiedzi modelu wizyjnego należy wygenerować osobno.

    git clone https://github.com/RGL-Ai-Lab/RGL-AI-Photo-Sort.git
    cd RGL-AI-Photo-Sort
    python3 photo_gate.py examples/responses.json

## Ograniczenia

Wyłącznie walidacja i konsensus odpowiedzi, bez inferencji obrazu, wysyłania zdjęć, przenoszenia lub kasowania. Zgodność modeli nie dowodzi poprawności. Niejednoznaczne wyniki wymagają oceny człowieka.

## Testy

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)
