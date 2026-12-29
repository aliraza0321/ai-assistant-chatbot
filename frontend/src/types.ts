export type Tone =
  | "professional"
  | "casual"
  | "sarcastic"
  | "technical"
  | "eli5"
  | "sad"
  | "custom";
export type Length = "short" | "medium" | "long";
export interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
}
export interface Settings {
  tone: Tone;
  custom_instruction: string;
  temperature: number;
  length: Length;
}
