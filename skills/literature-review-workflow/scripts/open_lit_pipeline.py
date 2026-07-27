#!/usr/bin/env python3
"""Open literature retrieval helper for literature-review-workflow.

The script uses structured open metadata and legal OA locations. It does not
attempt to bypass access controls.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import textwrap
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Iterable


USER_AGENT = "literature-review-workflow/1.0 (mailto optional; legal OA only)"


EVIDENCE_COLUMNS = [
    "record_id",
    "cite_key",
    "title",
    "year",
    "journal",
    "doi",
    "pmid",
    "status_keep_exclude",
    "screening_reason",
    "study_type",
    "population_dataset",
    "method_intervention",
    "comparator",
    "outcome_metric",
    "key_findings",
    "limitations",
    "relevance_to_review",
    "evidence_strength",
    "notes",
    "pdf_path",
    "text_path",
]


@dataclass
class Record:
    record_id: str
    source: str
    title: str = ""
    year: str = ""
    journal: str = ""
    doi: str = ""
    pmid: str = ""
    pmcid: str = ""
    authors: str = ""
    type: str = ""
    cited_by_count: int | None = None
    is_oa: bool | None = None
    oa_status: str = ""
    oa_url: str = ""
    pdf_url: str = ""
    landing_page_url: str = ""
    abstract: str = ""
    concepts: str = ""
    pdf_path: str = ""
    text_path: str = ""
    retrieval_status: str = ""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Search open metadata, find legal OA PDFs, extract text, and create review tables."
    )
    parser.add_argument("--query", action="append", default=[], help="OpenAlex search query. Repeatable.")
    parser.add_argument("--doi", action="append", default=[], help="DOI to resolve. Repeatable.")
    parser.add_argument("--pmid", action="append", default=[], help="PMID to resolve. Repeatable.")
    parser.add_argument("--doi-file", help="Text file with one DOI per line.")
    parser.add_argument("--pmid-file", help="Text file with one PMID per line.")
    parser.add_argument("--max-results", type=int, default=25, help="Maximum results per query.")
    parser.add_argument("--outdir", default="output/lit-review", help="Output directory.")
    parser.add_argument("--mailto", help="Contact email appended to OpenAlex requests.")
    parser.add_argument("--download-pdf", action="store_true", help="Download legal OA PDFs when a PDF URL is present.")
    parser.add_argument("--extract-text", action="store_true", help="Extract text from downloaded PDFs if a parser is installed.")
    parser.add_argument("--sleep", type=float, default=0.2, help="Delay between API requests in seconds.")
    parser.add_argument("--demo", action="store_true", help="Write a small offline demo package without network.")
    return parser.parse_args()


def read_lines(path: str | None) -> list[str]:
    if not path:
        return []
    values: list[str] = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            values.append(line)
    return values


def normalize_doi(value: str) -> str:
    value = value.strip()
    value = re.sub(r"^https?://(dx\.)?doi\.org/", "", value, flags=re.I)
    value = re.sub(r"^doi:\s*", "", value, flags=re.I)
    return value.strip().rstrip(".")


def normalize_pmid(value: str) -> str:
    match = re.search(r"\d+", value)
    return match.group(0) if match else value.strip()


def request_json(url: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def reconstruct_abstract(index: dict[str, list[int]] | None) -> str:
    if not index:
        return ""
    positions: list[tuple[int, str]] = []
    for word, offsets in index.items():
        for offset in offsets:
            positions.append((offset, word))
    return " ".join(word for _, word in sorted(positions))


def first_author(authorships: list[dict[str, Any]]) -> str:
    if not authorships:
        return ""
    author = authorships[0].get("author") or {}
    return author.get("display_name", "")


def author_list(authorships: list[dict[str, Any]], limit: int = 8) -> str:
    names = [(a.get("author") or {}).get("display_name", "") for a in authorships]
    names = [name for name in names if name]
    if len(names) > limit:
        return "; ".join(names[:limit]) + "; et al."
    return "; ".join(names)


def external_id(work: dict[str, Any], key: str) -> str:
    ids = work.get("ids") or {}
    value = ids.get(key) or ""
    if key == "doi":
        return normalize_doi(value)
    if key == "pmid":
        return normalize_pmid(value)
    if key == "pmcid":
        return value.rsplit("/", 1)[-1]
    return value


def map_openalex_work(work: dict[str, Any], record_id: str) -> Record:
    primary_location = work.get("primary_location") or {}
    best_oa = work.get("best_oa_location") or {}
    open_access = work.get("open_access") or {}
    source = (primary_location.get("source") or best_oa.get("source") or {})
    concepts = [c.get("display_name", "") for c in work.get("concepts", [])[:8]]
    pdf_url = best_oa.get("pdf_url") or primary_location.get("pdf_url") or ""
    landing = best_oa.get("landing_page_url") or primary_location.get("landing_page_url") or work.get("doi") or work.get("id") or ""
    return Record(
        record_id=record_id,
        source="openalex",
        title=work.get("display_name") or "",
        year=str(work.get("publication_year") or ""),
        journal=source.get("display_name") or "",
        doi=external_id(work, "doi"),
        pmid=external_id(work, "pmid"),
        pmcid=external_id(work, "pmcid"),
        authors=author_list(work.get("authorships") or []),
        type=work.get("type") or "",
        cited_by_count=work.get("cited_by_count"),
        is_oa=open_access.get("is_oa"),
        oa_status=open_access.get("oa_status") or "",
        oa_url=open_access.get("oa_url") or "",
        pdf_url=pdf_url or "",
        landing_page_url=landing,
        abstract=reconstruct_abstract(work.get("abstract_inverted_index")),
        concepts="; ".join([c for c in concepts if c]),
        retrieval_status="metadata",
    )


def openalex_params(mailto: str | None) -> dict[str, str]:
    return {"mailto": mailto} if mailto else {}


def fetch_by_doi(doi: str, mailto: str | None) -> dict[str, Any] | None:
    encoded = urllib.parse.quote(f"https://doi.org/{normalize_doi(doi)}", safe="")
    try:
        return request_json(f"https://api.openalex.org/works/{encoded}", openalex_params(mailto))
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def fetch_by_pmid(pmid: str, mailto: str | None) -> dict[str, Any] | None:
    filters = {"filter": f"ids.pmid:{normalize_pmid(pmid)}"}
    filters.update(openalex_params(mailto))
    data = request_json("https://api.openalex.org/works", filters)
    results = data.get("results") or []
    return results[0] if results else None


def search_openalex(query: str, max_results: int, mailto: str | None) -> list[dict[str, Any]]:
    params: dict[str, Any] = {
        "search": query,
        "per-page": max(1, min(max_results, 200)),
        "sort": "relevance_score:desc",
    }
    params.update(openalex_params(mailto))
    data = request_json("https://api.openalex.org/works", params)
    return data.get("results") or []


def dedupe(records: Iterable[Record]) -> list[Record]:
    seen: set[str] = set()
    output: list[Record] = []
    for record in records:
        keys = []
        if record.doi:
            keys.append(f"doi:{record.doi.lower()}")
        if record.pmid:
            keys.append(f"pmid:{record.pmid}")
        title_key = re.sub(r"\W+", "", record.title.lower())
        if title_key:
            keys.append(f"title:{title_key}:{record.year}")
        if any(key in seen for key in keys):
            continue
        seen.update(keys)
        output.append(record)
    for index, record in enumerate(output, start=1):
        record.record_id = f"R{index:04d}"
    return output


def safe_filename(text: str, limit: int = 120) -> str:
    text = re.sub(r"[\\/:*?\"<>|]+", "_", text)
    text = re.sub(r"\s+", "_", text).strip("_")
    return (text[:limit] or "paper").strip("_")


def cite_key(record: Record) -> str:
    first = record.authors.split(";")[0].strip() if record.authors else "Unknown"
    last = first.split()[-1] if first else "Unknown"
    year = record.year or "nd"
    return safe_filename(f"{last}{year}", 60)


def download_pdf(record: Record, pdf_dir: Path) -> str:
    if not record.pdf_url:
        return ""
    pdf_dir.mkdir(parents=True, exist_ok=True)
    base = safe_filename(f"{record.year}_{cite_key(record)}_{record.title}", 140)
    path = pdf_dir / f"{record.record_id}_{base}.pdf"
    request = urllib.request.Request(record.pdf_url, headers={"User-Agent": USER_AGENT, "Accept": "application/pdf,*/*"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read()
            content_type = response.headers.get("Content-Type", "")
        if not (data.startswith(b"%PDF") or "pdf" in content_type.lower()):
            return ""
        path.write_bytes(data)
        return str(path)
    except (urllib.error.URLError, TimeoutError, OSError):
        return ""


def extract_pdf_text(pdf_path: str, text_dir: Path, record_id: str) -> str:
    if not pdf_path:
        return ""
    text_dir.mkdir(parents=True, exist_ok=True)
    out_path = text_dir / f"{record_id}.txt"
    try:
        import fitz  # type: ignore

        with fitz.open(pdf_path) as doc:
            text = "\n\n".join(page.get_text("text") for page in doc)
        out_path.write_text(text, encoding="utf-8")
        return str(out_path)
    except Exception:
        pass
    for module_name in ("pypdf", "PyPDF2"):
        try:
            module = __import__(module_name)
            reader = module.PdfReader(pdf_path)
            text = "\n\n".join((page.extract_text() or "") for page in reader.pages)
            out_path.write_text(text, encoding="utf-8")
            return str(out_path)
        except Exception:
            continue
    return ""


def write_json(path: Path, records: list[Record]) -> None:
    path.write_text(json.dumps([asdict(r) for r in records], ensure_ascii=False, indent=2), encoding="utf-8")


def write_screening(path: Path, records: list[Record]) -> None:
    columns = [
        "record_id",
        "title",
        "year",
        "journal",
        "doi",
        "pmid",
        "pmcid",
        "authors",
        "type",
        "is_oa",
        "oa_status",
        "pdf_url",
        "landing_page_url",
        "abstract",
        "screening_decision",
        "screening_reason",
    ]
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for record in records:
            row = asdict(record)
            row["screening_decision"] = ""
            row["screening_reason"] = ""
            writer.writerow({column: row.get(column, "") for column in columns})


def write_evidence_table(path: Path, records: list[Record]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=EVIDENCE_COLUMNS)
        writer.writeheader()
        for record in records:
            writer.writerow(
                {
                    "record_id": record.record_id,
                    "cite_key": cite_key(record),
                    "title": record.title,
                    "year": record.year,
                    "journal": record.journal,
                    "doi": record.doi,
                    "pmid": record.pmid,
                    "pdf_path": record.pdf_path,
                    "text_path": record.text_path,
                }
            )


def write_report(path: Path, records: list[Record], args: argparse.Namespace) -> None:
    pdf_count = sum(1 for record in records if record.pdf_path)
    text_count = sum(1 for record in records if record.text_path)
    oa_count = sum(1 for record in records if record.is_oa)
    body = f"""# Literature Review Retrieval Report

Search date: {time.strftime('%Y-%m-%d')}

## Inputs

- Queries: {args.query or 'none'}
- DOI count: {len(args.doi) + len(read_lines(args.doi_file))}
- PMID count: {len(args.pmid) + len(read_lines(args.pmid_file))}
- Demo mode: {args.demo}

## Outputs

- Records: {len(records)}
- Open-access records: {oa_count}
- PDFs downloaded: {pdf_count}
- Text files extracted: {text_count}

## Files

- `metadata.json`
- `screening.csv`
- `evidence_table.csv`
- `pdfs/`
- `text/`

## Next steps

1. Screen `screening.csv` and mark include/maybe/exclude.
2. Deep-read included papers and fill `evidence_table.csv`.
3. Draft `review_draft.md` from evidence-table claims and citation anchors.
4. Label inaccessible or metadata-only papers conservatively.
"""
    path.write_text(body, encoding="utf-8")


def demo_records() -> list[Record]:
    return [
        Record(
            record_id="R0001",
            source="demo",
            title="Example open-access paper for review workflow",
            year="2024",
            journal="Demo Journal",
            doi="10.0000/demo.1",
            pmid="12345678",
            authors="Smith A; Chen B",
            type="journal-article",
            is_oa=True,
            oa_status="gold",
            abstract="This offline demo record validates table generation without network access.",
            retrieval_status="demo",
        )
    ]


def main() -> int:
    args = parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    records: list[Record] = []
    if args.demo:
        records = demo_records()
    else:
        dois = [normalize_doi(value) for value in args.doi + read_lines(args.doi_file)]
        pmids = [normalize_pmid(value) for value in args.pmid + read_lines(args.pmid_file)]
        counter = 1
        for doi in dois:
            work = fetch_by_doi(doi, args.mailto)
            if work:
                records.append(map_openalex_work(work, f"R{counter:04d}"))
                counter += 1
            time.sleep(args.sleep)
        for pmid in pmids:
            work = fetch_by_pmid(pmid, args.mailto)
            if work:
                records.append(map_openalex_work(work, f"R{counter:04d}"))
                counter += 1
            time.sleep(args.sleep)
        for query in args.query:
            for work in search_openalex(query, args.max_results, args.mailto):
                records.append(map_openalex_work(work, f"R{counter:04d}"))
                counter += 1
            time.sleep(args.sleep)

    records = dedupe(records)

    if args.download_pdf:
        pdf_dir = outdir / "pdfs"
        for record in records:
            record.pdf_path = download_pdf(record, pdf_dir)
            if record.pdf_path:
                record.retrieval_status = "pdf_downloaded"
            time.sleep(args.sleep)

    if args.extract_text:
        text_dir = outdir / "text"
        for record in records:
            if record.pdf_path:
                record.text_path = extract_pdf_text(record.pdf_path, text_dir, record.record_id)
                if record.text_path:
                    record.retrieval_status = "text_extracted"

    write_json(outdir / "metadata.json", records)
    write_screening(outdir / "screening.csv", records)
    write_evidence_table(outdir / "evidence_table.csv", records)
    write_report(outdir / "report.md", records, args)

    print(
        textwrap.dedent(
            f"""
            Wrote literature review package:
              {outdir}
            Records: {len(records)}
            PDFs downloaded: {sum(1 for record in records if record.pdf_path)}
            Text extracted: {sum(1 for record in records if record.text_path)}
            """
        ).strip()
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
