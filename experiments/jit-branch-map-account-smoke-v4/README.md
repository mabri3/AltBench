# JIT branch-map handoff repair account rerun

Status: **complete; invalid map; handoff repair untested**

This version changes only the map-to-revision contract. It uses a JIT-specific
revision prompt and labels the artifact `EXACT JIT BRANCH MAP`. It runs one
Luna map, one Luna revision, and one absolute Sol score of the new final. It
does not generate or score another answer.

The map call returned non-empty but reference-invalid JSON. No revision or Sol
call ran. Read `results-v1.md` for the preserved result.
