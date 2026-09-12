# Legal boundary grammar, Version 1

Status: **pre-registered before implementation**

This law-neutral grammar was fixed on 2026-08-24 before the chunker was
implemented and before source text at the three named qrel spans was
inspected. The prior experiment and this design already disclosed the qrel
IDs, source IDs, and offsets. The grammar was not derived from their text.

## Shared rules

1. Use Unicode source text exactly as stored. Do not normalize or rewrite it.
2. Recognize a marker only at the start of a line, after optional spaces or
   tabs, and only when whitespace follows the marker.
3. Blank runs of two or more newline characters remain boundaries.
4. A recognized legal marker starts a new unit. The marker belongs to that
   new unit.
5. Empty or whitespace-only units are not indexed.
6. When one legal unit exceeds 1,800 characters, use the frozen control
   fallback: split at the last newline within the limit, or hard-split at the
   limit when no newline exists.
7. Output units remain in source order. Each indexed unit is one exact
   `text[start:end]` slice.

## Legal paragraph markers

The `legal_paragraph` mode recognizes these line-start forms:

- section headings beginning `§`, `Section`, or `Sec.` followed by a number;
- one lowercase letter in parentheses, such as `(a)`;
- an Arabic paragraph number followed by a period, such as `1.`.

Equivalent regular expression, applied with multiline mode:

```text
^[ \t]*(?:(?:§|Section\b|Sec\.)[ \t]+\d|\([a-z]\)[ \t]+|\d+\.[ \t]+)
```

## Legal subparagraph markers

The `legal_subparagraph` mode recognizes every legal-paragraph marker plus:

- an Arabic number in parentheses, such as `(1)`;
- a lowercase Roman numeral in parentheses, such as `(i)`;
- one uppercase letter in parentheses, such as `(A)`;
- an uppercase Roman numeral in parentheses, such as `(I)`.

Equivalent regular expression, applied with multiline mode:

```text
^[ \t]*(?:(?:§|Section\b|Sec\.)[ \t]+\d|\([a-z]\)[ \t]+|\d+\.[ \t]+|\(\d+\)[ \t]+|\([ivxlcdm]+\)[ \t]+|\([A-Z]\)[ \t]+|\([IVXLCDM]+\)[ \t]+)
```

Overlapping alternatives have no precedence effect. Every match creates the
same kind of boundary.

## Separator handling

The `current_1800` control preserves the frozen implementation exactly. That
implementation does not index blank-line separator characters. The two
structured modes may also omit only those blank separator characters. They
must cover every non-separator character exactly once, with no overlap or
reordering. This narrow exception is necessary for exact control parity and
does not remove legal words from candidate text.

The frozen fallback includes the newline when it occurs exactly at character
1,800. One inherited control chunk is therefore 1,801 characters. Structured
chunks do not exceed 1,800 characters. This off-by-one control behavior is
preserved so C0 remains an exact counterfactual.
