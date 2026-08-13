# AltBench

AltBench is a local experiment for comparing a direct Raw model answer with a staged legal-assistant workflow. It is designed for in-house product counsel advising a U.S. consumer-lending product team.

## Start the local app

From this repository:

```sh
uv run altbench
```

That command starts the loopback API and Vite interface, then opens the browser. To run them separately while developing:

```sh
uv run uvicorn altbench.api:app --host 127.0.0.1 --port 8765
npm --prefix web run dev
```

If port 5173 is already used by another local app, run `uv run altbench --web-port 5174`.

## Regulation B starter demo

The app opens with this editable starter question:

> We’re launching an automated prequalification flow that uses credit-report and bank-transaction data. If the system declines an applicant or offers a smaller loan than requested, what notices and specific reasons must we provide under Regulation B, and how quickly must we provide them?

It also preloads these editable CFPB sources:

- <https://www.consumerfinance.gov/rules-policy/regulations/1002/9/>
- <https://www.consumerfinance.gov/rules-policy/regulations/1002/2/>

You can change the question, remove either source, add URLs, or add local UTF-8 `.txt` and `.md` text. **Clear** resets only the question and selected sources; it keeps the provider, model, effort, prompts, and harness settings.

Choose a provider, model, effort, and Staged memory strategy, then run both panels. Raw makes one answer call. Staged uses the configured `analyze`, `research`, and `answer` stages and may request bounded source reads or web research. Follow-up messages are sent verbatim to both isolated conversations.

AltBench observes rather than gates: source, search, memory, or intermediate-stage failures are recorded but do not suppress a non-empty final answer. Evaluation begins only after you choose **Evaluate**; it blinds the candidate identities, scores available answers independently, and does not rewrite either answer.

Run artifacts are stored locally under `.altbench/runs/<run-id>/`, including the append-only `events.jsonl` trace and frozen source, prompt, configuration, answer, and judgment artifacts. Do not place credentials in these files.

## Verify

Run the automated checks after installation:

```sh
uv run pytest -q
npm --prefix web run build
```

For the full manual check, use the Regulation B starter to run Raw and Staged, send one follow-up, select **Evaluate**, and inspect the resulting trace.
