/**
 * @typedef {'professional'|'casual'|'sarcastic'|'technical'|'eli5'|'sad'|'custom'} Tone
 * @typedef {'short'|'medium'|'long'} Length
 * @typedef {{id: string, role: 'user'|'assistant', content: string}} Message
 * @typedef {{tone: Tone, custom_instruction: string, temperature: number, length: Length}} Settings
 */
export {};
