# FCRA-AN-01 Derived-Neighbor Prompt Loop

Status: **failed setup; no adaptive iteration run**

This bounded process probe tests source-grounded prompt transfer from the FCRA-AN-01 seed. It uses the frozen full-clean packet and existing source identities only. Derived materials are not lawyer-reviewed legal truth.

Version 1 completed question generation and five reference builds, but draft
assembly failed because the selected historical prompt record had no `draft`
field. Version 2 corrected that input. It completed question generation and
four of five reference builds. The fifth reference call produced no completed
output for 979,597 ms and was interrupted. The exact failure is preserved in
`v2/corpus-build-calls-v1.jsonl`. No adaptive Luna answer or Sol Medium judge
call ran.
