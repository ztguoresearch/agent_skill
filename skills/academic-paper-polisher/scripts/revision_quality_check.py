#!/usr/bin/env python3
"""
Revision Quality Check Script

Evaluates polished CS/AI/deep-learning manuscripts or sections after revision.
The tool is intentionally structured around human/AI judgment supplied in JSON:
create a template, fill in scores and notes, then generate a report.
"""

import json
from datetime import datetime
from typing import Dict, List


FULL_DIMENSIONS = [
    ("problem_contribution", "Problem, Novelty, and Contribution Clarity"),
    ("method_soundness", "Method Explanation and Technical Soundness"),
    ("experiment_evidence", "Experiment Design and Evidence Quality"),
    ("structure_flow", "Structure and Section Flow"),
    ("paragraph_coherence", "Paragraph Coherence"),
    ("prose_terminology", "Prose Clarity, Terminology, and Notation"),
    ("integrity_reproducibility", "Citation, Result, Reproducibility, and Submission Integrity"),
]

SECTION_DIMENSIONS = [
    ("purpose_clarity", "Section Purpose Clarity"),
    ("technical_content", "Technical Content Development"),
    ("evidence_support", "Evidence, Result, or Citation Support"),
    ("structure_flow", "Structure and Flow"),
    ("prose_style_fit", "Prose, Terminology, and Venue Fit"),
]


def create_full_evaluation_template() -> Dict:
    """Create a full-manuscript revision evaluation template."""
    return {
        "document_type": "full_manuscript",
        "title": "",
        "target_platform": "",
        "revision_level": 3,
        "word_count": 0,
        "evaluation_date": datetime.now().strftime("%Y-%m-%d"),
        "evaluation": {
            key: {
                "score": 0,
                "before_score": 0,
                "notes": "",
            }
            for key, _ in FULL_DIMENSIONS
        },
        "integrity_checks": {
            "unsupported_claims_flagged": False,
            "no_fabricated_citations": False,
            "no_fabricated_results": False,
            "terminology_and_notation_consistent": False,
            "tables_figures_text_consistent": False,
            "datasets_baselines_metrics_clear": False,
            "reproducibility_items_checked": False,
            "intro_experiments_conclusion_aligned": False,
            "revision_memo_complete": False,
        },
        "identified_issues": [],
        "remaining_author_decisions": [],
    }


def create_section_evaluation_template() -> Dict:
    """Create a section-level revision evaluation template."""
    return {
        "document_type": "section",
        "section_type": "",
        "section_title": "",
        "target_platform": "",
        "revision_level": 2,
        "word_count": 0,
        "evaluation_date": datetime.now().strftime("%Y-%m-%d"),
        "evaluation": {
            key: {
                "score": 0,
                "before_score": 0,
                "notes": "",
            }
            for key, _ in SECTION_DIMENSIONS
        },
        "integrity_checks": {
            "unsupported_claims_flagged": False,
            "no_fabricated_citations": False,
            "no_fabricated_results": False,
            "terminology_and_notation_consistent": False,
            "technical_claims_preserved": False,
            "revision_memo_complete": False,
        },
        "identified_issues": [],
        "remaining_author_decisions": [],
    }


def dimensions_for(evaluation: Dict) -> List:
    """Return the scoring dimensions for the evaluation type."""
    if evaluation.get("document_type") == "section":
        return SECTION_DIMENSIONS
    return FULL_DIMENSIONS


def max_score_for(evaluation: Dict) -> int:
    """Return maximum score for the evaluation type."""
    return len(dimensions_for(evaluation)) * 10


def passing_score_for(evaluation: Dict) -> int:
    """Return passing threshold for the evaluation type."""
    return 40 if evaluation.get("document_type") == "section" else 56


def calculate_score(evaluation: Dict) -> Dict:
    """Calculate total score, improvement, and pass/fail status."""
    dims = dimensions_for(evaluation)
    eval_data = evaluation.get("evaluation", {})

    total = 0
    before_total = 0
    before_count = 0

    for key, _ in dims:
        dim = eval_data.get(key, {})
        total += dim.get("score", 0)
        before_score = dim.get("before_score", 0)
        if before_score:
            before_total += before_score
            before_count += 1

    max_score = max_score_for(evaluation)
    passing_score = passing_score_for(evaluation)
    percentage = (total / max_score) * 100 if max_score else 0
    improvement = total - before_total if before_count == len(dims) else None

    if percentage >= 90:
        quality_level = "Excellent"
    elif total >= passing_score:
        quality_level = "Good"
    elif percentage >= 70:
        quality_level = "Borderline"
    else:
        quality_level = "Needs Revision"

    return {
        "total_score": total,
        "max_score": max_score,
        "passing_score": passing_score,
        "percentage": round(percentage, 1),
        "passes": total >= passing_score,
        "quality_level": quality_level,
        "before_total": before_total if before_count == len(dims) else None,
        "improvement": improvement,
    }


def evaluate_integrity(checks: Dict) -> Dict:
    """Evaluate integrity checklist completion."""
    total = len(checks)
    completed = sum(1 for value in checks.values() if value)
    return {
        "completed": completed,
        "total": total,
        "percentage": round((completed / total) * 100, 1) if total else 0,
        "complete": completed == total,
        "missing": [key for key, value in checks.items() if not value],
    }


def identify_weak_dimensions(evaluation: Dict) -> List[Dict]:
    """Identify dimensions scoring below 6/10."""
    weak = []
    eval_data = evaluation.get("evaluation", {})

    for key, name in dimensions_for(evaluation):
        dim = eval_data.get(key, {})
        score = dim.get("score", 0)
        if score < 6:
            severity = "high"
        elif score < 7:
            severity = "medium"
        else:
            continue

        weak.append({
            "key": key,
            "dimension": name,
            "score": score,
            "severity": severity,
            "notes": dim.get("notes", ""),
        })

    return weak


def generate_recommendations(evaluation: Dict) -> List[Dict]:
    """Generate prioritized revision recommendations."""
    recommendations = []
    integrity = evaluate_integrity(evaluation.get("integrity_checks", {}))

    for dim in identify_weak_dimensions(evaluation):
        recommendations.append({
            "priority": dim["severity"],
            "category": dim["dimension"],
            "issue": f"{dim['dimension']} scored {dim['score']}/10",
            "action": dim["notes"] or f"Revise for stronger {dim['dimension'].lower()}.",
        })

    for missing in integrity["missing"]:
        recommendations.append({
            "priority": "high",
            "category": "Integrity Check",
            "issue": missing.replace("_", " ").title(),
            "action": "Complete this check before treating the revision as final.",
        })

    for issue in evaluation.get("identified_issues", []):
        recommendations.append({
            "priority": "high",
            "category": "Specific Issue",
            "issue": issue,
            "action": "Resolve or document this issue in the revision memo.",
        })

    for decision in evaluation.get("remaining_author_decisions", []):
        recommendations.append({
            "priority": "medium",
            "category": "Author Decision",
            "issue": decision,
            "action": "Ask the author to confirm before finalizing.",
        })

    priority_order = {"high": 0, "medium": 1, "low": 2}
    return sorted(recommendations, key=lambda item: priority_order.get(item["priority"], 3))


def validate_evaluation(evaluation: Dict) -> Dict:
    """Validate that an evaluation JSON is complete and properly scored."""
    issues = []
    warnings = []

    if evaluation.get("document_type") not in {"full_manuscript", "section"}:
        issues.append("document_type must be 'full_manuscript' or 'section'")

    eval_data = evaluation.get("evaluation", {})
    for key, name in dimensions_for(evaluation):
        if key not in eval_data:
            issues.append(f"Missing dimension: {key}")
            continue

        score = eval_data[key].get("score", 0)
        if not isinstance(score, int) or score < 1 or score > 10:
            issues.append(f"Invalid score for {name}: {score} (must be 1-10)")

        before_score = eval_data[key].get("before_score", 0)
        if before_score and (not isinstance(before_score, int) or before_score < 1 or before_score > 10):
            issues.append(f"Invalid before_score for {name}: {before_score} (must be 1-10 or 0)")

        if not eval_data[key].get("notes"):
            warnings.append(f"No notes provided for {name}")

    if not evaluation.get("integrity_checks"):
        warnings.append("No integrity checks provided")

    return {
        "valid": len(issues) == 0,
        "issues": issues,
        "warnings": warnings,
    }


def generate_report(evaluation: Dict) -> str:
    """Generate a Markdown revision quality report."""
    score = calculate_score(evaluation)
    integrity = evaluate_integrity(evaluation.get("integrity_checks", {}))
    recommendations = generate_recommendations(evaluation)

    title = evaluation.get("title") or evaluation.get("section_title") or "Untitled"
    doc_type = evaluation.get("document_type", "full_manuscript").replace("_", " ").title()

    report = f"""# Revision Quality Report

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Document Information

- **Type**: {doc_type}
- **Title**: {title}
- **Target platform**: {evaluation.get('target_platform', 'N/A')}
- **Revision level**: {evaluation.get('revision_level', 'N/A')}
- **Word count**: {evaluation.get('word_count', 'N/A')}
- **Evaluation date**: {evaluation.get('evaluation_date', datetime.now().strftime('%Y-%m-%d'))}

## Overall Assessment

- **Score**: {score['total_score']}/{score['max_score']} ({score['percentage']}%)
- **Passing threshold**: {score['passing_score']}/{score['max_score']}
- **Quality level**: {score['quality_level']}
- **Decision**: {'PASS' if score['passes'] and integrity['complete'] else 'REVISE'}
"""

    if score["before_total"] is not None:
        report += f"- **Before score**: {score['before_total']}/{score['max_score']}\n"
        report += f"- **Improvement**: {score['improvement']:+d} points\n"

    report += "\n## Dimension Scores\n\n"

    eval_data = evaluation.get("evaluation", {})
    for key, name in dimensions_for(evaluation):
        dim = eval_data.get(key, {})
        dim_score = dim.get("score", 0)
        icon = "PASS" if dim_score >= 7 else "WATCH" if dim_score >= 6 else "RISK"
        report += f"### {icon}: {name}: {dim_score}/10\n\n"
        report += f"{dim.get('notes', 'No notes provided')}\n\n"

    report += "## Integrity Checks\n\n"
    report += f"- **Completed**: {integrity['completed']}/{integrity['total']} ({integrity['percentage']}%)\n"
    report += f"- **Complete**: {'YES' if integrity['complete'] else 'NO'}\n\n"

    if integrity["missing"]:
        report += "Missing checks:\n\n"
        for item in integrity["missing"]:
            report += f"- {item.replace('_', ' ').title()}\n"
        report += "\n"

    if recommendations:
        report += "## Recommendations\n\n"
        for index, rec in enumerate(recommendations, 1):
            report += f"{index}. **{rec['category']}** ({rec['priority'].upper()})\n"
            report += f"   - Issue: {rec['issue']}\n"
            report += f"   - Action: {rec['action']}\n\n"

    report += "## Final Decision\n\n"
    if score["passes"] and integrity["complete"]:
        report += "PASS: The revision meets the quality gate. Proceed to final proofreading or submission preparation.\n"
    else:
        report += "REVISE: Address high-priority recommendations and incomplete integrity checks before finalizing.\n"

    return report


def save_json(data: Dict, filename: str) -> None:
    """Save JSON data."""
    with open(filename, "w") as handle:
        json.dump(data, handle, indent=2)


def load_json(filename: str) -> Dict:
    """Load JSON data."""
    with open(filename, "r") as handle:
        return json.load(handle)


def main() -> None:
    """Interactive command-line interface."""
    print("=" * 60)
    print("Revision Quality Check Tool")
    print("=" * 60)
    print()
    print("Options:")
    print("1. Create full-manuscript evaluation template")
    print("2. Create section evaluation template")
    print("3. Generate report from evaluation JSON")
    print()

    choice = input("Select option (1-3): ").strip()

    if choice == "1":
        template = create_full_evaluation_template()
        template["title"] = input("Paper title: ").strip()
        template["target_platform"] = input("Target platform: ").strip()
        word_count = input("Word count: ").strip()
        template["word_count"] = int(word_count) if word_count else 0
        filename = input("Save template to [revision_evaluation.json]: ").strip() or "revision_evaluation.json"
        save_json(template, filename)
        print(f"Template saved to {filename}")

    elif choice == "2":
        template = create_section_evaluation_template()
        template["section_type"] = input("Section type: ").strip()
        template["section_title"] = input("Section title: ").strip()
        template["target_platform"] = input("Target platform: ").strip()
        word_count = input("Word count: ").strip()
        template["word_count"] = int(word_count) if word_count else 0
        filename = input("Save template to [section_revision_evaluation.json]: ").strip() or "section_revision_evaluation.json"
        save_json(template, filename)
        print(f"Template saved to {filename}")

    elif choice == "3":
        filename = input("Enter evaluation JSON filename: ").strip()
        try:
            evaluation = load_json(filename)
            validation = validate_evaluation(evaluation)

            if not validation["valid"]:
                print("\nValidation issues:")
                for issue in validation["issues"]:
                    print(f"  - {issue}")
                print("\nFix these issues before generating a report.")
                return

            if validation["warnings"]:
                print("\nWarnings:")
                for warning in validation["warnings"]:
                    print(f"  - {warning}")

            report = generate_report(evaluation)
            print("\n" + report)
            report_filename = filename.replace(".json", "_report.md")
            with open(report_filename, "w") as handle:
                handle.write(report)
            print(f"\nReport saved to {report_filename}")

        except FileNotFoundError:
            print(f"Error: File '{filename}' not found")
        except json.JSONDecodeError:
            print(f"Error: '{filename}' is not valid JSON")

    else:
        print("Invalid option")


if __name__ == "__main__":
    main()
