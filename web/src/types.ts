export type Arm = "raw" | "staged";

export interface ModelChoice {
  provider: string;
  model: string;
  effort: string;
}

export interface SourceInput {
  kind: "url" | "local_text" | "local_document";
  value: string;
  name?: string;
  media_type?: string;
}

export interface PromptFiles {
  core: string;
  analyze: string;
  research: string;
  judge: string;
  harness: string;
}

export interface StartRunRequest {
  question: string;
  sources: SourceInput[];
  model: ModelChoice;
  prompts: PromptFiles;
  prompt_baseline?: PromptFiles;
  reasoning_selection?: { workflow_id: string; skill_id: string; version_id: string };
}

export interface ArmSnapshot {
  status: "idle" | "running" | "answered" | "no_answer" | "error";
  messages: Array<{ role: "user" | "assistant"; content: string }>;
  answer?: string;
  calls: number;
  latency_ms: number;
  tokens?: number;
  cost?: number;
  diagnostics: string[];
}

export interface DimensionScore {
  score: number;
  rationale: string;
  delta?: number;
}

export interface EvaluationSnapshot {
  status: "idle" | "running" | "complete" | "error";
  profiles?: Partial<Record<Arm, Record<string, DimensionScore>>>;
  aggregates?: Partial<Record<Arm, number>>;
  aggregate_deltas?: Partial<Record<Arm, number>>;
  incremental_resources?: Partial<Record<Arm, ResourceMetrics>>;
  findings?: Partial<Record<Arm, string[]>>;
  comparison?: string;
  error?: string;
}

export interface ResourceMetrics {
  calls: number;
  latency_ms: number;
  tokens?: number | null;
  cost?: number | null;
}

export interface WorkspaceCondition {
  max_iterations: number;
  min_iterations: number;
  max_pins: number;
  max_pin_chars: number;
  max_pin_slice_chars: number;
  review_on_finish: boolean;
  first_pass_instruction: string;
  second_pass_instruction: string;
}

export interface RunSnapshot {
  run_id: string;
  turn: number;
  condition: {
    provider: string;
    model: string;
    effort: string;
    memory_strategy: string;
    memory_policy: string;
    research_transports: string[];
    research_selection: "first_fetchable" | "model_selected";
    carry_stage_notes: boolean;
    stages: string[];
    workspace?: WorkspaceCondition;
    reasoning_skill?: { workflow_id: string; skill_id: string; version_id: string; version: string; status: string; content_hash: string };
  };
  raw: ArmSnapshot;
  staged: ArmSnapshot;
  evaluation: EvaluationSnapshot;
  action_running: boolean;
  diagnostics: string[];
  event_count: number;
  recent_events: Array<Record<string, unknown>>;
  trace_errors: string[];
}

export interface RunTrace {
  run_id: string;
  events: Array<Record<string, unknown>>;
  trace_errors: string[];
}

export type HistoryStatus = "evaluated" | "evaluation_error" | "setup_error" | "not_evaluated" | "no_answer";

export interface AppRevision {
  git_commit?: string | null;
  worktree_dirty?: boolean | null;
}

export interface HistoryObservation {
  key: string;
  run_id: string;
  turn: number;
  status: HistoryStatus;
  included: boolean;
  exclusion_reason: string;
  operator_note: string;
  setup_id: string;
  setup_sha256: string;
  run_started_at?: string | null;
  turn_started_at?: string | null;
  response_completed_at?: string | null;
  evaluated_at?: string | null;
  app_revision: AppRevision;
  question: string;
  model: ModelChoice;
  configuration: Record<string, unknown>;
  raw_status: string;
  staged_status: string;
  profiles: Partial<Record<Arm, Record<string, DimensionScore>>>;
  aggregates: Partial<Record<Arm, number>>;
  score_difference?: number | null;
  findings: Partial<Record<Arm, string[]>>;
  comparison: string;
  resources: Partial<Record<Arm, ResourceMetrics>>;
  diagnostics: string[];
}

export interface HistoryGroup {
  setup_id: string;
  setup_sha256: string;
  included_trials: number;
  first_run_at?: string | null;
  latest_run_at?: string | null;
  question: string;
  model: ModelChoice;
  configuration: Record<string, unknown>;
  raw_average?: number | null;
  staged_average?: number | null;
  score_difference?: number | null;
  observation_keys: string[];
}

export interface RunHistory {
  observations: HistoryObservation[];
  groups: HistoryGroup[];
  diagnostics: string[];
}

export interface HistoryAnnotationPatch {
  excluded?: boolean;
  exclusion_reason?: string;
  operator_note?: string;
}

export interface BootstrapData {
  question: string;
  sources: SourceInput[];
  model: ModelChoice;
  providers: Array<{ name: string; models: string[]; efforts: string[] }>;
  prompts: PromptFiles;
  reasoning?: ReasoningCatalog;
  fixture_mode?: boolean;
}

export interface ReasoningCatalog {
  enabled: boolean;
  workflows: string[];
  status: string;
  skills: Array<{ id: string; workflow_id: string; skill_id: string; version: string; learner_lane_id: string; status: string; model: ModelChoice; core: string }>;
}
