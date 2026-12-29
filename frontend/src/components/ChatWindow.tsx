import { useEffect, useRef } from "react";
import {
  Sparkles,
  Code2,
  Lightbulb,
  MessageCircle,
  BookOpen,
} from "lucide-react";
import type { Message } from "../types";
import { MessageBubble } from "./MessageBubble";
const suggestions = [
  { icon: Code2, title: "Explain an API", prompt: "What is an API?" },
  {
    icon: Lightbulb,
    title: "Brainstorm ideas",
    prompt: "Help me brainstorm ideas for a weekend project.",
  },
  {
    icon: MessageCircle,
    title: "Write a message",
    prompt: "Help me write a friendly thank-you message.",
  },
  {
    icon: BookOpen,
    title: "Learn a concept",
    prompt: "Explain how machine learning works.",
  },
];
export function ChatWindow({
  messages,
  onSuggest,
}: {
  messages: Message[];
  onSuggest: (s: string) => void;
}) {
  const end = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (messages.length)
      end.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [messages]);
  return (
    <div className="chat-scroll">
      {messages.length ? (
        <div className="messages">
          {messages.map((m) => (
            <MessageBubble key={m.id} message={m} />
          ))}
          <div ref={end} />
        </div>
      ) : (
        <div className="welcome">
          <div className="hero-icon">
            <Sparkles size={31} />
          </div>
          <div className="eyebrow">YOUR AI WORKSPACE</div>
          <h1>
            One assistant. <span>Many tones.</span>
          </h1>
          <p>
            Choose a tone, ask a question, and watch your assistant respond in
            real time.
          </p>
          <div className="suggestion-label">TRY A STARTER</div>
          <div className="suggestions">
            {suggestions.map(({ icon: Icon, title, prompt }) => (
              <button key={title} onClick={() => onSuggest(prompt)}>
                <Icon size={19} />
                <span>{title}</span>
                <span className="card-arrow">↗</span>
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
