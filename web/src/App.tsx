import { ChangeEvent, FormEvent, useEffect, useMemo, useState } from "react";
import { api } from "./api";
import type { Arm, ArmSnapshot, BootstrapData, ModelChoice, PromptFiles, ResourceMetrics, RunSnapshot, SourceInput } from "./types";

type EditorTab = keyof PromptFiles;
const tabs: Array<[EditorTab, string, string]> = [
  ["core", "Core", "Markdown"], ["analyze", "Analyze", "Markdown"],
  ["research", "Research", "Markdown"], ["judge", "Judge", "Markdown"],
  ["harness", "Harness", "TOML"],
];
const dimensions = ["legal_accuracy", "material_issue_coverage", "practical_usefulness_actionability", "source_support_traceability", "communication_quality"];
const label = (value: string) => value.replaceAll("_", " ");
const sourceKey = (source: SourceInput) => `${source.kind}:${source.name ?? ""}:${source.value}`;

function resourceText(arm: ArmSnapshot) {
  const bits = [`${arm.calls} call${arm.calls === 1 ? "" : "s"}`, `${(arm.latency_ms / 1000).toFixed(1)}s`];
  if (arm.tokens != null) bits.push(`${arm.tokens.toLocaleString()} tokens`);
  if (arm.cost != null) bits.push(`$${arm.cost.toFixed(4)}`);
  return bits.join(" · ");
}

function incrementalResourceText(metrics: ResourceMetrics | undefined) {
  if (!metrics) return "";
  const bits = [`${metrics.calls} call${metrics.calls === 1 ? "" : "s"}`, `${(metrics.latency_ms / 1000).toFixed(1)}s`];
  if (metrics.tokens != null) bits.push(`${metrics.tokens.toLocaleString()} tokens`);
  if (metrics.cost != null) bits.push(`$${metrics.cost.toFixed(4)}`);
  return bits.join(" · ");
}

function ArmPanel({ arm, snapshot }: { arm: Arm; snapshot: ArmSnapshot }) {
  return <section className={`arm-panel ${arm}`}>
    <header><div><h2>{arm === "raw" ? "Raw" : "Staged"}</h2><p>{arm === "raw" ? "One answer call" : "Analyze · Research · Answer"}</p></div><span className={`status ${snapshot.status}`}>{label(snapshot.status)}</span></header>
    <div className="messages">
      {snapshot.messages.map((message, index) => <article className={`message ${message.role}`} key={index}><small>{message.role === "assistant" ? "Assistant" : "You"}</small><p>{message.content}</p></article>)}
      {!snapshot.messages.length && <p className="empty">Waiting for this arm to begin.</p>}
    </div>
    <footer><span>{resourceText(snapshot)}</span>{snapshot.diagnostics.length > 0 && <details><summary>{snapshot.diagnostics.length} diagnostic{snapshot.diagnostics.length === 1 ? "" : "s"}</summary><ul>{snapshot.diagnostics.map((diagnostic, index) => <li key={index}>{diagnostic}</li>)}</ul></details>}</footer>
  </section>;
}

export default function App() {
  const [bootstrap, setBootstrap] = useState<BootstrapData | null>(null);
  const [question, setQuestion] = useState("");
  const [sources, setSources] = useState<SourceInput[]>([]);
  const [model, setModel] = useState<ModelChoice>({ provider: "", model: "", effort: "default" });
  const [prompts, setPrompts] = useState<PromptFiles | null>(null);
  const [promptBaseline, setPromptBaseline] = useState<PromptFiles | null>(null);
  const [tab, setTab] = useState<EditorTab>("core");
  const [run, setRun] = useState<RunSnapshot | null>(null);
  const [url, setUrl] = useState("");
  const [followUp, setFollowUp] = useState("");
  const [notice, setNotice] = useState("Loading AltBench…");
  const [busy, setBusy] = useState(false);

  const provider = useMemo(() => bootstrap?.providers.find((item) => item.name === model.provider), [bootstrap, model.provider]);
  const inFlight = run?.action_running === true || run?.evaluation.status === "running";

  useEffect(() => {
    api.bootstrap().then((data) => {
      setBootstrap(data); setQuestion(data.question); setSources(data.sources); setModel(data.model); setPrompts(data.prompts); setPromptBaseline(data.prompts); setNotice("");
    }).catch((error: unknown) => setNotice(`Could not load the local API: ${error instanceof Error ? error.message : String(error)}`));
  }, []);

  useEffect(() => {
    if (!run || !inFlight) return;
    const timer = window.setInterval(() => api.run(run.run_id).then(setRun).catch(() => undefined), 1000);
    return () => window.clearInterval(timer);
  }, [run?.run_id, inFlight]);

  function selectProvider(name: string) {
    const next = bootstrap?.providers.find((item) => item.name === name);
    if (next) setModel({ provider: name, model: next.models[0] ?? "", effort: next.efforts[0] ?? "default" });
  }
  function addUrl() {
    const value = url.trim();
    if (!value) return;
    setSources((current) => [...current, { kind: "url", value }]); setUrl("");
  }
  async function addFiles(event: ChangeEvent<HTMLInputElement>) {
    const files = Array.from(event.target.files ?? []);
    const supported = files.filter((file) => /\.(txt|md|pdf|docx)$/i.test(file.name));
    const additions = await Promise.all(supported.map(async (file): Promise<SourceInput> => {
      if (/\.(txt|md)$/i.test(file.name)) return { kind: "local_text", name: file.name, value: await file.text(), media_type: file.type || "text/plain" };
      const bytes = new Uint8Array(await file.arrayBuffer());
      let binary = "";
      for (const byte of bytes) binary += String.fromCharCode(byte);
      return { kind: "local_document", name: file.name, value: window.btoa(binary), media_type: file.type || (file.name.toLowerCase().endsWith(".pdf") ? "application/pdf" : "application/vnd.openxmlformats-officedocument.wordprocessingml.document") };
    }));
    setSources((current) => [...current, ...additions]); event.target.value = "";
  }
  async function savePrompts() {
    if (!prompts) return;
    setBusy(true); setNotice("");
    try { const data = await api.savePrompts(prompts); setBootstrap(data); setPrompts(data.prompts); setPromptBaseline(data.prompts); setNotice("Saved. These settings apply to the next run."); }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not save settings."); }
    finally { setBusy(false); }
  }
  async function start() {
    if (!prompts || !question.trim()) { setNotice("Add a question before starting a run."); return; }
    setBusy(true); setNotice("");
    try {
      const fresh = await api.bootstrap();
      const active = { ...prompts };
      if (promptBaseline) {
        for (const name of Object.keys(active) as Array<keyof PromptFiles>) {
          if (prompts[name] === promptBaseline[name]) active[name] = fresh.prompts[name];
        }
      }
      setBootstrap(fresh); setPrompts(active); setPromptBaseline(fresh.prompts);
      setRun(await api.startRun({ question, sources, model, prompts: active, prompt_baseline: promptBaseline ?? undefined }));
    }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not start the run."); }
    finally { setBusy(false); }
  }
  async function sendFollowUp(event: FormEvent) {
    event.preventDefault(); if (!run || !followUp.trim()) return;
    setBusy(true); setNotice("");
    try { setRun(await api.followUp(run.run_id, followUp.trim())); setFollowUp(""); }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not send the follow-up."); }
    finally { setBusy(false); }
  }
  async function evaluate() {
    if (!run) return; setBusy(true); setNotice("");
    try { setRun(await api.evaluate(run.run_id)); }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not begin evaluation."); }
    finally { setBusy(false); }
  }
  async function cancel() {
    if (!run) return; setBusy(true); setNotice("");
    try { setRun(await api.cancel(run.run_id)); setNotice("Answer-now requested. Each arm will stop optional work at the next safe point."); }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not request an answer now."); }
    finally { setBusy(false); }
  }

  return <main>
    <header className="masthead"><div><p className="eyebrow">AltBench · local experiment</p><h1>Compare legal answers, not promises.</h1></div><p>Raw and Staged begin from the same question and starting sources.</p></header>
    {notice && <p className="notice" role="status">{notice}</p>}
    {!bootstrap || !prompts ? <p className="loading">Preparing controls…</p> : <>
      <section className="setup card"><div className="section-heading"><div><p className="eyebrow">Starting snapshot</p><h2>Matter and configuration</h2></div><div className="actions"><button className="secondary" onClick={() => { setQuestion(""); setSources([]); }}>Clear matter</button><button onClick={start} disabled={busy || inFlight}>Run comparison</button></div></div>
        <label>Question<textarea value={question} onChange={(event) => setQuestion(event.target.value)} rows={4} placeholder="Describe the product question…" /></label>
        <div className="source-controls"><div><label>Add a web source<div className="inline-input"><input value={url} type="url" placeholder="https://…" onChange={(event) => setUrl(event.target.value)} onKeyDown={(event) => { if (event.key === "Enter") { event.preventDefault(); addUrl(); } }} /><button className="secondary" onClick={addUrl}>Add URL</button></div></label></div><label className="file-input">Add .txt, .md, .pdf, or .docx<input type="file" accept=".txt,.md,.pdf,.docx,text/plain,text/markdown,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document" multiple onChange={addFiles} /></label></div>
        <ul className="sources">{sources.map((source, index) => <li key={`${sourceKey(source)}-${index}`}><span><strong>{source.kind === "url" ? "Web" : source.name}</strong><small>{source.kind === "url" ? source.value : `${source.value.length.toLocaleString()} characters`}</small></span><button className="icon-button" aria-label={`Remove ${source.name ?? source.value}`} onClick={() => setSources((items) => items.filter((_, itemIndex) => itemIndex !== index))}>×</button></li>)}{!sources.length && <li className="empty">No starting sources selected.</li>}</ul>
        <div className="selectors"><label>Provider<select value={model.provider} onChange={(event) => selectProvider(event.target.value)}>{bootstrap.providers.map((item) => <option key={item.name} value={item.name}>{item.name}</option>)}</select></label><label>Model<select value={model.model} onChange={(event) => setModel((current) => ({ ...current, model: event.target.value }))}>{(provider?.models ?? []).map((item) => <option key={item}>{item}</option>)}</select></label><label>Reasoning effort<select value={model.effort} onChange={(event) => setModel((current) => ({ ...current, effort: event.target.value }))}>{(provider?.efforts.length ? provider.efforts : ["default"]).map((item) => <option key={item}>{item}</option>)}</select></label><label>Staged memory<select value={prompts.harness.includes('strategy = "full_context"') ? "full_context" : "lexical_tools"} onChange={(event) => setPrompts((current) => current && ({ ...current, harness: current.harness.replace(/strategy\s*=\s*"[^"]+"/, `strategy = "${event.target.value}"`) }))}><option value="lexical_tools">lexical_tools</option><option value="full_context">full_context</option></select></label></div>
      </section>
      <section className="editor card"><div className="section-heading"><div><p className="eyebrow">Editable instructions</p><h2>Prompts and harness</h2></div><button onClick={savePrompts} disabled={busy}>Save {tabs.find(([key]) => key === tab)?.[2]}</button></div><div className="tabs">{tabs.map(([key, name]) => <button className={tab === key ? "active" : ""} onClick={() => setTab(key)} key={key}>{name}</button>)}</div><label className="editor-label">{tabs.find(([key]) => key === tab)?.[1]} {tabs.find(([key]) => key === tab)?.[2]}<textarea className="code-editor" value={prompts[tab]} onChange={(event) => setPrompts({ ...prompts, [tab]: event.target.value })} rows={12} spellCheck={false} /></label><p className="hint">TOML errors are shown plainly and leave the last valid saved configuration in place.</p></section>
      {run && <aside className="run-strip" aria-label="Frozen run condition"><span><b>Run</b> <code>{run.run_id}</code></span><span><b>Turn</b> {run.turn}</span><span><b>Model</b> {run.condition.provider} / {run.condition.model} / {run.condition.effort}</span><span><b>Memory</b> {run.condition.memory_strategy}</span><span><b>Selection</b> {run.condition.research_selection}</span><span><b>Stage notes</b> {run.condition.carry_stage_notes ? "carried" : "withheld"}</span></aside>}
      <section className="comparison"><div className="section-heading"><div><p className="eyebrow">Current turn {run ? `· ${run.turn}` : ""}</p><h2>Parallel answers</h2></div>{run && <div className="actions">{(run.raw.status === "running" || run.staged.status === "running") && <button className="secondary cancel" onClick={cancel} disabled={busy}>Answer now</button>}<button onClick={evaluate} disabled={busy || inFlight || run.evaluation.status === "running" || (run.raw.status === "no_answer" && run.staged.status === "no_answer")}>Evaluate both</button></div>}</div><div className="arms">{(["raw", "staged"] as Arm[]).map((arm) => <ArmPanel key={arm} arm={arm} snapshot={run?.[arm] ?? { status: "idle", messages: [], calls: 0, latency_ms: 0, diagnostics: [] }} />)}</div>
        {run && <form className="follow-up" onSubmit={sendFollowUp}><label>Broadcast follow-up<input value={followUp} disabled={busy || inFlight} onChange={(event) => setFollowUp(event.target.value)} placeholder="e.g., Format this as a concise product checklist." /></label><button disabled={busy || inFlight || !followUp.trim()}>Send to both</button></form>}
      </section>
      {run?.evaluation.status && run.evaluation.status !== "idle" && <section className="evaluation card"><div className="section-heading"><div><p className="eyebrow">Paired evaluation</p><h2>{run.evaluation.status === "complete" ? "Quality profile" : label(run.evaluation.status)}</h2></div></div>{run.evaluation.error && <p className="notice">{run.evaluation.error}</p>}<div className="profiles">{(["raw", "staged"] as Arm[]).map((arm) => { const aggregateDelta = run.evaluation.aggregate_deltas?.[arm]; const incremental = incrementalResourceText(run.evaluation.incremental_resources?.[arm]); return <article className="profile" key={arm}><h3>{arm === "raw" ? "Raw" : "Staged"}</h3><strong className="aggregate">{run.evaluation.aggregates?.[arm] != null ? `${run.evaluation.aggregates[arm]?.toFixed(1)} / 100${aggregateDelta != null ? ` (${aggregateDelta >= 0 ? "+" : ""}${aggregateDelta.toFixed(1)})` : ""}` : "Not scored"}</strong>{incremental && <p className="incremental"><span>{run.turn > 0 ? "Since prior evaluation" : "This evaluated response"}</span>{incremental}</p>}{dimensions.map((dimension) => { const score = run.evaluation.profiles?.[arm]?.[dimension]; return <div className="score" key={dimension}><span>{label(dimension)}</span><b>{score ? `${score.score}${score.delta != null ? ` (${score.delta >= 0 ? "+" : ""}${score.delta})` : ""}` : "—"}</b>{score?.rationale && <small>{score.rationale}</small>}</div>; })}{run.evaluation.findings?.[arm]?.length ? <ul>{run.evaluation.findings[arm]?.map((finding, index) => <li key={index}>{finding}</li>)}</ul> : null}</article>; })}</div>{run.evaluation.comparison && <p className="comparison-note">{run.evaluation.comparison}</p>}</section>}
      {run && <section className="trace card"><details><summary>Trace · {run.events.length} event{run.events.length === 1 ? "" : "s"}</summary><ol>{run.events.map((event, index) => <li key={index}><code>{JSON.stringify(event)}</code></li>)}</ol></details></section>}
    </>}
  </main>;
}
