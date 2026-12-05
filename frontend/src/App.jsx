
import { useState } from "react";
import {
  Activity, BarChart3, BrainCircuit, ChevronDown, CircleHelp,
  Command, FileText, GitBranch, Layers3, MessageSquare,
  Plus, Search, Settings, Sparkles, Users, Zap
} from "lucide-react";
import "./App.css";

const agents = [
  { id: "rafi", name: "Rafi", role: "Analytical thinker", color: "#a88cff", x: 20, y: 24 },
  { id: "mira", name: "Mira", role: "Supportive voice", color: "#f2a18d", x: 78, y: 21 },
  { id: "sami", name: "Sami", role: "Creative mind", color: "#77b8df", x: 79, y: 76 },
  { id: "nila", name: "Nila", role: "Thoughtful observer", color: "#80c9aa", x: 20, y: 77 },
];

const topics = ["Exam Stress", "Online Learning", "Social Media", "AI in Education", "University Life"];

function App() {
  const [page, setPage] = useState("Overview");
  const [topic, setTopic] = useState("Exam Stress");
  const [rounds, setRounds] = useState(2);
  const [conversation, setConversation] = useState(null);
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [analysisLoading, setAnalysisLoading] = useState(false);
  const [error, setError] = useState("");
  const [analysisError, setAnalysisError] = useState("");

  async function startSimulation() {
    setLoading(true);
    setAnalysisLoading(false);
    setError("");
    setAnalysisError("");
    setConversation(null);
    setAnalysis(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/simulations", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic, rounds }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not start the simulation.");
      }

      setConversation(data);
      setAnalysisLoading(true);

      const analysisResponse = await fetch("http://127.0.0.1:8000/api/analysis", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });

      const analysisData = await analysisResponse.json();

      if (!analysisResponse.ok) {
        throw new Error(analysisData.detail || "Analysis could not be completed.");
      }

      setAnalysis(analysisData);

    } catch (err) {
      if (conversation === null && !error) {
        // The conversation may already have been generated.
        // Preserve it if analysis was the part that failed.
      }
      setAnalysisError(
        err.message || "Unable to complete the analysis."
      );

      if (!conversation) {
        setError(err.message || "Unable to connect to the backend.");
      }
    } finally {
      setLoading(false);
      setAnalysisLoading(false);
    }
  }

  return (
    <div className="workspace">
      <aside className="rail">
        <div className="logo"><BrainCircuit size={22} /></div>
        <div className="rail-divider" />
        <button className={page === "Overview" ? "rail-button selected" : "rail-button"} onClick={() => setPage("Overview")} title="Overview"><Layers3 /></button>
        <button className={page === "Simulation" ? "rail-button selected" : "rail-button"} onClick={() => setPage("Simulation")} title="Simulation"><GitBranch /></button>
        <button className={page === "Analysis" ? "rail-button selected" : "rail-button"} onClick={() => setPage("Analysis")} title="Analysis"><BarChart3 /></button>
        <div className="rail-spacer" />
        <button className="rail-button" title="Help"><CircleHelp /></button>
        <button className="rail-button" title="Settings"><Settings /></button>
        <div className="rail-profile">CV</div>
      </aside>

      <main className="main-workspace">
        <header className="topbar">
          <div className="brand-name">
            <span>CLASSVERSE</span>
            <span className="brand-sub"> / AI RESEARCH WORKSPACE</span>
          </div>
          <div className="top-actions">
            <div className="system-status"><span /> SYSTEM READY</div>
            <button className="top-icon"><Search size={17} /></button>
            <button className="top-icon"><Command size={17} /></button>
            <button className="user-chip">CV <ChevronDown size={13} /></button>
          </div>
        </header>

        <div className="toolbar">
          <div className="toolbar-left">
            <span className="workspace-path">WORKSPACE</span>
            <span className="path-slash">/</span>
            <strong>{page}</strong>
          </div>
          <div className="toolbar-right">
            <button className="toolbar-button" onClick={() => setPage("Simulation")}><Plus size={15} /> New simulation</button>
            <button className="toolbar-button subtle" onClick={() => setPage("Analysis")}><Activity size={15} /> Analysis lab</button>
          </div>
        </div>

        {page === "Overview" && (
          <Overview topic={topic} setPage={setPage} />
        )}

        {page === "Simulation" && (
          <Simulation
            topic={topic}
            setTopic={setTopic}
            rounds={rounds}
            setRounds={setRounds}
            onStart={startSimulation}
            loading={loading}
            analysisLoading={analysisLoading}
            error={error}
            analysisError={analysisError}
            conversation={conversation}
          />
        )}

        {page === "Analysis" && (
          <Analysis
            analysis={analysis}
            loading={analysisLoading}
            error={analysisError}
            conversation={conversation}
          />
        )}
      </main>
    </div>
  );
}

function Overview({ topic, setPage }) {
  return (
    <div className="overview-layout">
      <section className="graph-section">
        <div className="section-topline">
          <div>
            <div className="eyebrow"><Sparkles size={12} /> MULTI-AGENT INTELLIGENCE</div>
            <h1>Conversation <span>ecosystem.</span></h1>
            <p className="muted">Explore the relationships between AI student perspectives.</p>
          </div>
          <div className="graph-actions">
            <button className="square-action"><Plus size={16} /></button>
            <button className="square-action"><GitBranch size={16} /></button>
            <button className="square-action"><Layers3 size={16} /></button>
          </div>
        </div>

        <div className="graph-toolbar">
          <span><span className="tiny-dot" /> DISCUSSION MAP</span>
          <span>4 PARTICIPANTS <i /> 1 TOPIC</span>
        </div>

        <div className="network">
          <svg className="network-lines" viewBox="0 0 700 480" preserveAspectRatio="none">
            <defs>
              <linearGradient id="lineGlow">
                <stop offset="0%" stopColor="#a88cff" stopOpacity=".1"/>
                <stop offset="50%" stopColor="#65d6c1" stopOpacity=".8"/>
                <stop offset="100%" stopColor="#a88cff" stopOpacity=".1"/>
              </linearGradient>
            </defs>
            {agents.map((agent) => {
              const x = agent.x * 7;
              const y = agent.y * 4.8;
              return (
                <g key={agent.id}>
                  <path d={`M350 240 Q${x} 240 ${x} ${y}`} stroke="url(#lineGlow)" strokeWidth="1.5" fill="none"/>
                  <circle cx={x} cy={y} r="3" fill={agent.color}/>
                </g>
              );
            })}
            <path d="M140 115 Q350 50 560 110" stroke="#ffffff18" strokeDasharray="3 8" fill="none"/>
            <path d="M140 370 Q350 440 560 370" stroke="#ffffff18" strokeDasharray="3 8" fill="none"/>
            <circle cx="350" cy="240" r="105" stroke="#ffffff10" fill="none"/>
            <circle cx="350" cy="240" r="145" stroke="#ffffff09" strokeDasharray="3 8" fill="none"/>
          </svg>

          <div className="central-node">
            <div className="central-icon"><BrainCircuit size={29}/></div>
            <span>DISCUSSION TOPIC</span>
            <strong>{topic}</strong>
            <small>CLASSROOM SIMULATION</small>
          </div>

          {agents.map((agent) => (
            <div
              key={agent.id}
              className="graph-agent"
              style={{ left: `${agent.x}%`, top: `${agent.y}%`, "--agent-color": agent.color }}
            >
              <div className="graph-agent-avatar">{agent.name[0]}</div>
              <div className="graph-agent-info">
                <strong>{agent.name}</strong>
                <span>{agent.role}</span>
              </div>
              <span className="node-status" />
            </div>
          ))}

          <div className="graph-legend">
            <span><i className="legend-agent"/> AI PARTICIPANT</span>
            <span><i className="legend-connection"/> CONNECTION</span>
          </div>
        </div>

        <div className="graph-footer">
          <span><Activity size={14}/> NETWORK VISUALIZATION</span>
          <span>LIVE INTERACTION MAP · PREVIEW</span>
        </div>
      </section>

      <aside className="insight-panel">
        <div className="panel-heading">
          <div>
            <div className="eyebrow"><Zap size={12}/> WORKSPACE OVERVIEW</div>
            <h2>ClassVerse</h2>
          </div>
          <span className="panel-menu">•••</span>
        </div>

        <div className="featured-card">
          <div className="featured-label"><BrainCircuit size={15}/> RESEARCH ENVIRONMENT</div>
          <h3>Four minds.<br/>One conversation.</h3>
          <p>Observe how different AI student personas discuss a shared classroom topic.</p>
          <button onClick={() => setPage("Simulation")}>Explore simulation <span>↗</span></button>
        </div>

        <div className="panel-section-title">RESEARCH INDICATORS <span>01 — 03</span></div>
        <div className="metric-grid">
          <Metric icon={MessageSquare} value="—" label="Simulations" />
          <Metric icon={FileText} value="—" label="Messages" />
          <Metric icon={Users} value="04" label="AI participants" />
          <Metric icon={Activity} value="03" label="NLP modules" />
        </div>

        <div className="panel-section-title">ANALYSIS MODULES</div>
        <div className="module-row">
          <div className="module-icon purple"><Activity size={16}/></div>
          <div><strong>Sentiment analysis</strong><span>Emotional classification</span></div>
          <span className="module-arrow">↗</span>
        </div>
        <div className="module-row">
          <div className="module-icon teal"><Zap size={16}/></div>
          <div><strong>Topic relevance</strong><span>Contextual alignment</span></div>
          <span className="module-arrow">↗</span>
        </div>
        <div className="module-row">
          <div className="module-icon blue"><GitBranch size={16}/></div>
          <div><strong>Repetition analysis</strong><span>Message similarity</span></div>
          <span className="module-arrow">↗</span>
        </div>

        <div className="panel-bottom">
          <div className="bottom-icon"><Sparkles size={16}/></div>
          <div><strong>Ready to explore?</strong><span>Start a classroom simulation.</span></div>
          <button onClick={() => setPage("Simulation")}>→</button>
        </div>
      </aside>
    </div>
  );
}

function Metric({ icon: Icon, value, label }) {
  return (
    <div className="metric">
      <Icon size={15}/>
      <strong>{value}</strong>
      <span>{label}</span>
    </div>
  );
}

function Simulation({
  topic,
  setTopic,
  rounds,
  setRounds,
  onStart,
  loading,
  analysisLoading,
  error,
  analysisError,
  conversation
}) {
  return (
    <div className="subpage">
      <div className="eyebrow"><GitBranch size={13}/> SIMULATION ENVIRONMENT</div>
      <h1>Configure your <span>classroom.</span></h1>
      <p className="muted">Choose a topic and set the discussion parameters.</p>

      <div className="config-layout">
        <section className="dark-card config-card">
          <div className="card-overline">01 / DISCUSSION PARAMETERS</div>
          <h2>Set the conversation in motion.</h2>

          <label>DISCUSSION TOPIC</label>
          <select value={topic} onChange={e => setTopic(e.target.value)}>
            {topics.map(t => <option key={t}>{t}</option>)}
          </select>

          <label>NUMBER OF ROUNDS</label>
          <select value={rounds} onChange={e => setRounds(Number(e.target.value))}>
            {[1,2,3,4,5].map(n => <option key={n} value={n}>{n} {n === 1 ? "round" : "rounds"}</option>)}
          </select>

          <div className="config-summary">
            <Sparkles size={18}/>
            <div>
              <strong>Simulation preview</strong>
              <span>4 participants · {rounds * 4} expected messages</span>
            </div>
          </div>

          <button
            className="launch-button"
            onClick={onStart}
            disabled={loading}
          >
            <Plus size={16}/>
            {loading ? "Generating discussion..." : "Start simulation"}
          </button>

          {error && <p style={{ color: "#ff8585", marginTop: "12px" }}>{error}</p>}

          {analysisLoading && (
            <p className="disabled-note">Discussion complete. Running NLP analysis...</p>
          )}

          {analysisError && (
            <p style={{ color: "#ff8585", marginTop: "12px" }}>
              Analysis: {analysisError}
            </p>
          )}
        </section>

        <section className="dark-card participants">
          <div className="card-overline">02 / PARTICIPANTS</div>
          <h2>The minds in the room.</h2>
          {agents.map((agent, i) => (
            <div className="participant" key={agent.id}>
              <div className="participant-avatar" style={{color: agent.color, borderColor: agent.color + "55"}}>{agent.name[0]}</div>
              <div><strong>{agent.name}</strong><span>{agent.role}</span></div>
              <small>0{i+1}</small>
            </div>
          ))}
        </section>
      </div>

      {conversation && (
        <section className="dark-card" style={{ marginTop: "24px", padding: "24px" }}>
          <div className="card-overline">03 / GENERATED DISCUSSION</div>
          <h2>{conversation.topic}</h2>
          <p className="muted">
            {conversation.message_count} messages · {conversation.rounds} rounds
          </p>

          <div style={{ display: "grid", gap: "14px", marginTop: "20px" }}>
            {conversation.messages?.map((message, index) => {
              const agent = agents.find(a => a.id === message.agent_id);
              const agentColor = agent?.color || "#a88cff";

              return (
                <div key={message.message_id ?? index} style={{
                  padding: "16px",
                  border: "1px solid #ffffff18",
                  borderRadius: "12px",
                  background: "#ffffff08"
                }}>
                  <div style={{ display: "flex", alignItems: "center", gap: "10px", marginBottom: "10px" }}>
                    <span style={{
                      width: "30px",
                      height: "30px",
                      display: "grid",
                      placeItems: "center",
                      borderRadius: "50%",
                      background: `${agentColor}22`,
                      color: agentColor,
                      fontWeight: 700
                    }}>
                      {(message.agent_name || "A")[0]}
                    </span>
                    <strong>{message.agent_name || message.agent_id}</strong>
                    <span style={{ color: "#999", fontSize: "12px" }}>
                      Round {message.round ?? "—"}
                    </span>
                  </div>
                  <p style={{ lineHeight: 1.7, margin: 0 }}>{message.text}</p>
                </div>
              );
            })}
          </div>
        </section>
      )}
    </div>
  );
}

function Analysis({ analysis, loading, error, conversation }) {
  if (loading) {
    return (
      <div className="subpage">
        <div className="eyebrow"><BarChart3 size={13}/> NLP INTELLIGENCE</div>
        <h1>Understanding the <span>conversation.</span></h1>
        <p className="muted">Running the three NLP analysis modules...</p>
        <div className="analysis-placeholder">
          <Activity size={25}/>
          <strong>Analyzing messages</strong>
          <span>Please wait while sentiment, relevance and repetition are calculated.</span>
        </div>
      </div>
    );
  }

  if (error && !analysis) {
    return (
      <div className="subpage">
        <div className="eyebrow"><BarChart3 size={13}/> NLP INTELLIGENCE</div>
        <h1>Understand the <span>conversation.</span></h1>
        <div className="analysis-placeholder">
          <CircleHelp size={25}/>
          <strong>Analysis could not be completed</strong>
          <span>{error}</span>
        </div>
      </div>
    );
  }

  if (!analysis) {
    return (
      <div className="subpage">
        <div className="eyebrow"><BarChart3 size={13}/> NLP INTELLIGENCE</div>
        <h1>Understand the <span>conversation.</span></h1>
        <p className="muted">Three analytical perspectives. One unified view.</p>
        <div className="analysis-modules">
          <div className="dark-card analysis-module"><Activity/><span>01 / SENTIMENT</span><h2>Emotional landscape</h2><p>Classify messages as positive, negative, neutral, or mixed.</p></div>
          <div className="dark-card analysis-module"><Zap/><span>02 / RELEVANCE</span><h2>Topic alignment</h2><p>Measure how closely each message relates to the discussion.</p></div>
          <div className="dark-card analysis-module"><GitBranch/><span>03 / REPETITION</span><h2>Idea overlap</h2><p>Identify exact and lexically similar repeated messages.</p></div>
        </div>
        <div className="analysis-placeholder">
          <BarChart3 size={25}/>
          <strong>Awaiting a completed simulation</strong>
          <span>Run a discussion to populate the analysis workspace.</span>
        </div>
      </div>
    );
  }

  const sentiment = analysis.sentiment;
  const relevance = analysis.relevance;
  const repetition = analysis.repetition;

  const sentimentColors = {
    positive: "#80c9aa",
    negative: "#f28b8b",
    neutral: "#77b8df",
    mixed: "#a88cff"
  };

  return (
    <div className="subpage">
      <div className="eyebrow"><BarChart3 size={13}/> NLP INTELLIGENCE</div>
      <h1>Understand the <span>conversation.</span></h1>
      <p className="muted">
        Analysis results for {analysis.topic || conversation?.topic}.
      </p>

      <div className="analysis-modules">
        <div className="dark-card analysis-module">
          <Activity/>
          <span>01 / SENTIMENT</span>
          <h2>Emotional landscape</h2>
          <p>{sentiment.message_count} messages classified.</p>
          <div style={{ display: "grid", gap: "12px", marginTop: "18px" }}>
            {Object.entries(sentiment.summary || {}).map(([label, count]) => (
              <div key={label} style={{ display: "flex", justifyContent: "space-between", gap: "12px" }}>
                <span style={{ color: sentimentColors[label] || "#ddd", textTransform: "capitalize" }}>{label}</span>
                <strong>{count}</strong>
              </div>
            ))}
          </div>
        </div>

        <div className="dark-card analysis-module">
          <Zap/>
          <span>02 / RELEVANCE</span>
          <h2>Topic alignment</h2>
          <p>Keyword-based topic relevance evidence.</p>
          <div style={{ marginTop: "18px" }}>
            <strong style={{ fontSize: "28px" }}>
              {Math.round((relevance.average_relevance || 0) * 100)}%
            </strong>
            <p>Average relevance evidence score</p>
            <p>{relevance.relevant_message_count} relevant messages</p>
            <p>{relevance.less_relevant_message_count} less relevant messages</p>
          </div>
        </div>

        <div className="dark-card analysis-module">
          <GitBranch/>
          <span>03 / REPETITION</span>
          <h2>Idea overlap</h2>
          <p>Exact and lexically similar repetition.</p>
          <div style={{ marginTop: "18px" }}>
            <strong style={{ fontSize: "28px" }}>{repetition.repeated_message_count}</strong>
            <p>Messages with detected repetition</p>
            <p>{repetition.non_repeated_message_count} non-repeated messages</p>
          </div>
        </div>
      </div>

      <section className="dark-card" style={{ marginTop: "24px", padding: "24px" }}>
        <div className="card-overline">MESSAGE-LEVEL RESULTS</div>
        <h2>Individual message analysis</h2>

        <div style={{ display: "grid", gap: "16px", marginTop: "20px" }}>
          {(sentiment.results || []).map((result, index) => {
            const relevanceResult = relevance.results?.find(
              item => item.message_id === result.message_id
            );
            const repetitionResult = repetition.results?.find(
              item => item.message_id === result.message_id
            );

            return (
              <div key={result.message_id ?? index} style={{
                padding: "16px",
                border: "1px solid #ffffff18",
                borderRadius: "12px",
                background: "#ffffff08"
              }}>
                <div style={{
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                  flexWrap: "wrap",
                  gap: "10px",
                  marginBottom: "12px"
                }}>
                  <strong>{result.agent_name || result.agent_id}</strong>
                  <div style={{ display: "flex", flexWrap: "wrap", gap: "8px" }}>
                    <span style={{
                      color: sentimentColors[result.sentiment] || "#ddd",
                      fontSize: "12px"
                    }}>
                      {result.sentiment} · {Math.round((result.confidence || 0) * 100)}% confidence
                    </span>
                    <span style={{ color: "#80c9aa", fontSize: "12px" }}>
                      {relevanceResult?.relevance_label || "—"} relevance
                    </span>
                    <span style={{ color: "#a88cff", fontSize: "12px" }}>
                      {repetitionResult?.has_repetition ? "Repeated" : "Not repeated"}
                    </span>
                  </div>
                </div>

                <p style={{ lineHeight: 1.7, margin: 0 }}>
                  {result.text}
                </p>

                {relevanceResult?.matched_keywords?.length > 0 && (
                  <p style={{ color: "#999", fontSize: "12px", marginTop: "12px" }}>
                    Matched keywords: {relevanceResult.matched_keywords.join(", ")}
                  </p>
                )}
              </div>
            );
          })}
        </div>
      </section>
    </div>
  );
}

export default App;
