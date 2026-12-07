export class SpeechController {
  private utterance: SpeechSynthesisUtterance | null = null;
  private isSpeaking = false;
  private isPaused = false;
  private rate = 1.0;
  private onStateChange?: (speaking: boolean, paused: boolean) => void;

  constructor(onStateChange?: (speaking: boolean, paused: boolean) => void) {
    this.onStateChange = onStateChange;
  }

  public setRate(rate: number): void {
    this.rate = rate;
    if (this.utterance) {
      this.utterance.rate = rate;
    }
  }

  public speak(text: string): void {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) {
      console.warn('Speech synthesis not supported in this environment');
      return;
    }

    this.stop();

    // Clean markdown syntax for clean audio listening
    const cleanText = text
      .replace(/#+\s+/g, '') // remove markdown headers
      .replace(/\*\*([^*]+)\*\*/g, '$1') // remove bold
      .replace(/\*([^*]+)\*/g, '$1') // remove italic
      .replace(/```[\s\S]*?```/g, 'Code block omitted.') // skip raw code
      .replace(/`([^`]+)`/g, '$1')
      .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1') // link text only
      .replace(/\$\$[\s\S]*?\$\$/g, 'Mathematical equation omitted.')
      .replace(/\$([^$]+)\$/g, '$1')
      .replace(/---/g, '')
      .trim();

    if (!cleanText) return;

    this.utterance = new SpeechSynthesisUtterance(cleanText);
    this.utterance.rate = this.rate;

    const voices = window.speechSynthesis.getVoices();
    // Prefer clean English voice if available
    const naturalVoice = voices.find(
      (v) => v.lang.startsWith('en') && (v.name.includes('Natural') || v.name.includes('Samantha') || v.name.includes('Daniel') || v.name.includes('Google'))
    ) || voices.find((v) => v.lang.startsWith('en'));

    if (naturalVoice) {
      this.utterance.voice = naturalVoice;
    }

    this.utterance.onstart = () => {
      this.isSpeaking = true;
      this.isPaused = false;
      this.notify();
    };

    this.utterance.onend = () => {
      this.isSpeaking = false;
      this.isPaused = false;
      this.notify();
    };

    this.utterance.onerror = () => {
      this.isSpeaking = false;
      this.isPaused = false;
      this.notify();
    };

    window.speechSynthesis.speak(this.utterance);
  }

  public pause(): void {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) return;
    if (this.isSpeaking && !this.isPaused) {
      window.speechSynthesis.pause();
      this.isPaused = true;
      this.notify();
    }
  }

  public resume(): void {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) return;
    if (this.isSpeaking && this.isPaused) {
      window.speechSynthesis.resume();
      this.isPaused = false;
      this.notify();
    }
  }

  public stop(): void {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) return;
    window.speechSynthesis.cancel();
    this.isSpeaking = false;
    this.isPaused = false;
    this.notify();
  }

  public getStatus(): { speaking: boolean; paused: boolean } {
    return { speaking: this.isSpeaking, paused: this.isPaused };
  }

  private notify(): void {
    if (this.onStateChange) {
      this.onStateChange(this.isSpeaking, this.isPaused);
    }
  }
}
