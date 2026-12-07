## 🧠 RAG Architecture

BLACKHOLE AI uses a Retrieval-Augmented Generation (RAG) architecture to generate answers grounded in scientific research documents.

### 1. Document Indexing Pipeline

```text
Scientific Sources
       |
       v
Document Ingestion
       |
       v
Text Extraction
       |
       v
Cleaning and Metadata
       |
       v
Document Chunking
       |
       v
Embedding Generation
       |
       v
Vector Database
```

### 2. Query Processing Pipeline

```text
User Question
      |
      v
Query Processing
      |
      v
Semantic Retrieval
      |
      v
Relevant Context
      |
      v
Evidence Validation
      |
      v
LLM Answer Generation
      |
      v
Citation Validation
      |
      v
Final Answer
```

### Planned Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Web Interface | Streamlit |
| RAG Orchestration | LangChain |
| Embedding Models | Sentence Transformers / Hugging Face |
| Vector Database | PostgreSQL + pgvector |
| Document Extraction | PyPDF |
| LLM | Hosted API or local open-weight model |
| Evaluation | Ragas + Pytest |

---

## 🔬 Scientific Research Corpus

The project will use a curated collection of scientific documents and publications from credible astronomy and physics sources.

### Initial Research Sources

| Source / Publication | Research Area | Status |
|---|---|---|
| NASA Black Holes | Fundamental concepts | Planned |
| NASA Black Hole Anatomy | Event horizons and accretion disks | Planned |
| First M87 Event Horizon Telescope Results | Black hole imaging | Planned |
| LIGO GW150914 Publication | Gravitational waves and mergers | Planned |
| Properties of the Binary Black Hole Merger GW150914 | Binary black hole properties | Planned |

### Source Selection Criteria

- Scientific credibility and traceable authorship.
- Clear publication or release information.
- Relevance to black hole research.
- Accessible text or downloadable documents.
- Appropriate reuse and redistribution permissions.

Every ingested document should retain its title, author or organisation, publication date, source URL, document identifier and relevant licensing information.

---

## 📊 Evaluation Framework

BLACKHOLE AI will be evaluated on the quality of retrieval, answer generation, scientific faithfulness and citation accuracy.

### Evaluation Metrics

| Metric | Purpose |
|---|---|
| Context Precision | Measures relevance of retrieved passages |
| Context Recall | Measures whether relevant evidence was retrieved |
| Faithfulness | Measures consistency between answer and retrieved evidence |
| Answer Relevancy | Measures relevance to the user's question |
| Citation Accuracy | Checks whether cited sources support answer claims |
| Refusal Accuracy | Checks behaviour when sufficient evidence is unavailable |

Evaluation will use Ragas, custom Python tests and manually verified reference answers.

### Sample Evaluation Questions

| Question | Expected Behaviour |
|---|---|
| Can light escape a black hole's event horizon? | Explain the event horizon using supporting evidence |
| What is an accretion disk? | Provide a scientifically grounded explanation |
| What was GW150914? | Explain the binary black hole merger observation |
| What did the EHT observe in M87? | Explain the observed emission ring and black hole shadow |
| What happens inside a black hole's singularity? | Acknowledge unresolved scientific questions |

---

## 🧪 Success and Failure Analysis

The system will be tested against both successful and unsuccessful retrieval and generation scenarios.

### Success Cases

- Relevant scientific passages are retrieved.
- Answers accurately represent retrieved evidence.
- Citations point to the correct research sources.
- The system handles scientific uncertainty appropriately.
- The assistant refuses unsupported claims.

### Failure Cases

- Irrelevant passages are retrieved.
- Relevant scientific evidence is missed.
- Generated answers contradict retrieved documents.
- Citations do not support the associated claims.
- The model generates unsupported scientific explanations instead of refusing.

### Experiment Tracking

Each evaluation run will record:

- Test ID
- User question
- Expected answer
- Retrieved document references
- Generated answer
- Citation verification result
- Pass / Fail
- Failure category
- Corrective action

No performance scores or success rates will be published until experiments have actually been conducted.

---

## 📈 Research and Evaluation Reports

The following reports will be maintained as the project develops:

1. **Corpus Report:** Sources, document metadata and collection statistics.
2. **Retrieval Evaluation Report:** Retrieval quality and missed evidence.
3. **Generation Evaluation Report:** Answer faithfulness and relevance.
4. **Citation Validation Report:** Citation correctness and traceability.
5. **Failure Analysis Report:** Hallucinations, retrieval failures and incorrect refusals.
6. **Experiment Comparison Report:** Performance changes across configurations.

The reports will document actual experiments, findings, limitations and improvements.

---

## ⚠️ Scientific Reliability

BLACKHOLE AI is designed to distinguish between:

- Established scientific observations.
- Widely accepted theoretical models.
- Theoretical predictions.
- Unresolved scientific questions.

The assistant should not present hypotheses or unresolved questions as established facts.

**Project principle: Evidence before answers.**