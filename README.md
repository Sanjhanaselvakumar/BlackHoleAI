# BLACKHOLE AI

A scientific, citation-grounded Retrieval-Augmented Generation (RAG) assistant that answers questions about black holes using trusted sources including NASA, ESA, Chandra X-ray Observatory, LIGO, and Event Horizon Telescope publications.

---

## What It Does

BLACKHOLE AI lets you ask natural-language questions about black holes and returns answers that are:
- Grounded in real scientific sources (no hallucinations)
- Accompanied by citations linking back to the original paper or article
- Filtered for safety and accuracy before being shown to you

---

## Project Structure

```
THEBLACKHOLEAI/
├── configs/          # App and ingestion configuration files
├── data/
│   ├── manifests/    # Lists of trusted source URLs to ingest
│   ├── raw/          # Downloaded PDFs and HTML pages (not tracked by Git)
│   ├── processed/    # Chunked and cleaned text ready for embedding
│   └── eval/         # Questions used to test the assistant's accuracy
├── scripts/          # One-off command-line scripts (ingest, reindex, evaluate)
├── src/
│   └── blackhole_ai/ # All core Python source code (the RAG pipeline)
├── app/              # Streamlit web UI
├── tests/            # Automated tests
├── docs/decisions/   # Architecture Decision Records (ADRs)
└── reports/          # Evaluation results and metrics
```

---

## Getting Started

> Setup instructions will be added once the RAG pipeline is implemented.

---

## Sources

This assistant only uses content from vetted scientific institutions:
- NASA (nasa.gov)
- ESA (esa.int)
- Chandra X-ray Center (chandra.harvard.edu)
- LIGO Scientific Collaboration (ligo.org)
- Event Horizon Telescope (eventhorizontelescope.org)

---

## Status

🚧 **In development** — project structure created, pipeline not yet implemented.
