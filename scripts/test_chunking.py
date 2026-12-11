# scripts/test_chunking.py
#
# Tests the chunking module against our NASA PDF.
#
# It reads every page of the PDF, chunks each page's text separately,
# attaches metadata (source file, page number, chunk ID) to every chunk,
# then prints a summary and a short preview of each chunk.
#
# Usage:
#   py scripts/test_chunking.py
#
# The PDF must already be saved at:
#   data/raw/black_hole_field_guide.pdf

import sys
import os
from pypdf import PdfReader

# ---------------------------------------------------------------------------
# Make Python aware of our src/ package so we can import from it.
# This is needed because we are running the script from the project root,
# not installing the package yet.
# ---------------------------------------------------------------------------
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from blackhole_ai.ingestion.chunker import chunk_text


# --- Configuration ---
PDF_PATH   = os.path.join("data", "raw", "black_hole_field_guide_web.pdf")
CHUNK_SIZE = 1000   # characters per chunk
OVERLAP    = 150    # characters of overlap between consecutive chunks
PREVIEW    = 200    # characters to print as a preview for each chunk


def main():
    # --- Step 1: Check the PDF exists ---
    if not os.path.exists(PDF_PATH):
        print(f"Error: PDF not found at '{PDF_PATH}'")
        print("Place the file at data/raw/black_hole_field_guide.pdf and try again.")
        sys.exit(1)

    # --- Step 2: Open the PDF ---
    try:
        reader = PdfReader(PDF_PATH)
    except Exception as e:
        print(f"Error: Could not open PDF — {e}")
        sys.exit(1)

    total_pages = len(reader.pages)
    source_name = os.path.basename(PDF_PATH)   # just the filename, not the full path

    print(f"Source : {source_name}")
    print(f"Pages  : {total_pages}")
    print("=" * 60)

    # --- Step 3: Extract text and chunk page by page ---
    # We chunk per page (rather than the whole document at once) so that every
    # chunk stays within the boundary of a single page. This makes it easier
    # to attach an accurate page number to each chunk.

    all_chunks = []   # will hold dicts with text + metadata

    for page_num in range(total_pages):
        page      = reader.pages[page_num]
        page_text = page.extract_text()

        # Skip pages with no extractable text (e.g. images, diagrams).
        if not page_text or not page_text.strip():
            print(f"[Page {page_num + 1}] No extractable text — skipping.")
            continue

        # Chunk this page's text using our reusable chunker.
        page_chunks = chunk_text(page_text, chunk_size=CHUNK_SIZE, overlap=OVERLAP)

        # Attach metadata to each chunk.
        for chunk_index, chunk_text_content in enumerate(page_chunks):
            all_chunks.append({
                "chunk_id"  : len(all_chunks),          # global ID across all pages
                "source"    : source_name,
                "page"      : page_num + 1,              # 1-based page number
                "chunk_on_page": chunk_index + 1,        # position within this page
                "text"      : chunk_text_content,
            })

    # --- Step 4: Print a summary ---
    print(f"\nTotal chunks produced: {len(all_chunks)}")
    print("=" * 60)

    # --- Step 5: Print a preview of every chunk ---
    for chunk in all_chunks:
        print(
            f"\nChunk ID : {chunk['chunk_id']}"
            f"  |  Page : {chunk['page']}"
            f"  |  Chunk on page : {chunk['chunk_on_page']}"
            f"  |  Source : {chunk['source']}"
        )
        print(f"Length   : {len(chunk['text'])} characters")

        # Show only the first PREVIEW characters so the output stays readable.
        preview = chunk["text"][:PREVIEW].replace("\n", " ")
        print(f"Preview  : {preview}...")
        print("-" * 60)


if __name__ == "__main__":
    main()
