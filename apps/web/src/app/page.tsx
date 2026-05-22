import styles from "./page.module.css";

export const dynamic = "force-dynamic";

type HealthResponse = {
  status: string;
  service: string;
  environment: string;
  time: string;
};

type HealthResult =
  | { ok: true; data: HealthResponse; url: string }
  | { ok: false; error: string; url: string };

async function fetchHealth(): Promise<HealthResult> {
  const apiBaseUrl =
    process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";
  const url = `${apiBaseUrl.replace(/\/$/, "")}/health`;

  try {
    const response = await fetch(url, { cache: "no-store" });
    if (!response.ok) {
      return { ok: false, error: `HTTP ${response.status}`, url };
    }
    const data = (await response.json()) as HealthResponse;
    return { ok: true, data, url };
  } catch (error) {
    const message = error instanceof Error ? error.message : "Request failed";
    return { ok: false, error: message, url };
  }
}

export default async function Home() {
  const health = await fetchHealth();
  const checkedAt = new Date().toISOString();
  const statusLabel = health.ok ? "Healthy" : "Unavailable";

  return (
    <div className={styles.page}>
      <main className={styles.main}>
        <header className={styles.header}>
          <p className={styles.eyebrow}>PromptCompiler</p>
          <h1>Service Status</h1>
          <p className={styles.subhead}>
            Phase 1 foundation for API and dashboard connectivity.
          </p>
        </header>

        <section className={styles.statusCard}>
          <div className={styles.statusRow}>
            <div>
              <p className={styles.label}>Current status</p>
              <p className={styles.status}>
                <span
                  className={
                    health.ok ? styles.statusOk : styles.statusError
                  }
                />
                {statusLabel}
              </p>
            </div>
            <div className={styles.meta}>
              <p className={styles.label}>Last checked</p>
              <p className={styles.value}>{health.ok ? health.data.time : checkedAt}</p>
            </div>
          </div>

          <div className={styles.grid}>
            <div className={styles.tile}>
              <p className={styles.label}>Service</p>
              <p className={styles.value}>
                {health.ok ? health.data.service : "Unknown"}
              </p>
            </div>
            <div className={styles.tile}>
              <p className={styles.label}>Environment</p>
              <p className={styles.value}>
                {health.ok ? health.data.environment : "Unknown"}
              </p>
            </div>
            <div className={styles.tile}>
              <p className={styles.label}>Health endpoint</p>
              <p className={styles.value}>{health.url}</p>
            </div>
            <div className={styles.tile}>
              <p className={styles.label}>Details</p>
              <p className={styles.value}>
                {health.ok ? health.data.status : health.error}
              </p>
            </div>
            <div className={styles.tile}>
              <p className={styles.label}>Dashboard</p>
              <p className={styles.value}>
                <a href="/settings">Open settings</a>
              </p>
            </div>
            <div className={styles.tile}>
              <p className={styles.label}>Analyze</p>
              <p className={styles.value}>
                <a href="/analyze">Open analyzer</a>
              </p>
            </div>
          </div>
        </section>
      </main>
    </div>
  );
}
