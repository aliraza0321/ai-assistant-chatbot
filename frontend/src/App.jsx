import { useState } from "react";
import { Sparkles, Plus, PanelLeft, Radio } from "lucide-react";
import { Sidebar, toneLabel } from "./components/Sidebar";
import { ChatWindow } from "./components/ChatWindow";
import { Composer } from "./components/Composer";
import { useChat } from "./hooks/useChat";
export default function App() {
  const chat = useChat();
  const [sidebarOpen, setSidebarOpen] = useState(() => window.innerWidth > 560);
  return (
    <div className={"app-shell " + (sidebarOpen ? "" : "sidebar-closed")}>
      <header className="topbar">
        <div className="brand">
          <div className="brand-mark">
            <Sparkles size={21} />
          </div>
          <div>
            <strong>Tone Studio</strong>
            <small>AI CHAT WORKSPACE</small>
          </div>
        </div>
        <div className="header-actions">
          <span className="live-badge">
            <Radio size={14} /> Live streaming
          </span>
          <button
            className="new-chat"
            onClick={chat.clear}
            disabled={chat.streaming}
          >
            <Plus size={17} /> New chat
          </button>
        </div>
      </header>
      <div className="workspace">
        {sidebarOpen && (
          <Sidebar
            settings={chat.settings}
            onChange={chat.setSettings}
            mode={chat.mode}
          />
        )}
        <main className="main-panel">
          <div className="chat-header">
            <button
              className="toggle"
              aria-label="Toggle response settings"
              onClick={() => setSidebarOpen(!sidebarOpen)}
            >
              <PanelLeft size={18} />
            </button>
            <div>
              <strong>Chat session</strong>
              <small>
                Response preference · {toneLabel(chat.settings.tone)}
              </small>
            </div>
            <span className="tone-badge">
              <Sparkles size={13} /> {toneLabel(chat.settings.tone)}
            </span>
          </div>
          <ChatWindow messages={chat.messages} onSuggest={chat.send} />
          {chat.error && (
            <div className="error" role="alert">
              {chat.error}
            </div>
          )}
          <Composer
            mode={chat.mode}
            streaming={chat.streaming}
            onSend={chat.send}
            onStop={chat.stop}
          />
        </main>
      </div>
    </div>
  );
}
