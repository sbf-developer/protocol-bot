import { useCallback, useEffect, useRef, useState } from "react";

interface ChatMessage {
  id: string;
  role: "user" | "bot";
  friendly: string;
  internal?: string;
  intent?: string;
  register?: string;
}

interface ChatApiResponse {
  friendly: string;
  internal: string;
  intent: string;
  slots: Record<string, unknown>;
  tone: string;
  session_id: string;
  turn: number;
}

const SUGGESTIONS = [
  "would you rather",
  "magic 8 ball will I have a good day",
  "rock paper scissors",
  "write a haiku",
  "compliment me",
  "useless fact",
  "pick pizza or pasta",
];

const SESSION_KEY = "autist-bot-session";

function uid() {
  return `${Date.now()}-${Math.random().toString(36).slice(2, 8)}`;
}

function renderMarkdownLite(text: string) {
  const parts = text.split(/(\*\*[^*]+\*\*|`[^`]+`)/g);
  return parts.map((part, i) => {
    if (part.startsWith("**") && part.endsWith("**")) {
      return <strong key={i}>{part.slice(2, -2)}</strong>;
    }
    if (part.startsWith("`") && part.endsWith("`")) {
      return (
        <code key={i} className="inline-code">
          {part.slice(1, -1)}
        </code>
      );
    }
    return part.split("\n").map((line, j, arr) => (
      <span key={`${i}-${j}`}>
        {line}
        {j < arr.length - 1 && <br />}
      </span>
    ));
  });
}

export default function App() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [devMode, setDevMode] = useState(false);
  const [sessionId, setSessionId] = useState(() => {
    return localStorage.getItem(SESSION_KEY) || "";
  });
  const [error, setError] = useState<string | null>(null);
  const bottomRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLTextAreaElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  useEffect(() => {
    if (sessionId) localStorage.setItem(SESSION_KEY, sessionId);
  }, [sessionId]);

  const send = useCallback(
    async (text: string) => {
      const trimmed = text.trim();
      if (!trimmed || loading) return;

      setError(null);
      setInput("");
      setLoading(true);

      const userMsg: ChatMessage = {
        id: uid(),
        role: "user",
        friendly: trimmed,
      };
      setMessages((prev) => [...prev, userMsg]);

      try {
        const res = await fetch("/api/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            message: trimmed,
            session_id: sessionId || undefined,
          }),
        });

        if (!res.ok) throw new Error(`Server error ${res.status}`);

        const data: ChatApiResponse = await res.json();
        if (!sessionId) setSessionId(data.session_id);

        const botMsg: ChatMessage = {
          id: uid(),
          role: "bot",
          friendly: data.friendly,
          internal: data.internal,
          intent: data.intent,
          register: data.tone,
        };
        setMessages((prev) => [...prev, botMsg]);
      } catch (e) {
        setError(e instanceof Error ? e.message : "Failed to send message");
      } finally {
        setLoading(false);
        inputRef.current?.focus();
      }
    },
    [loading, sessionId],
  );

  const reset = async () => {
    if (sessionId) {
      await fetch("/api/reset", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: sessionId }),
      });
    }
    localStorage.removeItem(SESSION_KEY);
    setSessionId("");
    setMessages([]);
    setError(null);
    inputRef.current?.focus();
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      send(input);
    }
  };

  const showWelcome = messages.length === 0 && !loading;

  return (
    <div className="app">
      <header className="header">
        <div className="header-left">
          <div className="logo">AB</div>
          <div>
            <h1>Autist Bot</h1>
            <p className="subtitle">Protocol English · local · no cloud</p>
          </div>
        </div>
        <div className="header-actions">
          <label className="toggle" title="Show internal protocol">
            <input
              type="checkbox"
              checked={devMode}
              onChange={(e) => setDevMode(e.target.checked)}
            />
            <span className="toggle-track" />
            <span className="toggle-label">Protocol</span>
          </label>
          <button className="btn-ghost" onClick={reset} type="button">
            New chat
          </button>
        </div>
      </header>

      <main className="chat-area">
        {showWelcome && (
          <div className="welcome">
            <h2>Explicit grammar. Friendly surface.</h2>
            <p>
              I parse your message into structured intents, compute the answer,
              then render it in natural English. Toggle <em>Protocol</em> to see
              the internal representation.
            </p>
            <div className="suggestions">
              {SUGGESTIONS.map((s) => (
                <button
                  key={s}
                  className="suggestion"
                  type="button"
                  onClick={() => send(s)}
                >
                  {s}
                </button>
              ))}
            </div>
          </div>
        )}

        <div className="messages">
          {messages.map((msg) => (
            <div key={msg.id} className={`message ${msg.role}`}>
              <div className="bubble">
                <div className="bubble-text">
                  {renderMarkdownLite(msg.friendly)}
                </div>
                {devMode && msg.role === "bot" && msg.internal && (
                  <div className="protocol-panel">
                    <span className="protocol-tag">{msg.intent}</span>
                    <code>{msg.internal}</code>
                    {msg.register && (
                      <span className="register-tag">{msg.register}</span>
                    )}
                  </div>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="message bot">
              <div className="bubble typing">
                <span />
                <span />
                <span />
              </div>
            </div>
          )}

          {error && (
            <div className="error-banner">
              {error} — is the server running? Try{" "}
              <code>autist-bot</code> in a terminal.
            </div>
          )}

          <div ref={bottomRef} />
        </div>
      </main>

      <footer className="composer">
        <textarea
          ref={inputRef}
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Say hi, ask for math, nest brackets…"
          rows={1}
          disabled={loading}
        />
        <button
          className="btn-send"
          type="button"
          onClick={() => send(input)}
          disabled={!input.trim() || loading}
          aria-label="Send"
        >
          ↑
        </button>
      </footer>
    </div>
  );
}
