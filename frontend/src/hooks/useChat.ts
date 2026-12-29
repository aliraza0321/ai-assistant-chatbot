import { useEffect, useRef, useState } from "react";
import type { Message, Settings } from "../types";
import { readStorage, writeStorage } from "../lib/storage";
import { streamChat } from "../lib/streamChat";

const defaults: Settings = {
  tone: "professional",
  custom_instruction: "",
  temperature: 0.7,
  length: "medium",
};

export function useChat() {
  const [messages, setMessages] = useState<Message[]>(() =>
    readStorage("tone-studio.messages", []),
  );
  const [settings, setSettings] = useState<Settings>(() => ({
    ...defaults,
    ...readStorage<Partial<Settings>>("tone-studio.settings", {}),
  }));
  const [streaming, setStreaming] = useState(false);
  const [error, setError] = useState("");
  const controller = useRef<AbortController | null>(null);

  useEffect(() => writeStorage("tone-studio.messages", messages), [messages]);
  useEffect(() => writeStorage("tone-studio.settings", settings), [settings]);
  useEffect(() => () => controller.current?.abort(), []);

  function stop() {
    controller.current?.abort();
  }

  function clear() {
    stop();
    setMessages([]);
    setError("");
  }

  async function send(input: string) {
    const content = input.trim();
    if (!content || controller.current) return;

    const user: Message = { id: crypto.randomUUID(), role: "user", content };
    const assistant: Message = {
      id: crypto.randomUUID(),
      role: "assistant",
      content: "",
    };
    const history = [...messages, user];
    const abort = new AbortController();
    controller.current = abort;
    setMessages([...history, assistant]);
    setStreaming(true);
    setError("");

    try {
      await streamChat(history, settings, abort.signal, (token) => {
        setMessages((current) =>
          current.map((message) =>
            message.id === assistant.id
              ? { ...message, content: message.content + token }
              : message,
          ),
        );
      });
    } catch (err) {
      if (!abort.signal.aborted) {
        setError(
          err instanceof Error
            ? err.message
            : "Unable to connect to the assistant.",
        );
      }
    } finally {
      setMessages((current) =>
        current.filter(
          (message) =>
            message.id !== assistant.id || message.content.length > 0,
        ),
      );
      if (controller.current === abort) {
        controller.current = null;
        setStreaming(false);
      }
    }
  }

  return {
    messages,
    settings,
    setSettings,
    streaming,
    error,
    send,
    stop,
    clear,
  };
}
