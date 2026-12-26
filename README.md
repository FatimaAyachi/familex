# FAMILEX AI

A voice assistant in Moroccan Darija for questions about the Moroccan Family Code
(Moudawana), built on the Official Bulletin using OCR, RAG and an AI agent.

**Status:** work in progress.

## Planned features
- Voice questions and answers in Darija
- Reading documents from photos
- Answers that cite the relevant article

## Data sources
Official Bulletin issues 5184, 5859, 6433 and 7008 (place them in `data/raw/`).

## Setup
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
```

## Disclaimer
This tool provides general information and does not replace legal advice.