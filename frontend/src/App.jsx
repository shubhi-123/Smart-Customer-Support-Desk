
import { useState } from "react";
import "./App.css";

const examples = [
  "How long does a refund take?",
  "My payment was deducted twice.",
  "Where can I track my package?",
];

function App() {
  const [query, setQuery] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!query.trim() || loading) return;

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch(
        "http://127.0.0.1:5000/api/tickets",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ query: query.trim() }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Unable to process ticket.");
      }

      setResult(data);
    } catch (err) {
      setError(
        "Could not process the request. Check that the backend is running and try again."
      );
    } finally {
      setLoading(false);
    }
  };

  const priorityClass = result?.priority?.toLowerCase() || "";

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark">S</div>
          <span>SmartDesk</span>
        </div>

        <div className="sidebar-section">
          <p className="sidebar-heading">WORKSPACE</p>

          <div className="nav-item active">
            <span className="nav-icon">▦</span>
            <span>Ticket workspace</span>
          </div>
        </div>

        <div className="sidebar-bottom">
          <div className="sidebar-note">
            <span className="status-dot" />
            <span>Support automation</span>
          </div>
          <p className="sidebar-version">SmartDesk · Prototype</p>
        </div>
      </aside>

      <div className="main-area">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <span>/</span> Ticket analysis
          </div>
          <div className="topbar-label">Customer support operations</div>
        </header>

        <main className="workspace">
          <section className="page-heading">
            <div>
              <p className="section-kicker">SUPPORT OPERATIONS</p>
              <h1>Ticket workspace</h1>
              <p className="page-description">
                Review customer requests and generate responses
                using the support knowledge base.
              </p>
            </div>
          </section>

          <div className="workspace-grid">
            <section className="panel request-panel">
              <div className="panel-heading">
                <div>
                  <h2>New support request</h2>
                  <p>Enter the customer's message below.</p>
                </div>
                <span className="step-label">01 / INPUT</span>
              </div>

              <form onSubmit={handleSubmit}>
                <label htmlFor="customer-query">
                  Customer message
                </label>

                <textarea
                  id="customer-query"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  placeholder="Describe the issue reported by the customer..."
                  rows={7}
                />

                <div className="input-footer">
                  <span>Use a clear description of the issue.</span>
                  <span>{query.length} characters</span>
                </div>

                <button
                  className="submit-button"
                  type="submit"
                  disabled={loading || !query.trim()}
                >
                  {loading ? "Analysing request..." : "Analyse ticket"}
                  {!loading && <span>→</span>}
                </button>
              </form>

              <div className="examples">
                <p>TRY AN EXAMPLE</p>
                {examples.map((example) => (
                  <button
                    type="button"
                    className="example-button"
                    key={example}
                    onClick={() => {
                      setQuery(example);
                      setResult(null);
                      setError("");
                    }}
                  >
                    {example}
                  </button>
                ))}
              </div>

              {error && (
                <div className="error-message">
                  {error}
                </div>
              )}
            </section>

            <section className="panel analysis-panel">
              {!result ? (
                <div className="empty-state">
                  <div className="empty-icon">▤</div>
                  <h2>Ticket analysis</h2>
                  <p>
                    Classification, priority assessment and
                    the suggested response will appear here
                    after you submit a request.
                  </p>
                  <span className="waiting-label">
                    WAITING FOR REQUEST
                  </span>
                </div>
              ) : (
                <>
                  <div className="panel-heading result-heading">
                    <div>
                      <span className="step-label">02 / ANALYSIS</span>
                      <h2>Ticket analysis</h2>
                    </div>

                    <span
                      className={`status-badge ${
                        result.status === "answered"
                          ? "answered"
                          : "pending"
                      }`}
                    >
                      {result.status.replaceAll("_", " ")}
                    </span>
                  </div>

                  <div className="classification">
                    <div className="detail-row">
                      <span>Category</span>
                      <strong>{result.category}</strong>
                    </div>

                    <div className="detail-row">
                      <span>Intent</span>
                      <strong>{result.intent}</strong>
                    </div>

                    <div className="detail-row">
                      <span>Priority</span>
                      <strong className={`priority ${priorityClass}`}>
                        {result.priority}
                      </strong>
                    </div>
                  </div>

                  <div className="response-block">
                    <h3>Suggested response</h3>

                    {result.status === "pending_human_review" ? (
                      <div className="review-notice">
                        <strong>Human review required</strong>
                        <p>{result.response}</p>
                      </div>
                    ) : (
                      <p>{result.response}</p>
                    )}
                  </div>

                  <div className="sources-block">
                    <h3>Knowledge sources</h3>

                    <div className="source-list">
                      {[...new Set(result.retrieved_sources || [])].map(
                        (source) => (
                          <span className="source-tag" key={source}>
                            {source}
                          </span>
                        )
                      )}

                      {(!result.retrieved_sources ||
                        result.retrieved_sources.length === 0) && (
                        <span className="no-sources">
                          No sources returned
                        </span>
                      )}
                    </div>
                  </div>

                  <div className="confidence-block">
                    <h3>Classification confidence</h3>
                    <div className="confidence-row">
                      <span>Category</span>
                      <strong>
                        {(result.category_confidence * 100).toFixed(1)}%
                      </strong>
                    </div>
                    <div className="confidence-row">
                      <span>Intent</span>
                      <strong>
                        {(result.intent_confidence * 100).toFixed(1)}%
                      </strong>
                    </div>
                  </div>
                </>
              )}
            </section>
          </div>
        </main>

        <footer className="footer">
          SmartDesk <span>·</span> Customer support automation
        </footer>
      </div>
    </div>
  );
}

export default App;
