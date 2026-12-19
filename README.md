![RGL AI Photo Sort](docs/banner.svg)

# RGL AI Photo Sort

[Polski](README.pl.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Offline consensus gate derived from RGL's two-pass electronics photo classifier. Validates two structured vision-model responses; uncertain or malformed input never qualifies for automatic selection.

![Workflow](docs/flow.svg)

## Quick start

Python 3.9+; standard library. Generate two independent structured model responses separately.

    git clone https://github.com/RGL-Ai-Lab/RGL-AI-Photo-Sort.git
    cd RGL-AI-Photo-Sort
    python3 photo_gate.py examples/responses.json

## Scope and limitations

Response validation and consensus only; no image inference, upload, file move or deletion. Two matching model responses do not prove accuracy. Use human review for uncertain cases; this is not the full private image sorter.

## Tests

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)
