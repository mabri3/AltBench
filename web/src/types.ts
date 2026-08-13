export type Arm = "raw" | "staged";

export interface ModelChoice {
  provider: string;
  model: string;
  effort: string;
}

export interface SourceInput {
  kind: "url" | "local_text";
  value: string;
  name?: string;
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

export interface RunSnapshot {
  run_id: string;
  turn: number;
  raw: ArmSnapshot;
  staged: ArmSnapshot;
  evaluation: EvaluationSnapshot;
  events: Array<Record<string, unknown>>;
}

export interface BootstrapData {
  question: string;
  sources: SourceInput[];
  model: ModelChoice;
  providers: Array<{ name: string; models: string[]; efforts: string[] }>;
  prompts: PromptFiles;
}
