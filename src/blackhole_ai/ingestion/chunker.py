# src/blackhole_ai/ingestion/chunker.py
#
# This module splits a long string of text into smaller overlapping chunks.
#
# Why do we chunk?
#   Language models and embedding models have a limit on how much text they can
#   process at once. Chunking breaks a full document into pieces that fit within
#   that limit while keeping enough context in each piece to be useful.
#
# Why overlap?
#   A sentence or idea can straddle the boundary between two chunks. By repeating
#   a small portion of text at the start of the next chunk, we avoid cutting a
#   thought in half and losing meaning.


def chunk_text(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 150,
) -> list[str]:
    """
    Split `text` into a list of overlapping chunks.

    Parameters
    ----------
    text       : The full string of text to split.
    chunk_size : Maximum number of characters in each chunk. Default: 1000.
    overlap    : Number of characters to repeat at the start of the next chunk.
                 Must be smaller than chunk_size. Default: 150.

    Returns
    -------
    A list of non-empty strings, each at most `chunk_size` characters long.
    """

    # --- Validate inputs ---
    if overlap >= chunk_size:
        raise ValueError(
            f"overlap ({overlap}) must be smaller than chunk_size ({chunk_size})."
        )

    if not text or not text.strip():
        # Nothing to chunk — return an empty list rather than crashing.
        return []

    chunks = []

    # `start` is the character index where the current chunk begins.
    start = 0

    while start < len(text):
        # The current chunk runs from `start` to `end`.
        # If we're near the end of the text, `end` is clamped to the text length.
        end = start + chunk_size

        chunk = text[start:end]

        # Only keep the chunk if it contains real content (not just whitespace).
        if chunk.strip():
            chunks.append(chunk)

        # Move `start` forward by (chunk_size - overlap) so the next chunk
        # begins `overlap` characters before the end of the current one.
        start += chunk_size - overlap

    return chunks
