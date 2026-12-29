/**
 * Stream an assistant response from the chat endpoint.
 * @param {import("../types").Message[]} messages
 * @param {import("../types").Settings} settings
 * @param {AbortSignal} signal
 * @param {(token: string) => void} onToken
 */
export async function streamChat(messages, settings, signal, onToken) {
  const response = await fetch(
    (import.meta.env.VITE_API_URL || "") + "/api/chat",
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      signal,
      body: JSON.stringify({
        messages: messages
          .filter((message) => message.content)
          .map(({ role, content }) => ({ role, content })),
        ...settings,
      }),
    },
  );
  if (response.status === 503) {
    throw new Error("OpenAI is not configured. Please contact the app owner.");
  }
  if (!response.ok || !response.body) {
    throw new Error(
      "Unable to start the response. Please check the backend and try again.",
    );
  }
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  let completed = false;
  try {
    while (!completed) {
      const { value, done } = await reader.read();
      buffer += decoder.decode(value, { stream: !done });
      const frames = buffer.split(/\r?\n\r?\n/);
      buffer = frames.pop() || "";
      for (const frame of frames) {
        const data = frame
          .split(/\r?\n/)
          .filter((line) => line.startsWith("data:"))
          .map((line) => line.slice(5).trimStart())
          .join("\n");
        if (data === "[DONE]") {
          completed = true;
          break;
        }
        if (data) {
          const event = JSON.parse(data);
          if (event.error) throw new Error(event.error);
          if (typeof event.text === "string") onToken(event.text);
        }
      }
      if (done) break;
    }
    if (!completed)
      throw new Error("The response ended early. Please try again.");
  } finally {
    await reader.cancel().catch(() => {});
    reader.releaseLock();
  }
}
