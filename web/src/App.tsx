import { ChangeEvent, FormEvent, Fragment, useEffect, useMemo, useRef, useState } from "react";
import { api } from "./api";
import type {
  Arm, ArmSnapshot, BootstrapData, HistoryGroup, HistoryObservation, ModelChoice, PromptFiles,
  ResourceMetrics, RunHistory, RunSnapshot, RunTrace, SourceInput,
} from "./types";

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

function isWorkspaceCondition(condition?: RunSnapshot["condition"]) {
  return condition?.stages.length === 1 && condition.stages[0] === "builtin:workspace";
}

function workspaceSettingsText(workspace: RunSnapshot["condition"]["workspace"]) {
  if (!workspace) return "Unknown";
  return `${workspace.min_iterations}-${workspace.max_iterations} iterations · ${workspace.max_pins} pins · ${workspace.max_pin_chars.toLocaleString()} pin characters · ${workspace.max_pin_slice_chars.toLocaleString()} per pin · review ${workspace.review_on_finish ? "on" : "off"}`;
}

function ArmPanel({ arm, snapshot, condition }: { arm: Arm; snapshot: ArmSnapshot; condition?: RunSnapshot["condition"] }) {
  return <section className={`arm-panel ${arm}`}>
    <header><div><h2>{arm === "raw" ? "Raw" : "Staged"}</h2><p>{arm === "raw" ? "One answer call" : isWorkspaceCondition(condition) ? "Workspace" : "Analyze · Research · Answer"}</p></div><span className={`status ${snapshot.status}`}>{label(snapshot.status)}</span></header>
    <div className="messages">
      {snapshot.messages.map((message, index) => <article className={`message ${message.role}`} key={index}><small>{message.role === "assistant" ? "Assistant" : "You"}</small><p>{message.content}</p></article>)}
      {!snapshot.messages.length && <p className="empty">Waiting for this arm to begin.</p>}
    </div>
    <footer><span>{resourceText(snapshot)}</span>{snapshot.diagnostics.length > 0 && <details><summary>{snapshot.diagnostics.length} diagnostic{snapshot.diagnostics.length === 1 ? "" : "s"}</summary><ul>{snapshot.diagnostics.map((diagnostic, index) => <li key={index}>{diagnostic}</li>)}</ul></details>}</footer>
  </section>;
}

type HistorySort = "started" | "evaluated" | "provider" | "setup" | "raw" | "staged" | "difference";
type SortDirection = "ascending" | "descending";
type HistoryEdits = Record<string, { exclusion_reason: string; operator_note: string }>;

function SortHeader({ name, title, sort, direction, onSelect }: {
  name: HistorySort; title: string; sort: HistorySort; direction: SortDirection;
  onSelect: (name: HistorySort) => void;
}) {
  const active = sort === name;
  return <th aria-sort={active ? direction : "none"}><button className="sort-button" onClick={() => onSelect(name)}>{title} <span aria-hidden="true">{active ? direction === "ascending" ? "↑" : "↓" : "↕"}</span></button></th>;
}

const localTime = new Intl.DateTimeFormat(undefined, {
  year: "numeric", month: "short", day: "numeric", hour: "numeric", minute: "2-digit",
  second: "2-digit", timeZoneName: "short",
});

function formatTime(value?: string | null) {
  if (!value) return "—";
  const parsed = new Date(value);
  return Number.isNaN(parsed.valueOf()) ? value : localTime.format(parsed);
}

function formatScore(value?: number | null, difference = false) {
  if (value == null) return "—";
  return `${difference && value > 0 ? "+" : ""}${value.toFixed(2)}`;
}

const MISSING = Symbol("missing history value");
type ConditionValue = unknown | typeof MISSING;
type ConditionField = { key: string; label: string; value: ConditionValue; display: string };

const memoryLabels: Record<string, string> = {
  strategy: "Memory strategy", retrievers: "Memory retrievers", reranker: "Memory reranker",
  assembler: "Memory assembler", slice_chars: "Memory slice characters",
  max_context_chars: "Memory maximum context characters",
};
const researchLabels: Record<string, string> = {
  mode: "Research mode", selection: "Research selection",
  max_queries_per_turn: "Research maximum queries per turn",
  max_results_per_transport: "Research maximum results per transport",
  max_fetches_per_query: "Research maximum fetches per query",
  max_iterations_per_stage: "Research maximum iterations per stage",
  max_no_progress_iterations: "Research maximum no-progress iterations",
};

function asRecord(value: unknown): Record<string, unknown> | null {
  return value != null && typeof value === "object" && !Array.isArray(value) ? value as Record<string, unknown> : null;
}

function owns(value: Record<string, unknown>, key: string) {
  return Object.prototype.hasOwnProperty.call(value, key);
}

function stableValue(value: unknown): unknown {
  if (Array.isArray(value)) return value.map(stableValue);
  const record = asRecord(value);
  if (!record) return value;
  return Object.fromEntries(Object.keys(record).sort().map((key) => [key, stableValue(record[key])]));
}

function canonicalValue(value: ConditionValue) {
  return value === MISSING ? "__ALT_BENCH_MISSING__" : JSON.stringify(stableValue(value));
}

function displayValue(value: ConditionValue): string {
  if (value === MISSING || value == null) return "Unknown";
  if (typeof value === "boolean") return value ? "On" : "Off";
  if (Array.isArray(value)) return value.length ? value.map((item) => displayValue(item)).join(", ") : "None";
  if (typeof value === "object") return JSON.stringify(stableValue(value));
  if (typeof value === "string") return value || "None";
  return String(value);
}

function titleKey(value: string) {
  return value.replaceAll("_", " ").replace(/\b\w/g, (letter) => letter.toUpperCase());
}

function shortHash(value: ConditionValue) {
  return typeof value === "string" && value ? value.slice(0, 8) : displayValue(value);
}

function sourceDisplay(value: ConditionValue) {
  if (value === MISSING) return "Unknown";
  if (!Array.isArray(value)) return displayValue(value);
  if (!value.length) return "None";
  return value.map((source) => {
    const item = asRecord(source) ?? {};
    const name = [item.name, item.origin, item.final_url, item.kind].find((part) => typeof part === "string" && part) ?? "Unknown source";
    const digest = typeof item.sha256 === "string" && item.sha256 ? ` (${item.sha256.slice(0, 8)})` : "";
    return `${name}${digest}`;
  }).join(", ");
}

function pluginIds(value: ConditionValue) {
  if (value === MISSING) return "Unknown";
  if (!Array.isArray(value)) return displayValue(value);
  if (!value.length) return "None";
  return value.map((plugin) => {
    const id = asRecord(plugin)?.id;
    return typeof id === "string" && id ? id : "Unknown plugin";
  }).join(", ");
}

function configuration(group: HistoryGroup) {
  return asRecord(group.configuration) ?? {};
}

function configurationValue(group: HistoryGroup, key: string): ConditionValue {
  const value = configuration(group);
  return owns(value, key) ? value[key] : MISSING;
}

function nestedValue(group: HistoryGroup, section: string, key: string): ConditionValue {
  const parent = asRecord(configuration(group)[section]);
  return parent && owns(parent, key) ? parent[key] : MISSING;
}

function isWorkspaceStages(stages: ConditionValue) {
  return Array.isArray(stages) && stages.length === 1 && stages[0] === "builtin:workspace";
}

function stageNotesDisplay(group: HistoryGroup) {
  const value = nestedValue(group, "stage_notes", "carry");
  return isWorkspaceStages(configurationValue(group, "stages"))
    ? `Not used (configured ${displayValue(value)})`
    : displayValue(value);
}

function conditionFields(group: HistoryGroup): Map<string, ConditionField> {
  const fields = new Map<string, ConditionField>();
  const add = (key: string, labelText: string, value: ConditionValue, display = displayValue(value)) => {
    fields.set(key, { key, label: labelText, value, display });
  };

  add("question", "Question", group.question || MISSING);
  const model = asRecord(group.model) ?? {};
  const modelParts = ["provider", "model", "effort"].map((key) => typeof model[key] === "string" && model[key] ? model[key] : null);
  add("model", "Model selection", modelParts, modelParts.map((part) => part ?? "Unknown").join(" / "));

  const prompts = asRecord(configuration(group).prompt_hashes) ?? {};
  Object.keys(prompts).sort().forEach((name) => {
    const value = prompts[name];
    add(`prompt.${name}`, `${titleKey(name)} prompt version`, value, shortHash(value));
  });

  add("stages", "Stage order", configurationValue(group, "stages"));
  const memory = asRecord(configuration(group).memory) ?? {};
  Object.keys(memory).sort().forEach((key) => add(`memory.${key}`, memoryLabels[key] ?? `Memory ${titleKey(key)}`, memory[key]));

  const research = asRecord(configuration(group).research) ?? {};
  const transports = owns(research, "search_transports") ? research.search_transports : owns(research, "transports") ? research.transports : MISSING;
  add("research.transports", "Research transports", transports);
  Object.keys(research).sort().filter((key) => key !== "search_transports" && key !== "transports").forEach((key) => {
    add(`research.${key}`, researchLabels[key] ?? `Research ${titleKey(key)}`, research[key]);
  });

  const stageNotes = nestedValue(group, "stage_notes", "carry");
  add(
    "stage_notes.carry",
    isWorkspaceStages(configurationValue(group, "stages")) ? "Stage notes" : "Carry stage notes",
    stageNotes,
    stageNotesDisplay(group),
  );
  const sources = configurationValue(group, "sources");
  add("sources", "Starting sources", sources, sourceDisplay(sources));
  const plugins = configurationValue(group, "plugins");
  add("plugins", "Plugins", plugins);

  const workspace = asRecord(configuration(group).workspace) ?? {};
  Object.keys(workspace).sort().forEach((key) => add(`workspace.${key}`, `Workspace ${titleKey(key)}`, workspace[key]));

  const knownTopLevel = new Set(["prompt_hashes", "harness_hash", "stages", "memory", "research", "stage_notes", "workspace", "sources", "plugins"]);
  Object.keys(configuration(group)).sort().filter((key) => !knownTopLevel.has(key)).forEach((key) => {
    add(`configuration.${key}`, titleKey(key), configuration(group)[key]);
  });
  return fields;
}

function groupDifferences(left: HistoryGroup, right: HistoryGroup): ConditionField[][] {
  const leftFields = conditionFields(left);
  const rightFields = conditionFields(right);
  const keys = [...new Set([...leftFields.keys(), ...rightFields.keys()])];
  const differences = keys.flatMap((key) => {
    const a = leftFields.get(key) ?? { key, label: rightFields.get(key)?.label ?? titleKey(key), value: MISSING, display: "Unknown" };
    const b = rightFields.get(key) ?? { key, label: a.label, value: MISSING, display: "Unknown" };
    return canonicalValue(a.value) === canonicalValue(b.value) ? [] : [[a, b]];
  });
  if (differences.length) return differences;
  const leftHarness = configurationValue(left, "harness_hash");
  const rightHarness = configurationValue(right, "harness_hash");
  if (canonicalValue(leftHarness) !== canonicalValue(rightHarness)) {
    return [[
      { key: "harness_hash", label: "Harness file version", value: leftHarness, display: shortHash(leftHarness) },
      { key: "harness_hash", label: "Harness file version", value: rightHarness, display: shortHash(rightHarness) },
    ]];
  }
  return [];
}

function ConditionSummary({ group }: { group: HistoryGroup }) {
  const model = asRecord(group.model) ?? {};
  const modelText = ["provider", "model", "effort"].map((key) => typeof model[key] === "string" && model[key] ? model[key] : "Unknown").join(" / ");
  return <div className="condition-summary">
    <span><b>Model</b> {modelText}</span>
    <span><b>Memory</b> {displayValue(nestedValue(group, "memory", "strategy"))}</span>
    <span><b>Stage notes</b> {stageNotesDisplay(group)}</span>
    <span><b>Research selection</b> {displayValue(nestedValue(group, "research", "selection"))}</span>
    <span><b>Research transports</b> {displayValue(nestedValue(group, "research", owns(asRecord(configuration(group).research) ?? {}, "search_transports") ? "search_transports" : "transports"))}</span>
    <span><b>Plugins</b> {pluginIds(configurationValue(group, "plugins"))}</span>
  </div>;
}

function SetupComparison({ groups, onClear }: { groups: HistoryGroup[]; onClear: () => void }) {
  if (!groups.length) return null;
  if (groups.length === 1) return <section className="setup-comparison pending-comparison" aria-live="polite"><div><h3>Compare setups</h3><p>Select one more setup to compare.</p></div><button className="secondary" onClick={onClear}>Clear comparison</button></section>;
  const [left, right] = groups;
  const differences = groupDifferences(left, right);
  return <section className="setup-comparison" aria-live="polite">
    <div className="section-heading"><div><p className="eyebrow">Selected setup comparison</p><h3>{differences.length ? `${differences.length} variable${differences.length === 1 ? "" : "s"} changed` : "No readable configuration difference was found."}</h3></div><button className="secondary" onClick={onClear}>Clear comparison</button></div>
    {differences.length > 1 && <p className="comparison-warning">This is not a clean one-variable comparison.</p>}
    <div className="setup-cards">
      {[left, right].map((group, index) => <article key={group.setup_sha256}><b>Setup {index === 0 ? "A" : "B"}</b><code>{group.setup_id}</code><small>{group.included_trials} trial{group.included_trials === 1 ? "" : "s"} · Raw {formatScore(group.raw_average)} · Staged {formatScore(group.staged_average)}</small></article>)}
    </div>
    {differences.length ? <div className="table-scroll"><table className="difference-table"><thead><tr><th>Variable</th><th>Setup A</th><th>Setup B</th></tr></thead><tbody>{differences.map(([a, b]) => <tr key={a.key}><th scope="row">{a.label}</th><td>{a.display}</td><td>{b.display}</td></tr>)}</tbody></table></div> : <p className="hint">Historical records can be incomplete. Use Exact configuration for audit details.</p>}
  </section>;
}

function HistoryDetails({ observation, edit, onEdit, onSave, onExclude, onRestore, saving }: {
  observation: HistoryObservation;
  edit: { exclusion_reason: string; operator_note: string };
  onEdit: (value: { exclusion_reason: string; operator_note: string }) => void;
  onSave: () => void;
  onExclude: () => void;
  onRestore: () => void;
  saving: boolean;
}) {
  return <details className="history-details">
    <summary>Full observation details</summary>
    <div className="detail-grid">
      <section><h4>Frozen configuration</h4><pre>{JSON.stringify(observation.configuration, null, 2)}</pre></section>
      <section><h4>Application revision</h4><p>Commit: <code>{observation.app_revision.git_commit ?? "unknown"}</code></p><p>Worktree: {observation.app_revision.worktree_dirty == null ? "unknown" : observation.app_revision.worktree_dirty ? "dirty" : "clean"}</p></section>
      <section><h4>Exact UTC times</h4><dl><dt>Run started</dt><dd>{observation.run_started_at ?? "unknown"}</dd><dt>Turn started</dt><dd>{observation.turn_started_at ?? "unknown"}</dd><dt>Response completed</dt><dd>{observation.response_completed_at ?? "unknown"}</dd><dt>Evaluated</dt><dd>{observation.evaluated_at ?? "unknown"}</dd></dl></section>
      <section><h4>Arm status and resources</h4>{(["raw", "staged"] as Arm[]).map((arm) => <div key={arm}><b>{arm === "raw" ? "Raw" : "Staged"}: {label(observation[`${arm}_status`])}</b><p>{observation.resources[arm] ? incrementalResourceText(observation.resources[arm]) : "Resources unavailable"}</p></div>)}</section>
    </div>
    <div className="history-profiles">{(["raw", "staged"] as Arm[]).map((arm) => <section key={arm}><h4>{arm === "raw" ? "Raw" : "Staged"} score profile</h4>{dimensions.map((dimension) => { const score = observation.profiles[arm]?.[dimension]; return <div className="score" key={dimension}><span>{label(dimension)}</span><b>{score?.score ?? "—"}</b>{score?.rationale && <small>{score.rationale}</small>}</div>; })}<h5>Findings</h5>{observation.findings[arm]?.length ? <ul>{observation.findings[arm]?.map((finding, index) => <li key={index}>{finding}</li>)}</ul> : <p>None recorded.</p>}</section>)}</div>
    <section><h4>Judge comparison</h4><p className="comparison-note">{observation.comparison || "No comparison recorded."}</p></section>
    <section><h4>Diagnostics</h4>{observation.diagnostics.length ? <ul>{observation.diagnostics.map((item, index) => <li key={index}>{item}</li>)}</ul> : <p>None recorded.</p>}</section>
    <section className="annotation-form"><h4>Operator annotation</h4><label>Exclusion reason<textarea rows={2} maxLength={2000} value={edit.exclusion_reason} onChange={(event) => onEdit({ ...edit, exclusion_reason: event.target.value })} /></label><label>Operator note<textarea rows={3} maxLength={2000} value={edit.operator_note} onChange={(event) => onEdit({ ...edit, operator_note: event.target.value })} /></label><div className="actions"><button className="secondary" disabled={saving} onClick={onSave}>Save annotation</button>{observation.included ? <button disabled={saving || !edit.exclusion_reason.trim()} onClick={onExclude}>Exclude</button> : <button disabled={saving} onClick={onRestore}>Restore</button>}</div>{observation.exclusion_reason && <p><b>Recorded exclusion reason:</b> {observation.exclusion_reason}</p>}{observation.operator_note && <p><b>Recorded note:</b> {observation.operator_note}</p>}</section>
  </details>;
}

function RunHistoryPage({ refreshKey }: { refreshKey: string }) {
  const [history, setHistory] = useState<RunHistory | null>(null);
  const [view, setView] = useState<"groups" | "runs">("groups");
  const [showExcluded, setShowExcluded] = useState(false);
  const [sort, setSort] = useState<HistorySort>("started");
  const [direction, setDirection] = useState<SortDirection>("descending");
  const [edits, setEdits] = useState<HistoryEdits>({});
  const [selectedSetupIds, setSelectedSetupIds] = useState<string[]>([]);
  const [notice, setNotice] = useState("Loading run history…");
  const [saving, setSaving] = useState<string | null>(null);

  useEffect(() => {
    api.history().then((value) => { setHistory(value); setNotice(""); }).catch((error: unknown) => setNotice(error instanceof Error ? error.message : String(error)));
  }, [refreshKey]);

  useEffect(() => {
    if (!history) return;
    setEdits((current) => Object.fromEntries(history.observations.map((item) => [item.key, current[item.key] ?? { exclusion_reason: item.exclusion_reason, operator_note: item.operator_note }])));
    const available = new Set(history.groups.map((group) => group.setup_id));
    setSelectedSetupIds((current) => current.filter((setupId) => available.has(setupId)).slice(0, 2));
  }, [history]);

  function selectSort(next: HistorySort) {
    if (sort === next) setDirection((current) => current === "ascending" ? "descending" : "ascending");
    else { setSort(next); setDirection("ascending"); }
  }

  function sortValue(item: HistoryObservation): string | number | null | undefined {
    if (sort === "started") return item.turn_started_at;
    if (sort === "evaluated") return item.evaluated_at;
    if (sort === "provider") return `${item.model.provider}/${item.model.model}`;
    if (sort === "setup") return item.setup_id;
    if (sort === "raw") return item.aggregates.raw;
    if (sort === "staged") return item.aggregates.staged;
    return item.score_difference;
  }

  const observations = useMemo(() => {
    if (!history) return [];
    return history.observations.filter((item) => showExcluded || item.included).sort((left, right) => {
      const a = sortValue(left); const b = sortValue(right);
      if (a == null && b == null) return left.key.localeCompare(right.key);
      if (a == null) return 1;
      if (b == null) return -1;
      const compared = typeof a === "number" && typeof b === "number" ? a - b : String(a).localeCompare(String(b));
      return (direction === "ascending" ? compared : -compared) || left.key.localeCompare(right.key);
    });
  }, [history, showExcluded, sort, direction]);

  const groups = useMemo(() => [...(history?.groups ?? [])].sort((left, right) => {
    if (left.latest_run_at == null && right.latest_run_at == null) return left.setup_id.localeCompare(right.setup_id);
    if (left.latest_run_at == null) return 1;
    if (right.latest_run_at == null) return -1;
    return right.latest_run_at.localeCompare(left.latest_run_at) || left.setup_id.localeCompare(right.setup_id);
  }), [history]);

  const selectedGroups = selectedSetupIds.flatMap((setupId) => {
    const group = groups.find((item) => item.setup_id === setupId);
    return group ? [group] : [];
  });

  function toggleSetup(setupId: string) {
    setSelectedSetupIds((current) => current.includes(setupId)
      ? current.filter((item) => item !== setupId)
      : current.length < 2 ? [...current, setupId] : current);
  }

  async function update(item: HistoryObservation, patch: Record<string, string | boolean>) {
    setSaving(item.key); setNotice("");
    try { setHistory(await api.updateHistory(item.run_id, item.turn, patch)); }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not save the annotation."); }
    finally { setSaving(null); }
  }

  return <section className="history-page">
    <div className="section-heading"><div><p className="eyebrow">Artifact-derived ledger</p><h2>Run History</h2></div><div className="actions"><label className="check-label"><input type="checkbox" checked={showExcluded} onChange={(event) => setShowExcluded(event.target.checked)} />Show excluded</label><a className="button-link" href={api.historyCsvUrl(showExcluded)} download>Download CSV</a></div></div>
    <div className="tabs history-tabs"><button className={view === "groups" ? "active" : ""} onClick={() => setView("groups")}>Grouped setups</button><button className={view === "runs" ? "active" : ""} onClick={() => setView("runs")}>Individual runs</button></div>
    {notice && <p className="notice" role="status">{notice}</p>}
    {history?.diagnostics.length ? <details className="history-diagnostics"><summary>{history.diagnostics.length} history diagnostic{history.diagnostics.length === 1 ? "" : "s"}</summary><ul>{history.diagnostics.map((item, index) => <li key={index}>{item}</li>)}</ul></details> : null}
    {view === "groups" ? <>
      <SetupComparison groups={selectedGroups} onClear={() => setSelectedSetupIds([])} />
      <div className="table-scroll"><table><thead><tr><th>Compare</th><th>Setup ID</th><th>Trials</th><th>First run</th><th>Latest run</th><th>Condition</th><th>Raw average</th><th>Staged average</th><th>Difference</th></tr></thead><tbody>
        {groups.map((group) => { const selected = selectedSetupIds.includes(group.setup_id); return <tr className={selected ? "selected-setup" : ""} key={group.setup_sha256}>
          <td><input type="checkbox" checked={selected} disabled={!selected && selectedSetupIds.length === 2} aria-label={`Select setup ${group.setup_id} for comparison`} onChange={() => toggleSetup(group.setup_id)} /></td>
          <td><code>{group.setup_id}</code></td><td>{group.included_trials}</td><td>{formatTime(group.first_run_at)}</td><td>{formatTime(group.latest_run_at)}</td>
          <td><ConditionSummary group={group} /><details><summary>Exact configuration</summary><pre>{JSON.stringify(group.configuration, null, 2)}</pre></details></td>
          <td>{formatScore(group.raw_average)}</td><td>{formatScore(group.staged_average)}</td><td>{formatScore(group.score_difference, true)}</td>
        </tr>; })}
        {history && !groups.length && <tr><td colSpan={9}>No included observations.</td></tr>}
      </tbody></table></div>
    </> : <div className="table-scroll"><table><thead><tr><th>Included</th><SortHeader name="started" title="Started" sort={sort} direction={direction} onSelect={selectSort} /><SortHeader name="evaluated" title="Evaluated" sort={sort} direction={direction} onSelect={selectSort} /><th>Run ID/Turn</th><SortHeader name="setup" title="Setup ID" sort={sort} direction={direction} onSelect={selectSort} /><SortHeader name="provider" title="Provider/model" sort={sort} direction={direction} onSelect={selectSort} /><SortHeader name="raw" title="Raw" sort={sort} direction={direction} onSelect={selectSort} /><SortHeader name="staged" title="Staged" sort={sort} direction={direction} onSelect={selectSort} /><SortHeader name="difference" title="Difference" sort={sort} direction={direction} onSelect={selectSort} /><th>Commentary</th></tr></thead><tbody>{observations.map((item) => { const edit = edits[item.key] ?? { exclusion_reason: item.exclusion_reason, operator_note: item.operator_note }; return <Fragment key={item.key}><tr className={item.included ? "" : "excluded"}><td>{item.included ? "Yes" : "No"}</td><td>{formatTime(item.turn_started_at)}</td><td>{formatTime(item.evaluated_at)}</td><td><code>{item.run_id}</code><small>Turn {item.turn} · {label(item.status)}</small></td><td><code>{item.setup_id}</code></td><td>{item.model.provider}<small>{item.model.model}</small></td><td>{formatScore(item.aggregates.raw)}</td><td>{formatScore(item.aggregates.staged)}</td><td>{formatScore(item.score_difference, true)}</td><td>{item.operator_note || item.comparison || "—"}</td></tr><tr className={`detail-row ${item.included ? "" : "excluded"}`}><td colSpan={10}><HistoryDetails observation={item} edit={edit} onEdit={(value) => setEdits((current) => ({ ...current, [item.key]: value }))} onSave={() => update(item, edit)} onExclude={() => update(item, { ...edit, excluded: true })} onRestore={() => update(item, { excluded: false, operator_note: edit.operator_note })} saving={saving === item.key} /></td></tr></Fragment>; })}{history && !observations.length && <tr><td colSpan={10}>No observations match this view.</td></tr>}</tbody></table></div>}
  </section>;
}

export default function App() {
  const [page, setPage] = useState<"new" | "history">("new");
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
  const [trace, setTrace] = useState<RunTrace | null>(null);
  const [traceLoading, setTraceLoading] = useState(false);
  const [traceError, setTraceError] = useState("");
  const [skillVersion, setSkillVersion] = useState("");
  const [skillDraft, setSkillDraft] = useState("");
  const runGeneration = useRef(0);
  const pollRequestSequence = useRef(0);
  const traceRequestSequence = useRef(0);
  const activeRunId = useRef<string | null>(null);

  const provider = useMemo(() => bootstrap?.providers.find((item) => item.name === model.provider), [bootstrap, model.provider]);
  const compatibleSkills = bootstrap?.reasoning?.skills.filter((item) =>
    item.model.provider === model.provider && item.model.model === model.model && item.model.effort === model.effort) ?? [];
  const selectedSkill = compatibleSkills.find((item) => item.id === skillVersion);
  const inFlight = run?.action_running === true || run?.evaluation.status === "running";
  const historyRefreshKey = `${page}:${run?.run_id ?? ""}:${run?.turn ?? ""}:${run?.evaluation.status ?? ""}`;

  useEffect(() => {
    api.bootstrap().then((data) => {
      setBootstrap(data); setQuestion(data.question); setSources(data.sources); setModel(data.model); setPrompts(data.prompts); setPromptBaseline(data.prompts); setNotice("");
    }).catch((error: unknown) => setNotice(`Could not load the local API: ${error instanceof Error ? error.message : String(error)}`));
  }, []);

  useEffect(() => {
    if (!run || !inFlight) return;
    const runId = run.run_id;
    const timer = window.setInterval(() => {
      const generation = runGeneration.current;
      const requestSequence = ++pollRequestSequence.current;
      api.run(runId).then((snapshot) => {
        if (
          runGeneration.current === generation
          && pollRequestSequence.current === requestSequence
          && activeRunId.current === snapshot.run_id
        ) setRun(snapshot);
      }).catch(() => undefined);
    }, 1000);
    return () => window.clearInterval(timer);
  }, [run?.run_id, inFlight]);

  useEffect(() => {
    setTrace(null); setTraceError("");
  }, [run?.run_id]);

  function acceptActionSnapshot(snapshot: RunSnapshot) {
    runGeneration.current += 1; activeRunId.current = snapshot.run_id;
    traceRequestSequence.current += 1;
    setTrace(null); setTraceLoading(false); setTraceError(""); setRun(snapshot);
  }

  async function loadTrace() {
    const runId = activeRunId.current;
    if (!runId) return;
    const requestSequence = ++traceRequestSequence.current;
    setTraceLoading(true); setTraceError("");
    try {
      const value = await api.trace(runId);
      if (activeRunId.current === runId && traceRequestSequence.current === requestSequence) setTrace(value);
    } catch (error) {
      if (activeRunId.current === runId && traceRequestSequence.current === requestSequence) {
        setTraceError(error instanceof Error ? error.message : "Could not load trace.");
      }
    } finally {
      if (activeRunId.current === runId && traceRequestSequence.current === requestSequence) setTraceLoading(false);
    }
  }

  function selectProvider(name: string) {
    const next = bootstrap?.providers.find((item) => item.name === name);
    if (next) setModel({ provider: name, model: next.models[0] ?? "", effort: next.efforts[0] ?? "default" });
  }
  function addUrl() {
    const value = url.trim();
    if (!value) return;
    setSources((current) => [...current, { kind: "url", value }]); setUrl("");
  }
  function readFileAsBase64(file: File): Promise<string> {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onerror = () => reject(new Error(`Could not read ${file.name}.`));
      reader.onload = () => {
        if (typeof reader.result !== "string") {
          reject(new Error(`Could not read ${file.name}.`)); return;
        }
        const separator = reader.result.indexOf(",");
        if (separator < 0) {
          reject(new Error(`Could not read ${file.name}.`)); return;
        }
        resolve(reader.result.slice(separator + 1));
      };
      reader.readAsDataURL(file);
    });
  }
  async function addFiles(event: ChangeEvent<HTMLInputElement>) {
    const files = Array.from(event.target.files ?? []);
    try {
      const additions = await Promise.all(files.map(async (file): Promise<SourceInput> => {
        if (/\.pdf$/i.test(file.name)) {
          return { kind: "local_document", name: file.name, value: await readFileAsBase64(file), media_type: "application/pdf" };
        }
        return { kind: "local_text", name: file.name, value: await file.text(), media_type: file.type || "text/plain" };
      }));
      setSources((current) => [...current, ...additions]);
    } catch (error) {
      setNotice(error instanceof Error ? error.message : "Could not read the selected file.");
    } finally {
      event.target.value = "";
    }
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
      const snapshot = await api.startRun({ question, sources, model, prompts: active, prompt_baseline: promptBaseline ?? undefined,
        reasoning_selection: selectedSkill ? { workflow_id: selectedSkill.workflow_id, skill_id: selectedSkill.skill_id, version_id: selectedSkill.id } : undefined });
      acceptActionSnapshot(snapshot);
    }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not start the run."); }
    finally { setBusy(false); }
  }
  async function sendFollowUp(event: FormEvent) {
    event.preventDefault(); if (!run || !followUp.trim()) return;
    setBusy(true); setNotice("");
    try { const snapshot = await api.followUp(run.run_id, followUp.trim()); acceptActionSnapshot(snapshot); setFollowUp(""); }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not send the follow-up."); }
    finally { setBusy(false); }
  }
  async function evaluate() {
    if (!run) return; setBusy(true); setNotice("");
    try { const snapshot = await api.evaluate(run.run_id); acceptActionSnapshot(snapshot); }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not begin evaluation."); }
    finally { setBusy(false); }
  }
  async function cancel() {
    if (!run) return; setBusy(true); setNotice("");
    try { const snapshot = await api.cancel(run.run_id); acceptActionSnapshot(snapshot); setNotice("Answer-now requested. Each arm will stop optional work at the next safe point."); }
    catch (error) { setNotice(error instanceof Error ? error.message : "Could not request an answer now."); }
    finally { setBusy(false); }
  }
  async function saveSkillDraft() {
    if (!selectedSkill) return;
    setBusy(true);
    try {
      const value = await api.saveReasoningDraft(selectedSkill.id, skillDraft);
      setBootstrap((current) => current ? { ...current, reasoning: value.catalog } : current);
      setNotice(`Saved draft ${value.version_id}. Select it for a future run. It has not been evaluated.`);
    } catch (error) { setNotice(error instanceof Error ? error.message : "Could not save skill draft."); }
    finally { setBusy(false); }
  }

  return <main>
    <header className="masthead"><div><p className="eyebrow">AltBench · local experiment</p><h1>Compare legal answers, not promises.</h1></div><p>Raw and Staged begin from the same question and starting sources.</p></header>
    <nav className="top-nav" aria-label="Main"><button className={page === "new" ? "active" : "secondary"} onClick={() => setPage("new")}>New Run</button><button className={page === "history" ? "active" : "secondary"} onClick={() => setPage("history")}>Run History</button></nav>
    {page === "history" ? <RunHistoryPage refreshKey={historyRefreshKey} /> : <>
    {notice && <p className="notice" role="status">{notice}</p>}
    {bootstrap?.fixture_mode && <p className="notice">Fixture demonstration. Answers and scores are invented test data. No model or search service is called.</p>}
    {!bootstrap || !prompts ? <p className="loading">Preparing controls…</p> : <>
      <section className="setup card"><div className="section-heading"><div><p className="eyebrow">Starting snapshot</p><h2>Matter and configuration</h2></div><div className="actions"><button className="secondary" onClick={() => { setQuestion(""); setSources([]); }}>Clear matter</button><button onClick={start} disabled={busy || inFlight}>Run comparison</button></div></div>
        <label>Question<textarea value={question} onChange={(event) => setQuestion(event.target.value)} rows={4} placeholder="Describe the product question…" /></label>
        <div className="source-controls"><div><label>Add a web source<div className="inline-input"><input value={url} type="url" placeholder="https://…" onChange={(event) => setUrl(event.target.value)} onKeyDown={(event) => { if (event.key === "Enter") { event.preventDefault(); addUrl(); } }} /><button className="secondary" onClick={addUrl}>Add URL</button></div></label></div><label className="file-input">Add .txt, .md, or text PDF<input type="file" accept=".txt,.md,.pdf,text/plain,text/markdown,application/pdf" multiple onChange={addFiles} /></label></div>
        <ul className="sources">{sources.map((source, index) => <li key={`${sourceKey(source)}-${index}`}><span><strong>{source.kind === "url" ? "Web" : source.name}</strong><small>{source.kind === "url" ? source.value : source.kind === "local_document" ? "Text PDF" : `${source.value.length.toLocaleString()} characters`}</small></span><button className="icon-button" aria-label={`Remove ${source.name ?? source.value}`} onClick={() => setSources((items) => items.filter((_, itemIndex) => itemIndex !== index))}>×</button></li>)}{!sources.length && <li className="empty">No starting sources selected.</li>}</ul>
        <div className="selectors"><label>Provider<select value={model.provider} onChange={(event) => selectProvider(event.target.value)}>{bootstrap.providers.map((item) => <option key={item.name} value={item.name}>{item.name}</option>)}</select></label><label>Model<select value={model.model} onChange={(event) => setModel((current) => ({ ...current, model: event.target.value }))}>{(provider?.models ?? []).map((item) => <option key={item}>{item}</option>)}</select></label><label>Reasoning effort<select value={model.effort} onChange={(event) => setModel((current) => ({ ...current, effort: event.target.value }))}>{(provider?.efforts.length ? provider.efforts : ["default"]).map((item) => <option key={item}>{item}</option>)}</select></label></div>
      </section>
      {bootstrap.reasoning?.enabled && <section className="editor card" aria-label="Experimental legal skill">
        <p className="eyebrow">Experimental · explicit selection</p><h2>Legal procedure skill</h2>
        <label>Workflow / skill / version<select value={selectedSkill?.id ?? ""} onChange={(event) => {
          setSkillVersion(event.target.value); setSkillDraft(compatibleSkills.find((item) => item.id === event.target.value)?.core ?? "");
        }}><option value="">No skill selected</option>{compatibleSkills.map((item) => <option key={item.id} value={item.id}>{item.workflow_id} / {item.skill_id} / {item.version} · {item.status}</option>)}</select></label>
        <p className="hint">The selected procedure goes to both Raw and Staged. Each conversation keeps its starting version. Run skill learning from the CLI.</p>
        {selectedSkill && <><label>Skill Markdown draft<textarea className="code-editor" rows={8} spellCheck={false} value={skillDraft} onChange={(event) => setSkillDraft(event.target.value)} /></label><button onClick={saveSkillDraft} disabled={busy}>Save a new draft version</button></>}
      </section>}
      <section className="editor card"><div className="section-heading"><div><p className="eyebrow">Editable instructions</p><h2>Prompts and harness</h2></div><button onClick={savePrompts} disabled={busy}>Save {tabs.find(([key]) => key === tab)?.[2]}</button></div><div className="tabs">{tabs.map(([key, name]) => <button className={tab === key ? "active" : ""} onClick={() => setTab(key)} key={key}>{name}</button>)}</div><label className="editor-label">{tabs.find(([key]) => key === tab)?.[1]} {tabs.find(([key]) => key === tab)?.[2]}<textarea className="code-editor" value={prompts[tab]} onChange={(event) => setPrompts({ ...prompts, [tab]: event.target.value })} rows={12} spellCheck={false} /></label><p className="hint">TOML errors are shown plainly and leave the last valid saved configuration in place.</p></section>
      {run?.condition.reasoning_skill && <p className="notice" aria-label="Frozen skill version">Experimental skill: {run.condition.reasoning_skill.workflow_id} / {run.condition.reasoning_skill.skill_id} / {run.condition.reasoning_skill.version}</p>}
      {run && <aside className="run-strip" aria-label="Frozen run condition"><span><b>Run</b> <code>{run.run_id}</code></span><span><b>Turn</b> {run.turn}</span><span><b>Model</b> {run.condition.provider} / {run.condition.model} / {run.condition.effort}</span><span><b>Memory</b> {run.condition.memory_strategy}</span><span><b>Selection</b> {run.condition.research_selection}</span>{isWorkspaceCondition(run.condition) && <span><b>Workspace</b> {workspaceSettingsText(run.condition.workspace)}</span>}<span><b>Stage notes</b> {isWorkspaceCondition(run.condition) ? "not used" : run.condition.carry_stage_notes ? "carried" : "withheld"}</span></aside>}
      {run?.diagnostics.length ? <section className="notice"><b>Run diagnostics</b><ul>{run.diagnostics.map((diagnostic, index) => <li key={index}>{diagnostic}</li>)}</ul></section> : null}
      <section className="comparison"><div className="section-heading"><div><p className="eyebrow">Current turn {run ? `· ${run.turn}` : ""}</p><h2>Parallel answers</h2></div>{run && <div className="actions">{(run.raw.status === "running" || run.staged.status === "running") && <button className="secondary cancel" onClick={cancel} disabled={busy}>Answer now</button>}<button onClick={evaluate} disabled={busy || inFlight || run.evaluation.status === "running" || (run.raw.status === "no_answer" && run.staged.status === "no_answer")}>Evaluate both</button></div>}</div><div className="arms">{(["raw", "staged"] as Arm[]).map((arm) => <ArmPanel key={arm} arm={arm} condition={run?.condition} snapshot={run?.[arm] ?? { status: "idle", messages: [], calls: 0, latency_ms: 0, diagnostics: [] }} />)}</div>
        {run && <form className="follow-up" onSubmit={sendFollowUp}><label>Broadcast follow-up<input value={followUp} disabled={busy || inFlight} onChange={(event) => setFollowUp(event.target.value)} placeholder="e.g., Format this as a concise product checklist." /></label><button disabled={busy || inFlight || !followUp.trim()}>Send to both</button></form>}
      </section>
      {run?.evaluation.status && run.evaluation.status !== "idle" && <section className="evaluation card"><div className="section-heading"><div><p className="eyebrow">Paired evaluation</p><h2>{run.evaluation.status === "complete" ? "Quality profile" : label(run.evaluation.status)}</h2></div></div>{run.evaluation.error && <p className="notice">{run.evaluation.error}</p>}<div className="profiles">{(["raw", "staged"] as Arm[]).map((arm) => { const aggregateDelta = run.evaluation.aggregate_deltas?.[arm]; const incremental = incrementalResourceText(run.evaluation.incremental_resources?.[arm]); return <article className="profile" key={arm}><h3>{arm === "raw" ? "Raw" : "Staged"}</h3><strong className="aggregate">{run.evaluation.aggregates?.[arm] != null ? `${run.evaluation.aggregates[arm]?.toFixed(1)} / 100${aggregateDelta != null ? ` (${aggregateDelta >= 0 ? "+" : ""}${aggregateDelta.toFixed(1)})` : ""}` : "Not scored"}</strong>{incremental && <p className="incremental"><span>{run.turn > 0 ? "Since prior evaluation" : "This evaluated response"}</span>{incremental}</p>}{dimensions.map((dimension) => { const score = run.evaluation.profiles?.[arm]?.[dimension]; return <div className="score" key={dimension}><span>{label(dimension)}</span><b>{score ? `${score.score}${score.delta != null ? ` (${score.delta >= 0 ? "+" : ""}${score.delta})` : ""}` : "—"}</b>{score?.rationale && <small>{score.rationale}</small>}</div>; })}{run.evaluation.findings?.[arm]?.length ? <ul>{run.evaluation.findings[arm]?.map((finding, index) => <li key={index}>{finding}</li>)}</ul> : null}</article>; })}</div>{run.evaluation.comparison && <p className="comparison-note">{run.evaluation.comparison}</p>}</section>}
      {run && <section className="trace card"><details onToggle={(event) => {
        if (event.currentTarget.open && trace?.run_id !== run.run_id && !traceLoading) void loadTrace();
      }}><summary>Trace · {run.event_count} event{run.event_count === 1 ? "" : "s"}</summary><div className="actions"><button className="secondary" onClick={() => void loadTrace()} disabled={traceLoading}>{traceLoading ? "Loading trace…" : "Refresh trace"}</button></div>{traceError && <p className="notice">Could not load trace: {traceError}</p>}{(trace?.trace_errors ?? run.trace_errors).length ? <ul>{(trace?.trace_errors ?? run.trace_errors).map((error, index) => <li key={index}>{error}</li>)}</ul> : null}{trace?.run_id === run.run_id ? <ol>{trace.events.map((event, index) => <li key={index}><code>{JSON.stringify(event)}</code></li>)}</ol> : !traceLoading && <p className="empty">Open or refresh this section to load the full trace.</p>}</details></section>}
    </>}
    </>}
  </main>;
}
