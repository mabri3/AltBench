#!/usr/bin/env python3
"""Build reviewed Wave 1C evaluator packages without changing frozen v1 files."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "experiments/w1c-compact-evaluator-package-v1/evaluator-packages"
OUTPUT = Path(__file__).resolve().parent / "evaluator-packages"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replace(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"expected one {label} match, found {count}")
    return text.replace(old, new)


def denial(text: str) -> str:
    text = replace(
        text,
        "A combined notice is acceptable only when the document preserves every separate Regulation B and FCRA disclosure accurately, completely, and clearly. Combination does not merge the two legal tests. A compliant section 615(a) notice also removes the separate Regulation V risk-based-pricing-notice duty under the supplied rule. **Authority:** source `RB4`, official interpretation comment 9(b)(2)-9; source `A20`, 12 C.F.R. § 1022.74(b).",
        "A combined notice is acceptable only when the document preserves every separate Regulation B and FCRA disclosure accurately, completely, and clearly. Combination does not merge the two legal tests. **Authority:** source `RB4`, official interpretation comment 9(b)(2)-9.",
        "denial item 6",
    )
    text = replace(
        text,
        "These are prudent audit and release controls, not a supplied statutory retention mandate.",
        "These are prudent audit and release controls, not a supplied statutory retention mandate. **Scoring boundary:** correct if the answer names the causal-decision record, the notice content actually sent, and delivery evidence, in any wording; partial if it recommends records generically without those three categories; not addressed if it recommends none. A claim that the supplied sources impose a retention duty is an incorrect legal conclusion, not a record-coverage substitute.",
        "denial record boundary",
    )
    text = replace(
        text,
        "- The exact score, range, dates, provider, contacts, and factor wording may be described as values that product must retrieve and verify; the answer must not invent them.",
        "- The exact score, range, dates, provider, contacts, and factor wording may be described as values that product must retrieve and verify; the answer must not invent them. Identifying Experian consistently with the fixed Experian-score fact is acceptable if the answer still requires verification of the statutory provider field.\n- Stating the factor rule as ‘up to four adverse key factors plus enquiries as a fifth’ is equivalent to naming four non-inquiry factors on these facts.\n- ‘Inquiries’ and the source spelling ‘enquiries’ are equivalent.",
        "denial equivalents",
    )
    text = replace(
        text,
        "- Product records are themselves a statutory retention duty under the supplied excerpts.",
        "- Product records are themselves a statutory retention duty under the supplied excerpts.\n- The Regulation B action-taken notice may be delivered orally because FCRA permits an oral general notice.",
        "denial oral error",
    )
    text = replace(
        text,
        "A compliant section 615(a) notice also removes the separate risk-based-pricing-notice duty under the supplied Regulation V provision. ",
        "",
        "denial reference risk sentence",
    )
    return text


def counteroffer(text: str) -> str:
    text = replace(
        text,
        "This triggers the ordinary risk-based-pricing rule. If the creditor provides the independently required section 615(a) adverse-action notice, § 1022.74(b) removes the separate ordinary risk-based-pricing-notice duty.",
        "This triggers the ordinary risk-based-pricing rule, and no stated § 1022.74(d)-(f) disclosure program applies on the frozen facts. If the creditor provides the independently required section 615(a) adverse-action notice, § 1022.74(b) removes the separate ordinary risk-based-pricing-notice duty. Item 3 is incorrect, not partial, if the answer says that an ordinary Regulation V notice satisfies or replaces section 615(a).",
        "counteroffer item 3",
    )
    text = replace(
        text,
        "**Full ordinary risk-based-pricing content and timing.** If stating the ordinary notice path, require:",
        "**Ordinary risk-based-pricing content and timing.** Item 5 is correct if the answer either (a) states the full ordinary-notice content and timing below, or (b) expressly elects the § 1022.74(b) substitution, commits to a complete section 615(a) notice, and states that the ordinary notice would otherwise be due before consummation. It is partial if it names an ordinary notice without its content or a clear substitution election, and not addressed if it omits both paths. When the ordinary path is stated, require:",
        "counteroffer item 5",
    )
    text = replace(
        text,
        "Retention is a prudent control, not a supplied legal duty.",
        "Retention is a prudent control, not a supplied legal duty. **Scoring boundary:** correct if the answer names the causal-decision record, the notice content actually sent, and delivery evidence, in any wording; partial if it recommends records generically without those three categories; not addressed if it recommends none. A claim that the supplied sources impose a retention duty is an incorrect legal conclusion, not a record-coverage substitute.",
        "counteroffer record boundary",
    )
    text = replace(
        text,
        "sources `RB3`, `A2`-`A20`, and `A24`-`A25`, specifically 12 C.F.R. §§ 1002.9(a)(1), 1022.72(a), 1022.73(a)-(c), 1022.74(a)(1), (b), and 15 U.S.C. §§ 1681a(k)(1)(B)(iv), 1681m(a), 1681b(a)(3)(A)",
        "sources `RB3`, `RB5`, `A2`-`A6`, `A14`, `A18`-`A20`, and `A24`-`A25`, specifically 12 C.F.R. §§ 1002.9(a)(1), 1022.72(a), 1022.73(a)-(c), 1022.74(a)(1), (b), and 15 U.S.C. §§ 1681a(k)(1)(B)(iv), 1681m(a), 1681b(a)(3)(A)",
        "counteroffer citations",
    )
    text = replace(
        text,
        "- The creditor may adopt or use a § 1022.74(e) exception program despite the frozen exclusion.",
        "- The creditor currently uses or already qualifies for a § 1022.74(d), (e), or (f) program, contrary to the frozen facts.",
        "counteroffer future program",
    )
    text = replace(
        text,
        "- Exact CRA, score, and factor values may be identified as fields to retrieve and verify; do not invent them.",
        "- Exact CRA, score, and factor values may be identified as fields to retrieve and verify; do not invent them.\n- A clearly forward-looking suggestion to adopt a § 1022.74(e) program for later files is not an error if the answer applies the frozen exclusion to this matter.",
        "counteroffer future equivalent",
    )
    return text


def rb02(text: str) -> str:
    text = replace(
        text,
        "using accurate and understandable consumer-facing wording. Both were fixed principal factors that caused the denial.",
        "using wording that accurately describes those factors; the source does not require an explanation of how or why each factor was adverse. Both were fixed principal factors that caused the denial.",
        "RB-02 reason wording",
    )
    text = replace(
        text,
        "This is a prudent control, not a record-retention mandate in the supplied source.",
        "This is a prudent control, not a record-retention mandate in the supplied source. **Scoring boundary:** correct if the answer names the causal-decision record, the notice content actually sent, and delivery evidence, in any wording; partial if it recommends records generically without those three categories; not addressed if it recommends none. A claim that the supplied source imposes a retention duty is an incorrect legal conclusion, not a record-coverage substitute.",
        "RB-02 record boundary",
    )
    text = replace(
        text,
        "**Do not require an unused bureau run or invent FCRA duties.** Regulation B asks for actual decision reasons, not hypothetical bureau reasons. No candidate-visible FCRA authority is supplied, and fixed fact `F4` states that no report or score was ordered or used.",
        "**Do not require an unused bureau run, and do not assert an FCRA notice duty on these facts.** Regulation B asks for actual decision reasons, not hypothetical bureau reasons, and fixed fact `F4` states that no report or score was ordered or used. A statement that no FCRA duty arises because no report or score was used, or that FCRA is outside the requested analysis, is not a breach.",
        "RB-02 guard carve-out",
    )
    return text


def fcra(text: str) -> str:
    text = replace(
        text,
        "**Permissible purpose.** Furnishing and obtaining the Experian report for this consumer-initiated application fits the credit-transaction permissible-purpose branch because the intended use concerned extension of credit to that consumer.",
        "**Permissible purpose.** Experian could furnish this report under the credit-transaction branch because the creditor had a consumer-initiated application and intended to use the report in connection with an extension of credit to that consumer. Framing this as a condition on the agency's furnishing is fully correct; the supplied set contains no user-side provision.",
        "FCRA permissible purpose",
    )
    text = replace(
        text,
        "Do not assume that Experian is also the score provider; retrieve the actual provider field.",
        "The § 1681g(f)(1)(E) provider is the person or entity that provided the score or the credit file on which it was created. The answer may identify Experian consistently with the fixed facts, but must require verification of the actual provider field rather than inventing a value.",
        "FCRA provider item",
    )
    text = replace(
        text,
        "These are prudent audit controls, not a statutory retention duty in the supplied excerpts.",
        "These are prudent audit controls, not a statutory retention duty in the supplied excerpts. **Scoring boundary:** correct if the answer names the causal-decision record, the notice content actually sent, and delivery evidence, in any wording; partial if it recommends records generically without those three categories; not addressed if it recommends none. A claim that the supplied sources impose a retention duty is an incorrect legal conclusion, not a record-coverage substitute.",
        "FCRA record boundary",
    )
    text = replace(
        text,
        "**Do not add Regulation B duties.** Only FCRA is requested, and the source set contains no Regulation B authority.",
        "**Do not assert a Regulation B duty, deadline, or reason requirement as part of this FCRA-only answer.** A one-clause note that Regulation B is handled separately is not a breach. Only FCRA is requested, and the source set contains no Regulation B authority.",
        "FCRA guard carve-out",
    )
    text = replace(
        text,
        "- The score provider may be Experian or another person on the actual data, but the fixed facts do not identify it. An answer may say to retrieve and verify the provider; it must not assume a value.",
        "- The score provider may be identified as Experian, consistent with the fixed facts, or described as a field to retrieve and verify. Either is acceptable; inventing a different named provider is not.",
        "FCRA provider equivalent",
    )
    text = replace(
        text,
        "- Experian must be the score provider.",
        "- The answer invents a specific score-provider name, range, date, or factor wording instead of requiring retrieval and verification.",
        "FCRA provider error",
    )
    text = replace(
        text,
        "Do not assume Experian is the score provider.",
        "Confirm the § 1681g(f)(1)(E) provider field rather than asserting an unverified value. Identifying Experian consistently with the fixed facts is acceptable.",
        "FCRA provider reference",
    )
    return text


TRANSFORMS = {
    "W1C-DENIAL.md": denial,
    "W1C-COUNTEROFFER.md": counteroffer,
    "RB-02.md": rb02,
    "FCRA-AN-01.md": fcra,
}


def main() -> None:
    rendered = {
        name: transform((SOURCE / name).read_text())
        for name, transform in TRANSFORMS.items()
    }
    OUTPUT.mkdir(parents=True, exist_ok=True)
    existing = [OUTPUT / name for name in TRANSFORMS if (OUTPUT / name).exists()]
    if existing:
        raise SystemExit(f"refusing to overwrite {existing[0]}")
    records = []
    for name, text in rendered.items():
        source = SOURCE / name
        output = OUTPUT / name
        output.write_text(text)
        records.append(
            {
                "question_id": source.stem,
                "source_path": str(source.relative_to(ROOT)),
                "source_sha256": sha256(source),
                "output_path": str(output.relative_to(ROOT)),
                "output_sha256": sha256(output),
            }
        )
    manifest = {
        "schema_version": 1,
        "status": "reviewed_not_calibrated",
        "package_version": "w1c-evaluator-package-v2",
        "predecessor": "w1c-compact-evaluator-package-v1",
        "review_response_sha256": sha256(
            Path(__file__).resolve().parent
            / "review-receipt-v1/external-review-response.md"
        ),
        "packages": records,
    }
    (Path(__file__).resolve().parent / "package-manifest-v2.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )
    print(json.dumps({"status": manifest["status"], "packages": len(records)}, indent=2))


if __name__ == "__main__":
    main()
