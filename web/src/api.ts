import type {
  BootstrapData, HistoryAnnotationPatch, PromptFiles, RunHistory, RunSnapshot, RunTrace, StartRunRequest,
  ReasoningCatalog,
} from "./types";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`/api${path}`, {
    headers: { "Content-Type": "application/json", ...(init?.headers ?? {}) },
    ...init,
  });
  if (!response.ok) {
    const body = await response.text();
    throw new Error(body || `Request failed (${response.status})`);
  }
  return response.json() as Promise<T>;
}

export const api = {
  reasoningSkills: () => request<ReasoningCatalog>("/reasoning/skills"),
  saveReasoningDraft: (parent_id: string, core: string) =>
    request<{ status: string; version_id: string; catalog: ReasoningCatalog }>("/reasoning/drafts", { method: "POST", body: JSON.stringify({ parent_id, core }) }),
  bootstrap: () => request<BootstrapData>("/bootstrap"),
  savePrompts: (prompts: PromptFiles) =>
    request<BootstrapData>("/prompts", { method: "POST", body: JSON.stringify(prompts) }),
  startRun: (run: StartRunRequest) =>
    request<RunSnapshot>("/runs", { method: "POST", body: JSON.stringify(run) }),
  run: (runId: string) => request<RunSnapshot>(`/runs/${encodeURIComponent(runId)}`),
  trace: (runId: string) => request<RunTrace>(`/runs/${encodeURIComponent(runId)}/trace`),
  cancel: (runId: string) =>
    request<RunSnapshot>(`/runs/${encodeURIComponent(runId)}/cancel`, { method: "POST" }),
  followUp: (runId: string, message: string) =>
    request<RunSnapshot>(`/runs/${encodeURIComponent(runId)}/follow-ups`, {
      method: "POST",
      body: JSON.stringify({ message }),
    }),
  evaluate: (runId: string) =>
    request<RunSnapshot>(`/runs/${encodeURIComponent(runId)}/evaluate`, { method: "POST" }),
  history: () => request<RunHistory>("/history"),
  updateHistory: (runId: string, turn: number, patch: HistoryAnnotationPatch) =>
    request<RunHistory>(`/history/${encodeURIComponent(runId)}/turns/${turn}`, {
      method: "PATCH",
      body: JSON.stringify(patch),
    }),
  historyCsvUrl: (includeExcluded: boolean) =>
    `/api/history.csv?include_excluded=${includeExcluded ? "true" : "false"}`,
};
