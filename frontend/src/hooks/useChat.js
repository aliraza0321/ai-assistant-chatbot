import { useEffect, useRef, useState } from "react";
import { readStorage, writeStorage } from "../lib/storage";
import { streamChat } from "../lib/streamChat";
/** @type {import("../types").Settings} */
const defaults = {
  tone: "professional",
  custom_instruction: "",
  temperature: 0.7,
  length: "medium",
};
export function useChat() {
  const [messages, setMessages] = useState(() =>
    readStorage("tone-studio.messages", []),
  );
  const [settings, setSettings] = useState(() => ({
    ...defaults,
    ...readStorage("tone-studio.settings", {}),
  }));
  const [mode, setMode] = useState("loading");
  useEffect(() => {
    const controller = new AbortController();
    fetch((import.meta.env.VITE_API_URL || "") + "/api/config", {
      signal: controller.signal,
    })
      .then((response) => {
        if (!response.ok) throw new Error("Configuration unavailable");
        return response.json();
      })
      .then((config) => setMode(config.mode))
      .catch(() => {
        if (!controller.signal.aborted) setMode("unknown");
      });
    return () => controller.abort();
  }, []);
  const [streaming, setStreaming] = useState(false);
  const [error, setError] = useState("");
  const controller = useRef(null);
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
  async function send(input) {
    const content = input.trim();
    if (!content || controller.current) return;
    const user = { id: crypto.randomUUID(), role: "user", content };
    const assistant = {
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
    mode,
    settings,
    setSettings,
    streaming,
    error,
    send,
    stop,
    clear,
  };
}
