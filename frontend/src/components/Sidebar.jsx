import {
  BriefcaseBusiness,
  Smile,
  Laugh,
  Cpu,
  Baby,
  Frown,
  SlidersHorizontal,
  Sparkles,
} from "lucide-react";
const tones = [
  {
    id: "professional",
    label: "Professional",
    icon: BriefcaseBusiness,
    hint: "Treat me professionally",
  },
  {
    id: "casual",
    label: "Casual & Friendly",
    icon: Smile,
    hint: "Keep it friendly",
  },
  {
    id: "sarcastic",
    label: "Sarcastic",
    icon: Laugh,
    hint: "Use playful humor",
  },
  {
    id: "technical",
    label: "Concise Technical",
    icon: Cpu,
    hint: "Give me precise details",
  },
  {
    id: "eli5",
    label: "Explain Like I’m 5",
    icon: Baby,
    hint: "Explain it simply",
  },
  {
    id: "sad",
    label: "Sad / Upset",
    icon: Frown,
    hint: "I’m upset; respond supportively",
  },
  {
    id: "custom",
    label: "Custom tone",
    icon: SlidersHorizontal,
    hint: "Describe how to respond",
  },
];
export const toneLabel = (tone) =>
  tones.find((t) => t.id === tone)?.label || "Professional";
/**
 * @param {{settings: import("../types").Settings, onChange: (settings: import("../types").Settings) => void}} props
 */
export function Sidebar({ settings, onChange, mode }) {
  return (
    <aside className="sidebar">
      <div className="sidebar-title">
        <SlidersHorizontal size={17} />
        <span>Response settings</span>
      </div>
      <section>
        <div className="section-label">RESPONSE PREFERENCE</div>
        <div className="tone-list">
          {tones.map(({ id, label, icon: Icon, hint }) => (
            <button
              key={id}
              className={
                "tone-option " + (settings.tone === id ? "selected" : "")
              }
              onClick={() => onChange({ ...settings, tone: id })}
              aria-pressed={settings.tone === id}
            >
              <span className="tone-icon">
                <Icon size={18} />
              </span>
              <span className="tone-text">
                <strong>{label}</strong>
                <small>{hint}</small>
              </span>
              <span className="radio-dot" />
            </button>
          ))}
        </div>
        {settings.tone === "custom" && (
          <textarea
            className="custom-input"
            aria-label="Custom tone instructions"
            placeholder="Describe how you would like me to respond…"
            value={settings.custom_instruction}
            onChange={(e) =>
              onChange({ ...settings, custom_instruction: e.target.value })
            }
          />
        )}
      </section>
      <section className="adjustments">
        <div className="section-label">ADJUSTMENTS</div>
        <div className="setting-row">
          <label htmlFor="temperature">
            <Sparkles size={16} /> Creativity
          </label>
          <span className="value">{settings.temperature.toFixed(1)}</span>
        </div>
        <input
          id="temperature"
          type="range"
          min="0"
          max="2"
          step="0.1"
          value={settings.temperature}
          onChange={(e) =>
            onChange({ ...settings, temperature: Number(e.target.value) })
          }
          style={{
            background:
              "linear-gradient(to right, #8b6cf6 " +
              settings.temperature * 50 +
              "%, #323448 " +
              settings.temperature * 50 +
              "%)",
          }}
        />
        <div className="range-labels">
          <span>Precise</span>
          <span>Creative</span>
        </div>
        <div className="length-label">Response length</div>
        <div className="segments">
          {["short", "medium", "long"].map((length) => (
            <button
              key={length}
              className={settings.length === length ? "active" : ""}
              onClick={() => onChange({ ...settings, length })}
            >
              {length}
            </button>
          ))}
        </div>
      </section>
      <div className="sidebar-footer">
        <span className="status-dot" />{" "}
        {mode === "live"
          ? "Groq mode"
          : mode === "mock"
            ? "Mock mode"
            : "Checking model mode"}
      </div>
    </aside>
  );
}
