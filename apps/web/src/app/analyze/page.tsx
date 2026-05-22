"use client";

import { useState } from "react";

import styles from "./page.module.css";

type AnalyzeComponent = {
  component_type: string;
  tokens: number;
  cost: number | null;
  pinned: boolean;
  source?: string | null;
};

type AnalyzeResponse = {
  trace_id: string;
  total_tokens: number;
  pinned_tokens: number;
  target_token_budget: number | null;
  budget_utilization: number | null;
  warnings: string[];
  component_counts: Record<string, number>;
  components: AnalyzeComponent[];
  total_cost: number | null;
  tokenizer: string;
};

const apiBaseUrl = (
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000"
).replace(/\/$/, "");
const devKey = process.env.NEXT_PUBLIC_DEV_API_KEY ?? "";
const authHeader = devKey ? { Authorization: `Bearer ${devKey}` } : undefined;

export default function AnalyzePage() {
  const [provider, setProvider] = useState("openai");
  const [model, setModel] = useState("gpt-4o-mini");
  const [message, setMessage] = useState("Analyze this prompt.");
  const [budget, setBudget] = useState(8000);
  const [status, setStatus] = useState("idle");
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<AnalyzeResponse | null>(null);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setStatus("loading");
    setError(null);
    setResult(null);
    try {
      const response = await fetch(`${apiBaseUrl}/v1/analyze`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          ...(authHeader ?? {}),
        },
        body: JSON.stringify({
          provider,
          model,
          messages: [{ role: "user", content: message }],
          target_token_budget: budget,
        }),
      });
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      const payload = (await response.json()) as AnalyzeResponse;
      setResult(payload);
      setStatus("ready");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Request failed");
      setStatus("error");
    }
  }

  return (
    <div className={styles.page}>
      <div className={styles.container}>
        <header className={styles.header}>
          <p className={styles.muted}>PromptCompiler</p>
          <h1>Prompt Analysis</h1>
          <p className={styles.muted}>
            Phase 3 MVP: token counts, pinned tokens, and cost estimation.
          </p>
        </header>

        <div className={styles.warning}>
          This screen uses a development API key from{" "}
          <strong>NEXT_PUBLIC_DEV_API_KEY</strong>.
        </div>

        <section className={styles.card}>
          <form onSubmit={handleSubmit}>
            <div className={styles.grid}>
              <div className={styles.field}>
                <label className={styles.label}>Provider</label>
                <input
                  className={styles.input}
                  value={provider}
                  onChange={(event) => setProvider(event.target.value)}
                />
              </div>
              <div className={styles.field}>
                <label className={styles.label}>Model</label>
                <input
                  className={styles.input}
                  value={model}
                  onChange={(event) => setModel(event.target.value)}
                />
              </div>
              <div className={styles.field}>
                <label className={styles.label}>Target token budget</label>
                <input
                  className={styles.input}
                  type="number"
                  min={1}
                  value={budget}
                  onChange={(event) => setBudget(Number(event.target.value))}
                />
              </div>
              <div className={styles.field}>
                <label className={styles.label}>Message</label>
                <textarea
                  className={styles.textarea}
                  value={message}
                  onChange={(event) => setMessage(event.target.value)}
                />
              </div>
            </div>

            <div className={styles.actions}>
              <button className={styles.button} type="submit">
                Analyze
              </button>
              <span className={styles.status}>
                {status === "loading" && "Analyzing..."}
                {status === "ready" && "Ready."}
                {status === "error" && "Failed."}
              </span>
              {error && <span className={styles.error}>{error}</span>}
            </div>
          </form>
        </section>

        {result && (
          <>
            <section className={styles.card}>
              <div className={styles.grid}>
                <div className={styles.field}>
                  <span className={styles.label}>Trace ID</span>
                  <span>{result.trace_id}</span>
                </div>
                <div className={styles.field}>
                  <span className={styles.label}>Tokenizer</span>
                  <span>{result.tokenizer}</span>
                </div>
                <div className={styles.field}>
                  <span className={styles.label}>Total tokens</span>
                  <span>{result.total_tokens}</span>
                </div>
                <div className={styles.field}>
                  <span className={styles.label}>Pinned tokens</span>
                  <span>{result.pinned_tokens}</span>
                </div>
                <div className={styles.field}>
                  <span className={styles.label}>Budget utilization</span>
                  <span>
                    {result.budget_utilization !== null
                      ? result.budget_utilization.toFixed(2)
                      : "n/a"}
                  </span>
                </div>
                <div className={styles.field}>
                  <span className={styles.label}>Estimated cost</span>
                  <span>
                    {result.total_cost !== null
                      ? `$${result.total_cost.toFixed(4)}`
                      : "n/a"}
                  </span>
                </div>
              </div>
            </section>

            {result.warnings.length > 0 && (
              <section className={styles.card}>
                <h3>Warnings</h3>
                <ul>
                  {result.warnings.map((warning) => (
                    <li key={warning}>{warning}</li>
                  ))}
                </ul>
              </section>
            )}

            <section className={styles.card}>
              <h3>Components</h3>
              <table className={styles.table}>
                <thead>
                  <tr>
                    <th>Type</th>
                    <th>Tokens</th>
                    <th>Cost</th>
                    <th>Pinned</th>
                  </tr>
                </thead>
                <tbody>
                  {result.components.map((component, index) => (
                    <tr key={`${component.component_type}-${index}`}>
                      <td>{component.component_type}</td>
                      <td>{component.tokens}</td>
                      <td>
                        {component.cost !== null
                          ? `$${component.cost.toFixed(4)}`
                          : "n/a"}
                      </td>
                      <td>
                        {component.pinned ? (
                          <span className={styles.pill}>Pinned</span>
                        ) : (
                          "—"
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </section>
          </>
        )}
      </div>
    </div>
  );
}
