import { useState } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { Bot, UserRound, Copy, Check } from "lucide-react";
export function MessageBubble({ message }) {
  const [copied, setCopied] = useState(false);
  async function copy() {
    try {
      await navigator.clipboard.writeText(message.content);
      setCopied(true);
      setTimeout(() => setCopied(false), 1800);
    } catch {
      setCopied(false);
    }
  }
  return (
    <article className={"message " + message.role}>
      <div className="avatar">
        {message.role === "assistant" ? (
          <Bot size={19} />
        ) : (
          <UserRound size={19} />
        )}
      </div>
      <div className="message-content">
        <div className="message-name">
          {message.role === "assistant" ? "Tone Studio" : "You"}
        </div>
        <div className="markdown">
          <ReactMarkdown
            remarkPlugins={[remarkGfm]}
            components={{
              pre: ({ children }) => (
                <div className="code-block">
                  <button
                    onClick={async () => {
                      try {
                        await navigator.clipboard.writeText(
                          String(children?.props?.children || ""),
                        );
                      } catch {
                        /* clipboard unavailable */
                      }
                    }}
                  >
                    Copy code
                  </button>
                  <pre>{children}</pre>
                </div>
              ),
            }}
          >
            {message.content || "…"}
          </ReactMarkdown>
        </div>
        {message.role === "assistant" && message.content && (
          <button className="copy-message" onClick={copy}>
            {copied ? <Check size={14} /> : <Copy size={14} />}{" "}
            {copied ? "Copied" : "Copy"}
          </button>
        )}
      </div>
    </article>
  );
}
