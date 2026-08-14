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
  };
  raw: ArmSnapshot;
  staged: ArmSnapshot;
  evaluation: EvaluationSnapshot;
  action_running: boolean;
  events: Array<Record<string, unknown>>;
}

export interface BootstrapData {
  question: string;
  sources: SourceInput[];
  model: ModelChoice;
  providers: Array<{ name: string; models: string[]; efforts: string[] }>;
  prompts: PromptFiles;
}
