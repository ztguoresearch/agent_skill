# Research Skills Catalog

Use a skill by naming it explicitly, for example: `Use $literature-review-workflow to build an evidence table for ...`.

## Core Research And Nature Skills

| Skill | Function |
| --- | --- |
| `scientific-brainstorming` | Generate and pressure-test scientific hypotheses and research directions. |
| `literature-review` | Conduct a structured literature review and evidence synthesis. |
| `statistical-analysis` | Select, run, interpret, and report statistical analyses. |
| `nature-academic-search` | Search academic sources and organize evidence for Nature-style work. |
| `nature-figure` | Design and refine publication-quality scientific figures. |
| `nature-writing` | Draft Nature-style academic sections and manuscripts. |
| `nature-polishing` | Polish academic prose while preserving meaning and claim strength. |
| `nature-reviewer` | Simulate a rigorous journal reviewer and identify weaknesses. |
| `nature-response` | Draft point-by-point reviewer responses and revision plans. |

## Installed Research Workflow Skills

| Skill | Function |
| --- | --- |
| `literature-review-workflow` | Search DOI/PMID/arXiv/OpenAlex records, download legal OA PDFs, extract text, screen papers, build evidence tables, and draft cited reviews. |
| `paper-novelty-design` | Turn an idea into Problem-Method-Insight claims, expose pseudo-novelty, make claims falsifiable, and map each claim to ablations. |
| `arxiv-digest` | Fetch recent arXiv papers, filter them by research theme, and produce a concise Chinese daily digest. |
| `citation-verifier` | Verify DOI, arXiv, PMID, ISBN, URL, and author-year citations against authoritative sources. |
| `latex-writer` | Draft and compile LaTeX papers, theses, equations, bibliographies, and Beamer presentations. |
| `repro-enforcer` | Package bioinformatics analyses as reproducible Conda, container, Nextflow, Snakemake, and checksum artifacts. |
| `paper-spine` | Run a contribution-first, reviewer-aware, gated workflow for building or rewriting a paper and producing submission artifacts. |

## Academic Research Skills

| Skill | Function |
| --- | --- |
| `academic-deep-research` | Run the Academic Research Skills multi-agent deep-research pipeline, including systematic review and fact-check modes. |
| `academic-paper` | Draft an academic paper from verified research materials with structure and citation controls. |
| `academic-pipeline` | Orchestrate research, writing, integrity checks, peer review, revisions, and finalization. |
| `academic-paper-reviewer` | Review an academic manuscript for technical quality, evidence, integrity, and presentation. |

## Supervisor Skills

| Skill | Function |
| --- | --- |
| `supervisor-deep-research` | Produce survey-grade literature investigations with adversarial search and per-citation verification. |
| `benchmark-paper-template` | Design and structure benchmark papers, datasets, protocols, and evaluation suites. |
| `drawio-reconstruction` | Reconstruct editable Draw.io diagrams from reference figures and verify visual fidelity. |
| `figure-designer` | Plan scientific figures for motivation, method overview, and experimental results. |
| `idea-evaluator` | Evaluate a research idea for novelty, importance, feasibility, and fatal flaws. |
| `intro-drafter` | Draft an evidence-backed paper introduction from research motivation and contributions. |
| `paper-polish` | Polish academic language, remove AI-like phrasing, and calibrate claims without changing meaning. |
| `paper-writer` | Write evidence-gated paper sections or full manuscripts without fabricating claims or citations. |
| `pre-submission-reviewer` | Audit grammar, logic, LaTeX, structure, and submission readiness. |
| `tech-paper-template` | Convert a research idea into a complete technical-paper reasoning and section template. |
| `vibe-research-workflow` | Guide AI-assisted research across coding, figures, experiments, and writing. |

The two upstream repositories both define `deep-research`. Their installed copies are namespaced as `academic-deep-research` and `supervisor-deep-research`; the unmodified sources remain under `upstream-sources/`.

## Dependencies

| Component | Required | Optional |
| --- | --- | --- |
| Instruction-only skills | Codex and network access when external evidence is requested | Scholarly-search MCP servers improve coverage but are not mandatory. |
| `arxiv-digest` | Python 3.9+ standard library and network access to arXiv | No API key, Node.js, or MCP server required. |
| `literature-review-workflow` | Python 3.9+ and network access for OpenAlex/NCBI/public OA endpoints | PyMuPDF, `pypdf`, PyPDF2, or `pdftotext` enables PDF text extraction; no API key required. |
| `paper-spine` | Python 3 for its deterministic gates and helpers | A LaTeX distribution, Pandoc/LibreOffice, and literature MCP tools enable PDF/Word and richer retrieval features. |
| `latex-writer` | A LaTeX distribution when compilation is requested | BibTeX/Biber and journal-specific packages depend on the target template. |
| `drawio-reconstruction` | Python for helper scripts | `Pillow` and Draw.io CLI/Desktop are needed for image comparison and export workflows. |
| `repro-enforcer` | Python 3 and `PyYAML` for the planned generators | Conda, Singularity/Apptainer, Docker, Nextflow, and Snakemake are feature-specific. The upstream skill marks implementation as planned. |
| `citation-verifier` | Network access to Crossref, arXiv, PubMed, Open Library, and cited URLs | No API key or local package is required for normal verification. |

Node.js is not required by the installed research Skills above. No mandatory MCP server or API key is required for their core Skill workflows.

## Archived Projects

These repositories are preserved completely but are not all directly callable Skills:

| Path | Status | Runtime requirements |
| --- | --- | --- |
| `external-tools/Awesome-Auto-Research-Tools` | Curated research-tool list, not a Skill | Python plus `requests` only for its star-update script. |
| `external-tools/Paper-RAG-Agent-with-LangGraph` | Standalone RAG application, not a Skill | Python dependencies in `requirements.txt`; `DEEPSEEK_API_KEY` and `EMBEDDING_API_KEY` are required for its configured models; `ZHIPU_API_KEY` and its MCP endpoint are required only for web search; FAISS is default and Milvus is optional. |
| `external-tools/PaperSpine` | Full upstream project; its Codex Skill is also installed as `paper-spine` | See the `paper-spine` dependency row above. |

`local-research-skills/科研Skills/` is a complete snapshot of `/Users/ztguoresearch/Desktop/Agent_skills/科研Skills` at publication time, including the original archives and local packages.

## Daily Automation

The Codex automation `arxiv` runs daily at 09:00 local time (Asia/Shanghai) and tracks:

- embodied agent / embodied AI
- world model / world action model / WAM
- MoMA / mobile manipulation
- vision-language-action / VLA

It rejects acronym collisions such as VLA astronomy results and saves each report to `arxiv-digest/YYYY-MM-DD.md` in the configured project.
