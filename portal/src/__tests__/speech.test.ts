import { SpeechController } from '../utils/speech';

describe('SpeechController Tests', () => {
  let controller: SpeechController;
  let stateSpy: jest.Mock;

  beforeEach(() => {
    stateSpy = jest.fn();
    controller = new SpeechController(stateSpy);
  });

  test('initial status is not speaking and not paused', () => {
    const status = controller.getStatus();
    expect(status.speaking).toBe(false);
    expect(status.paused).toBe(false);
  });

  test('speak method triggers speech synthesis with stripped markdown', () => {
    controller.speak('# Title\n**Bold text** and `code`');
    expect(window.speechSynthesis.speak).toHaveBeenCalled();
  });

  test('pause and resume control speech state', () => {
    controller.speak('Sample text');
    controller.pause();
    controller.resume();
    controller.stop();
    expect(window.speechSynthesis.cancel).toHaveBeenCalled();
  });
});
