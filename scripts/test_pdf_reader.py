# scripts/test_pdf_reader.py
#
# A simple script to test that pypdf can read a PDF file.
# It prints the total number of pages and the text from every page.
#
# Usage:
#   py scripts/test_pdf_reader.py path/to/your/file.pdf

import sys                          # lets us read command-line arguments
from pypdf import PdfReader         # the library that reads PDF files


def main():
    # --- Step 1: Check that the user gave us a file path ---
    # sys.argv is a list: [script_name, argument1, argument2, ...]
    # So sys.argv[1] is the first argument the user typed after the script name.
    if len(sys.argv) < 2:
        print("Usage: py scripts/test_pdf_reader.py path/to/your/file.pdf")
        sys.exit(1)                 # exit with code 1 to signal something went wrong

    pdf_path = sys.argv[1]

    # --- Step 2: Try to open and read the PDF ---
    try:
        reader = PdfReader(pdf_path)

        # --- Step 3: Print the total number of pages ---
        total_pages = len(reader.pages)
        print(f"Total pages: {total_pages}")
        print("-" * 40)

        # --- Step 4: Extract and print text from every page ---
        for i in range(total_pages):
            page = reader.pages[i]          # get the page object
            text = page.extract_text()      # pull the raw text off the page

            print(f"--- Page {i + 1} ---")

            # Some PDFs have no selectable text (e.g. scanned images)
            if text and text.strip():
                print(text)
            else:
                print("[No extractable text on this page — it may be a scanned image.]")

            print()                         # blank line between pages

    # --- Step 5: Handle errors gracefully ---
    except FileNotFoundError:
        # The path the user typed does not exist
        print(f"Error: File not found — '{pdf_path}'")
        print("Please check the path and try again.")
        sys.exit(1)

    except Exception as e:
        # Catches corrupt PDFs, permission errors, or anything else unexpected
        print(f"Error: Could not read the PDF — {e}")
        sys.exit(1)


# This block ensures main() only runs when the script is called directly,
# not if another script imports this file.
if __name__ == "__main__":
    main()
