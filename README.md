# 🔮 README Oracle

README Oracle is a zero-API command line reviewer that scores README files for publish readiness.

![Python](https://img.shields.io/badge/python-3.9+-blue) ![Docs](https://img.shields.io/badge/docs-quality%20score-orange)

## Features
- 100-point README quality score
- Grade output from A to F
- Checks title, install section, usage examples, code blocks, links, license, badges, project structure, and length
- JSON output for CI/CD
- No AI dependency, no external API, no config required

## Quick start
```bash
python readme_oracle.py README.md
python readme_oracle.py /path/to/project
python readme_oracle.py /path/to/project --json
```

## Usage in CI
```bash
python readme_oracle.py . --json > readme-score.json
```

## Example output
```text
🔮 README Oracle
======================================================
File:  README.md
Score: 85/100  Grade: B  Words: 430
------------------------------------------------------
✅ has H1 title                     10 pts
✅ has quick start/install section  15 pts
✅ has usage/examples               15 pts
```

## Project structure
```text
readme-oracle/
├── readme_oracle.py
├── README.md
├── requirements.txt
└── LICENSE
```

## Why it exists
Small projects often fail submission reviews because the README is thin. README Oracle gives an instant checklist so you can fix docs before pushing to GitHub or submitting to a builder programme.

## License
MIT
