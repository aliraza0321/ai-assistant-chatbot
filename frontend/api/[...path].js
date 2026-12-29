import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";

export default async function handler(req, res) {
  const base = process.env.BACKEND_URL;
  if (!base)
    return res.status(503).json({ error: "BACKEND_URL is not configured" });
  const url = new URL(req.url, "http://localhost");
  const path = url.pathname;
  if (!["/api/chat", "/api/health", "/api/tones", "/api/config"].includes(path))
    return res.status(404).end();
  try {
    const upstream = await fetch(base.replace(/\/$/, "") + path, {
      method: req.method,
      headers: { "content-type": "application/json" },
      body: req.method === "POST" ? JSON.stringify(req.body) : undefined,
    });
    res.statusCode = upstream.status;
    res.setHeader(
      "content-type",
      upstream.headers.get("content-type") || "application/json",
    );
    res.setHeader("cache-control", "no-cache");
    if (!upstream.body) return res.end();
    await pipeline(Readable.fromWeb(upstream.body), res);
  } catch {
    if (!res.headersSent)
      res.status(502).json({ error: "Backend unavailable" });
    else res.end();
  }
}
