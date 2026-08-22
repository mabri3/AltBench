# Higher-Deliberation Five-Arm Synthesis, Version 1

This directory combines the successful higher-deliberation lanes without changing their frozen artifacts.

- Luna: `chatgpt / gpt-5.6-luna / xhigh`
- Gemini: `antigravity / gemini-3.6-flash-high / high`
- DeepSeek: `deepseek / deepseek-v4-flash / max`, with thinking enabled
- Judge: unchanged `chatgpt / gpt-5.6-sol / medium`

The Luna comparison isolates effort. Gemini changes both model version and effort. DeepSeek changes both provider path and effort.

Run:

```bash
uv run python experiments/focused-specialists-five-arm-high-deliberation-synthesis-v1/analyze_combined_v1.py
```
