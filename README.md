# \# RegDoc Assistant

# 

# A small retrieval-augmented generation (RAG) prototype that answers questions about a FINMA circular and shows the passages and pages the answer is based on.

# 

# It is a learning project, not legal advice. Always check the original document.

# 

# \## What it does

# 

# 1\. Reads a PDF and extracts the text page by page.

# 2\. Cuts the text into overlapping chunks (1000 characters, 200 overlap) and remembers the pages of each chunk.

# 3\. Stores the chunks in a local ChromaDB database (default local embedding model, no API cost).

# 4\. For a question, finds the 5 chunks closest in meaning.

# 5\. Asks Claude to answer using only those passages, with citations like \[1].

# 6\. Looks up each citation in the code and prints the file, pages and text of the source.

# 7\. If the passages do not answer the question, Claude is told to say so.

# 

# Document used: FINMA Circular 2023/01 "Operational risks and resilience - banks" (English, 15 pages).

# 

# \## Example

# 

# ```

# python ask.py "Who approves the risk tolerance?"

# ```

# 

# The answer says that the board of directors approves the risk tolerance for operational risk at least once a year, with citations \[1] and \[2], followed by a Sources list with file name, page 5 and the start of each passage.

# 

# A question the document does not cover ("What are the capital requirements for credit risk?") returns:

# 

# ```

# The provided passages do not answer this question.

# ```

# 

# \## Setup (Windows, PowerShell)

# 

# 1\. Install Python 3 (tested with 3.14).

# 2\. Create and activate a virtual environment, then install the libraries:

# &#x20;  ```

# &#x20;  py -m venv venv

# &#x20;  .\\venv\\Scripts\\Activate.ps1

# &#x20;  python -m pip install -r requirements.txt

# &#x20;  ```

# 3\. Create an API key in the Claude Console and store it in an environment variable (then open a new PowerShell window):

# &#x20;  ```

# &#x20;  setx ANTHROPIC\_API\_KEY "your-key"

# &#x20;  ```

# 4\. Download the circular yourself from https://www.finma.ch/en/documentation/circulars/ and save it as `data/finma-rs-2023-01.pdf`. The PDF is not included in this repository.

# 5\. Build the index once:

# &#x20;  ```

# &#x20;  python index\_chunks.py

# &#x20;  ```

# 6\. Ask a question:

# &#x20;  ```

# &#x20;  python ask.py "Who approves the risk tolerance?"

# &#x20;  ```

# 

# The first run of the indexing downloads a small embedding model (about 80 MB) once.

# 

# \## Files

# 

# | File | Purpose |

# |---|---|

# | `extract\_pdf.py` | Extracts text per page and removes the page-marker lines |

# | `chunker.py` | Overlapping chunks that remember their pages |

# | `index\_chunks.py` | Stores the chunks in ChromaDB |

# | `retrieve.py` | Returns the closest chunks for a question |

# | `prompting.py` | The rules and the passages sent to Claude |

# | `citations.py` | Turns \[1], \[2] into file, pages and text |

# | `ask.py` | The command to ask a question |

# | `eval\_set.py`, `run\_eval.py` | 11 test questions and the runner |

# 

# \## Evaluation

# 

# On one run of the 11 tests: \*\*9 of 11 passed\*\*, and all 3 questions the document cannot answer were correctly refused. Run it with `python run\_eval.py` (about 22,500 input tokens per run). Claude's answers vary slightly between runs, so one run is a sample, not a guarantee.

# 

# \## Known limits

# 

# \- \*\*Facts on the cover page can be missed.\*\* The question "When does this circular enter into force?" was not answered, because the cover chunk was not retrieved. The answer is safe (the system says the passages do not answer) but incomplete.

# \- \*\*The search is sensitive to wording.\*\* "What must the institution define as part of the business continuity plan?" failed, while the same question with the document's own abbreviation ("...as part of the BCP?") passed.

# \- \*\*A small distance does not prove the answer exists.\*\* An unrelated question can score closer than a covered one, so the system relies on Claude's instruction to refuse, not on a distance threshold.

# \- \*\*Chunks are cut by character count,\*\* so some start or end in the middle of a word. Footnote numbers are glued to words in the extracted text (for example "Switzerland19").

# \- \*\*Only one document is indexed,\*\* and only the PDF text layer is read (no scanned documents).

# \- \*\*Answers in other languages are translations by the model.\*\* The English original is the authority.

# \- Passages are sent to the Claude API when a question is asked.

# 

# \## Not done

# 

# A web interface, several documents at once, and combining keyword search with search by meaning.

