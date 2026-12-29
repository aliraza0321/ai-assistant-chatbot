import { useState } from "react";
import { ArrowUp, Square } from "lucide-react";
export function Composer({ streaming, onSend, onStop, mode }) {
  const [draft, setDraft] = useState("");
  function submit() {
    if (draft.trim() && !streaming) {
      onSend(draft);
      setDraft("");
    }
  }
  return (
    <div className="composer-wrap">
      <div className="composer">
        <textarea
          aria-label="Message"
          placeholder="Ask anything…"
          value={draft}
          rows={2}
          onChange={(e) => setDraft(e.target.value)}
          onKeyDown={(e) => {
            if (
              e.key === "Enter" &&
              !e.shiftKey &&
              !e.nativeEvent.isComposing
            ) {
              e.preventDefault();
              submit();
            }
          }}
        />
        <div className="composer-bottom">
          <span>Enter to send · Shift + Enter for a new line</span>
          {streaming ? (
            <button
              className="send"
              onClick={onStop}
              aria-label="Stop response"
            >
              <Square size={17} fill="currentColor" />
            </button>
          ) : (
            <button
              className="send"
              onClick={submit}
              disabled={!draft.trim()}
              aria-label="Send message"
            >
              <ArrowUp size={21} />
            </button>
          )}
        </div>
      </div>
      <div className="disclaimer">
        {mode === "live"
          ? "Responses are generated using OpenAI."
          : mode === "mock"
            ? "Mock mode uses preset responses."
            : "Model mode unavailable."}
      </div>
    </div>
  );
}
