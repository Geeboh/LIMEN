const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const Kernel = require('../app/experiments/apparatus-kernel.js');

const read = path => fs.readFileSync(path, 'utf8');
const inline = (html, expression) => html.match(expression)[1];

function mockElement(id, value = '') {
  const listeners = {};
  return {
    id, value, disabled: false, textContent: '', className: '', hidden: false,
    style: {}, dataset: {}, firstChild: { textContent: '' }, tabIndex: 0,
    listeners, attributes: {}, onclick: null,
    classList: { add() {}, remove() {}, toggle() {} },
    addEventListener(type, fn) { (listeners[type] ||= []).push(fn); },
    setAttribute(name, value) { this.attributes[name] = value; },
    removeAttribute(name) { delete this.attributes[name]; },
    appendChild() {}, remove() {}, focus() {}, click() {
      if (this.disabled) return;
      let result, stopped = false;
      const event = { currentTarget: this, stopImmediatePropagation() { stopped = true; } };
      for (const fn of listeners.click || []) { result = fn(event); if (stopped) break; }
      if (!stopped && this.onclick) result = this.onclick(event);
      return result;
    }
  };
}

function boundaryApp({ deferredResume = false, audio = true } = {}) {
  const ids = new Map();
  let nextTimer = 0;
  const timers = new Map();
  const timerSet = (fn, delay) => { get('lifecycle').setAttribute('visualTimerMs', String(delay)); const id = ++nextTimer; timers.set(id, fn); return id; };
  const timerClear = id => timers.delete(id);
  const defaults = { visual: '20', auditory: '-20', perceived: '0', condition: 'both', instruction: 'neutral', seed: '1', confidence: '50', direction: 'static', interpretation: 'one' };
  const get = id => { if (!ids.has(id)) ids.set(id, mockElement(id, defaults[id] || '')); return ids.get(id); };
  let contexts = 0, oscillators = 0, releaseResume, exported = '', contextInstance = null;
  class AudioContextFake {
    constructor() { contexts++; this.handlers = {}; this.state = 'suspended'; this.currentTime = 0; this.destination = {}; this.sampleRate = 48000; contextInstance = this; }
    addEventListener(type, fn) { (this.handlers[type] ||= []).push(fn); }
    resume() { return new Promise(resolve => { releaseResume = () => { this.state = 'running'; resolve(); }; if (!deferredResume) releaseResume(); }); }
    createOscillator() { oscillators++; throw new Error('cancelled trial must not create an oscillator'); }
  }
  const docListeners = {};
  const document = { hidden: false, getElementById: get, createElement: () => mockElement('anchor'), body: { appendChild() {} }, addEventListener(type, fn) { (docListeners[type] ||= []).push(fn); } };
  class BlobCapture { constructor(parts) { this.text = parts.join(''); exported = this.text; } }
  let clock = 0;
  const context = vm.createContext({ document, performance: { now: () => clock }, requestAnimationFrame: fn => { fn(clock); return 1; }, Blob: BlobCapture, URL: { createObjectURL: () => 'blob:test', revokeObjectURL() {} }, setTimeout: timerSet, clearTimeout: timerClear, Date, JSON, Math, Number, String });
  context.window = context; context.AudioContext = audio ? AudioContextFake : undefined; context.addEventListener = () => {};
  vm.runInContext(read('app/experiments/apparatus-kernel.js'), context);
  vm.runInContext(inline(read('app/experiments/boundary-lab.html'), /<script>([\s\S]*?)<\/script>/), context);
  return { get, state: () => context.window.BoundaryLab.getState(), click: id => get(id).click(), counts: () => ({ contexts, oscillators }), release: () => releaseResume(), advance: ms => { clock += ms; }, hide: () => { document.hidden = true; for (const fn of docListeners.visibilitychange || []) fn(); }, interrupt: () => { if (contextInstance) { contextInstance.state = 'suspended'; for (const fn of contextInstance.handlers.statechange || []) fn(); } }, fireTimers: () => { const pending = [...timers.values()]; timers.clear(); pending.forEach(fn => fn()); }, exportData: () => JSON.parse(exported) };
}

test('PHONOMA DSP stays deterministic and peak bounded', () => {
  const html = read('app/experiments/phonoma-lab.html');
  const source = inline(html, /<script id="dsp-core">([\s\S]*?)<\/script>/);
  const context = vm.createContext({});
  vm.runInContext(source, context);
  const first = context.PhantomDSP.synthesize({ mode: 'huggins', sampleRate: 8000, size: 16384, seed: 7, highHz: 3500 });
  const repeat = context.PhantomDSP.synthesize({ mode: 'huggins', sampleRate: 8000, size: 16384, seed: 7, highHz: 3500 });
  assert.deepEqual(Array.from(first.left), Array.from(repeat.left));
  assert.deepEqual(Array.from(first.right), Array.from(repeat.right));
  assert(first.meta.peak <= 0.8);
  assert(first.meta.imaginaryResidual < 1e-10);
  const diagnostics = first.meta.signalDiagnostics;
  assert.equal(diagnostics.finite, true);
  assert.equal(diagnostics.sampleCount, 16384);
  assert.equal(diagnostics.channelCount, 2);
  assert.equal(diagnostics.sampleRate, 8000);
  assert.equal(diagnostics.peak, first.meta.peak);
  assert.equal(diagnostics.rmsPerChannel[0], first.meta.rmsL);
});
test('shared kernel shuffle is seeded, stable, and validates seeds', () => {
  const input = ['aligned', 'offset', 'auditory-only', 'visual-only'];
  assert.deepEqual(Kernel.shuffle(input, 17), Kernel.shuffle(input, 17));
  assert.deepEqual(input, ['aligned', 'offset', 'auditory-only', 'visual-only']);
  assert.throws(() => Kernel.shuffle(input, -1), /Seed/);
  assert.throws(() => Kernel.shuffle({}, 17), /array/);
});

test('manifest validation rejects malformed records and preserves versioned fields', () => {
  const base = { schema: 'limen.test/1', apparatus: 'TEST-001', version: '1.0.0', exportedAt: '2026-01-01T00:00:00.000Z', generator: { name: 'test', version: '1' }, seed: 2, settings: {}, diagnostics: {} };
  const manifest = Kernel.createManifest(base);
  assert.equal(manifest.seed, 2);
  assert.equal(manifest.generator.name, 'test');
  for (const patch of [{ schema: '' }, { exportedAt: 'not-a-date' }, { seed: 1.5 }, { generator: null }, { settings: [] }, { schedule: {} }]) {
    assert.throws(() => Kernel.createManifest({ ...base, ...patch }));
  }
});

test('signal diagnostics report RMS, peak, sample and channel counts; reject bad input', () => {
  const diagnostics = Kernel.signalDiagnostics([[0, 1, -1], [0, .5, -.5]], 8);
  assert.equal(diagnostics.finite, true);
  assert.equal(diagnostics.sampleCount, 3);
  assert.equal(diagnostics.channelCount, 2);
  assert.equal(diagnostics.peak, 1);
  assert.equal(diagnostics.rmsPerChannel[0], Math.sqrt(2 / 3));
  assert.equal(diagnostics.rmsPerChannel[1], Math.sqrt(1 / 6));
  assert.throws(() => Kernel.signalDiagnostics([], 8), /channel/);
  assert.throws(() => Kernel.signalDiagnostics([[1], [1, 2]], 8), /equal sample/);
  assert.throws(() => Kernel.signalDiagnostics([[NaN]], 8), /non-finite/);
  assert.throws(() => Kernel.signalDiagnostics([[1]], 0), /Sample rate/);
  assert.throws(() => Kernel.signalDiagnostics([new Float64Array([Number.MAX_VALUE])], 8), /RMS/);
});

test('harmonic omission is seeded, F0-selective, RMS-matched, and bounded', () => {
  const missing = Kernel.synthesizeHarmonicOmission({ fundamentalHz: 160, sampleRate: 8000, seed: 17 });
  const repeated = Kernel.synthesizeHarmonicOmission({ fundamentalHz: 160, sampleRate: 8000, seed: 17 });
  const present = Kernel.synthesizeHarmonicOmission({ fundamentalHz: 160, sampleRate: 8000, seed: 17, includeFundamental: true });
  const differentSeed = Kernel.synthesizeHarmonicOmission({ fundamentalHz: 160, sampleRate: 8000, seed: 18 });
  const amplitudeAt = (samples, frequency) => {
    let real = 0, imaginary = 0;
    for (let i = 0; i < samples.length; i++) {
      const angle = Math.PI * 2 * frequency * i / 8000;
      real += samples[i] * Math.cos(angle);
      imaginary += samples[i] * Math.sin(angle);
    }
    return 2 * Math.hypot(real, imaginary) / samples.length;
  };
  assert.deepEqual(Array.from(missing.samples), Array.from(repeated.samples));
  assert.notDeepEqual(Array.from(missing.samples), Array.from(differentSeed.samples));
  assert.deepEqual(missing.harmonics, [3, 4, 5, 6, 7, 8]);
  assert.deepEqual(present.harmonics, [1, 3, 4, 5, 6, 7, 8]);
  assert(amplitudeAt(missing.samples, 160) < 1e-4);
  assert(amplitudeAt(missing.samples, 320) < 1e-4);
  assert(amplitudeAt(present.samples, 160) > 0.01);
  for (const harmonic of [3, 4, 5, 6, 7, 8]) {
    assert(amplitudeAt(missing.samples, 160 * harmonic) > 0.01);
    assert(amplitudeAt(present.samples, 160 * harmonic) > 0.01);
  }
  assert(Math.abs(missing.digitalRms - present.digitalRms) < 1e-6);
  assert(Math.abs(missing.digitalRms - 0.03) < 1e-6);
  assert(missing.peak <= 0.12 && present.peak <= 0.12);
  assert.equal(missing.diagnostics.finite, true);
  assert.equal(missing.diagnostics.sampleCount, 8000);
  assert.equal(missing.diagnostics.channelCount, 1);
  assert.throws(() => Kernel.synthesizeHarmonicOmission({ fundamentalHz: 180 }), /160 or 200/);
  assert.throws(() => Kernel.synthesizeHarmonicOmission({ sampleRate: 7999 }), /Sample rate/);
  assert.throws(() => Kernel.synthesizeHarmonicOmission({ seed: -1 }), /Seed/);
  assert.throws(() => Kernel.synthesizeHarmonicOmission({ includeFundamental: 'yes' }), /boolean/);
  assert.throws(() => Kernel.synthesizeHarmonicOmission(null), /object/);
});

test('lifecycle helper accepts required states and rejects unknown states', () => {
  const lifecycle = Kernel.createLifecycle();
  for (const state of Kernel.STATES) assert.equal(lifecycle.set(state), state);
  assert.throws(() => lifecycle.set('finished'), /lifecycle state/);
});

test('BDY seeded block is repeatable, balanced, and silent until a trial starts', () => {
  const a = boundaryApp(), b = boundaryApp();
  a.get('seed').value = b.get('seed').value = '90210';
  a.click('startBlock'); b.click('startBlock');
  const stateA = a.state(), stateB = b.state();
  assert.equal(JSON.stringify(stateA.schedule), JSON.stringify(stateB.schedule));
  assert.equal(stateA.schedule.length, 4);
  const conditions = new Set(stateA.schedule.map(item => item.condition));
  assert.deepEqual([...conditions].sort(), ['audio', 'both', 'offset', 'visual']);
  assert.equal(new Set(stateA.schedule.map(item => item.condition)).size, 4);
  assert(stateA.schedule.every(item => item.instruction === 'neutral'));
  for (const condition of conditions) assert.equal(stateA.schedule.filter(item => item.condition === condition).length, 1);
  b.get('instruction').value = 'guided';
  b.click('startBlock');
  assert(b.state().schedule.every(item => item.instruction === 'guided'));
  assert.equal(stateA.scheduleSeed, 90210);
  assert.equal(a.counts().contexts, 0);
  assert.equal(a.get('condition').disabled, true);
  assert.match(a.get('planStatus').textContent, /No stimulus|next/);
});
test('BDY aligns cues and rejects an offset trial without cue separation', () => {
  const app = boundaryApp(), condition = app.get('condition');
  condition.value = 'both'; condition.listeners.change[0]({ target: condition });
  assert.equal(Number(app.get('visual').value), Number(app.get('auditory').value));
  condition.value = 'offset'; condition.listeners.change[0]({ target: condition });
  app.get('visual').value = app.get('auditory').value;
  app.get('run').click();
  assert.match(app.get('feedback').textContent, /distinct cue positions/);
  assert.equal(app.counts().contexts, 0);
});

test('BDY STOP cancels pending resume and prevents a stale answer', async () => {
  const app = boundaryApp({ deferredResume: true });
  const pending = app.get('run').click();
  assert.equal(app.counts().contexts, 1);
  app.click('stop');
  app.release();
  await pending;
  assert.equal(app.counts().oscillators, 0);
  assert.equal(app.state().pendingResponse, false);
  assert.equal(app.get('record').disabled, true);
  assert.match(app.get('feedback').textContent, /STOP/);
});
test('BDY static visual cue is brief and cooldown survives rapid input, STOP, and Reset', async () => {
  const app = boundaryApp();
  app.get('condition').value = 'visual';
  const present = app.get('run').listeners.click[1];
  await present();
  assert.equal(app.state().visualCueVisible, true);
  assert.equal(app.state().presented, 1);
  const cueDuration = Number(app.get('lifecycle').attributes.visualTimerMs);
  assert.equal(cueDuration, 330, '350 ms visual bound minus the 20 ms paint margin from native rAF onset');
  app.fireTimers();
  assert.equal(app.state().visualCueVisible, false);
  await present();
  assert.equal(app.state().presented, 1);
  app.click('stop');
  assert.equal(app.state().visualCueVisible, false);
  assert.equal(app.state().pendingResponse, false);
  assert.equal(app.state().lastVisualOnset, 0);
  await present();
  assert.match(app.get('feedback').textContent, /cooldown/);
  assert.equal(app.state().presented, 1);
  app.advance(999);
  await present();
  assert.equal(app.state().presented, 1);
  app.click('center');
  app.get('condition').value = 'visual';
  await present();
  assert.equal(app.state().presented, 1);
  app.advance(1);
  await present();
  assert.equal(app.state().presented, 2);
  assert.equal(app.state().visualCueVisible, true);
});
test('BDY RESET cancels an active visual cue and preserves cooldown', async () => {
  const app = boundaryApp();
  app.get('condition').value = 'visual';
  const present = app.get('run').listeners.click[1];
  await present();
  assert.equal(app.state().visualCueVisible, true);
  app.click('center');
  assert.equal(app.state().visualCueVisible, false);
  assert.equal(app.state().pendingResponse, false);
  assert.equal(app.state().lastVisualOnset, 0);
  assert.equal(app.state().schedule.length, 0);
  app.get('condition').value = 'visual';
  await present();
  assert.equal(app.state().presented, 1);
  assert.match(app.get('feedback').textContent, /cooldown/);
});
test('BDY preparation and AudioContext interruption cancel deferred presentation', async () => {
  const prepared = boundaryApp({ deferredResume: true });
  prepared.get('condition').value = 'audio';
  const pending = prepared.get('run').listeners.click[1]();
  prepared.click('startBlock');
  prepared.release();
  await pending;
  assert.equal(prepared.state().presented, 0);
  assert.equal(prepared.state().pendingResponse, false);
  assert.equal(prepared.counts().oscillators, 0);

  const interrupted = boundaryApp({ deferredResume: true });
  interrupted.get('condition').value = 'audio';
  const interruptedRun = interrupted.get('run').listeners.click[1]();
  interrupted.interrupt();
  interrupted.release();
  await interruptedRun;
  assert.equal(interrupted.state().lifecycle, 'cancelled');
  assert.equal(interrupted.state().presented, 0);
  assert.equal(interrupted.counts().oscillators, 0);
});
test('BDY page visibility cancels an active visual cue', async () => {
  const app = boundaryApp();
  app.get('condition').value = 'visual';
  await app.get('run').listeners.click[1]();
  assert.equal(app.state().visualCueVisible, true);
  app.hide();
  assert.equal(app.state().visualCueVisible, false);
  assert.equal(app.state().lifecycle, 'cancelled');
  assert.equal(app.state().pendingResponse, false);
});
test('BDY changing a cue during presentation cancels it synchronously', async () => {
  const app = boundaryApp();
  app.get('condition').value = 'visual';
  await app.get('run').listeners.click[1]();
  assert.equal(app.state().visualCueVisible, true);
  const position = app.get('visual');
  position.value = '25';
  position.listeners.input[0]({ target: position });
  assert.equal(app.state().visualCueVisible, false);
  assert.equal(app.state().pendingResponse, false);
  assert.equal(app.state().lifecycle, 'ready');
});

test('BDY reports confidence, none/unclear, skip, and versioned local export', async () => {
  const app = boundaryApp();
  app.get('condition').value = 'visual';
  await app.get('run').click();
  app.get('interpretation').value = 'none';
  app.get('confidence').value = '70';
  app.click('record');
  app.fireTimers();
  app.advance(1000);
  await app.get('run').click();
  app.get('interpretation').value = 'unclear';
  app.get('confidence').value = '35';
  app.click('record');
  app.fireTimers();
  app.advance(1000);
  await app.get('run').click();
  app.click('skipTrial');
  app.click('export');
  const data = app.exportData();
  assert.equal(data.results.length, 3);
  assert.equal(data.manifest.schema, 'limen.boundary-observations/2');
  assert.equal(data.manifest.apparatus, 'BDY-001');
  assert.equal(data.results[0].response, 'none');
  assert.equal(data.results[0].reported_position, null);
  assert.equal(data.results[0].confidence_percent, 70);
  assert.equal(data.results[1].response, 'unclear');
  assert.equal(data.results[1].reported_position, null);
  assert.equal(data.results[1].confidence_percent, 35);
  assert.equal(data.results[2].response, 'skip');
  assert.equal(data.results[2].confidence_percent, null);
});
function phonomaApp({ audio = true, missingConfidence = false } = {}) {
  const html = read('app/experiments/phonoma-lab.html');
  const ids = new Map(), stored = new Map([['phonoma-observations-v1', '[]']]), timers = new Map();
  let nextTimer = 0, audioContexts = 0, exported = '', activeSource = null;
  const values = { pitch: '600', f1: '250', f2: '850', f0: '200', width: '6', background: 'normal', volume: '18', harmonicF0: '160', harmonicCondition: 'A', harmonicSeed: '1' };
  const get = id => { if (missingConfidence && id === 'confidence') return null; if (!ids.has(id)) ids.set(id, mockElement(id, values[id] || '')); return ids.get(id); };
  get('harmonicCondition').options = [{ textContent: '' }, { textContent: '' }];
  const modes = ['huggins', 'vowel', 'complex', 'missing-f0'].map(mode => Object.assign(get('tab-' + mode), { dataset: { mode } }));
  const routes = ['binaural', 'll', 'rr', 'left', 'right'].map(route => Object.assign(mockElement('route-' + route), { dataset: { route }, firstChild: { textContent: route } }));
  const responses = [...html.matchAll(/<button[^>]*data-response="([^"]+)"[^>]*>/g)].map(([tag, response]) => Object.assign(mockElement('response-' + response), { dataset: { response, harmonicOnly: tag.includes('data-harmonic-only="true"') ? 'true' : '' }, disabled: true }));
  const pitches = [300, 600, 900].map(pitch => Object.assign(mockElement('pitch-' + pitch), { dataset: { pitch: String(pitch) } }));
  const vowels = ['A', 'B', 'C', 'D'].map(vowel => Object.assign(mockElement('vowel-' + vowel), { dataset: { vowel } }));
  const cards = [mockElement('first-listen-card'), mockElement('response-card')];
  const all = { '[data-mode]': modes, '[data-route]': routes, '[data-response]': responses, '[data-pitch]': pitches, '[data-vowel]': vowels, '.info-grid section.card': cards };
  get('reportDimensions').parentElement = get('reportCard');
  get('phasePlot').parentElement = get('phaseWrap');
  const document = {
    hidden: false, activeElement: null, body: { appendChild() {} }, addEventListener() {},
    getElementById: get, createElement: () => mockElement('anchor'),
    querySelectorAll: selector => all[selector] || [],
    querySelector: selector => selector === '.mode-tabs' ? mockElement('mode-tabs') : routes.find(route => selector.includes(route.dataset.route))
  };
  class AudioContextFake {
    constructor() { audioContexts++; this.state = 'running'; this.sampleRate = 48000; this.currentTime = 0; this.destination = {}; }
    resume() { return Promise.resolve(); }
    close() { this.state = 'closed'; return Promise.resolve(); }
    addEventListener() {}
    createGain() { return { gain: { value: 0, cancelAndHoldAtTime() {}, cancelScheduledValues() {}, setValueAtTime() {}, linearRampToValueAtTime() {} }, connect() {}, disconnect() {} }; }
    createChannelSplitter() { return { connect() {} }; }
    createChannelMerger() { return { connect() {} }; }
    createBuffer(_channels, size, sampleRate) { return { size, sampleRate, copyToChannel() {} }; }
    createBufferSource() { activeSource = { connect() {}, disconnect() {}, start() {}, stop() {} }; return activeSource; }
  }
  class BlobCapture { constructor(parts) { this.text = parts.join(''); exported = this.text; } }
  const context = vm.createContext({
    document, crypto: { getRandomValues: values => { values[0] = 7; return values; } },
    localStorage: { getItem: key => stored.get(key) ?? null, setItem: (key, value) => stored.set(key, value), removeItem: key => stored.delete(key) },
    Worker: undefined, URL: { createObjectURL: () => 'blob:test', revokeObjectURL() {} },
    requestAnimationFrame: () => 1, cancelAnimationFrame() {}, setTimeout: fn => { const id = ++nextTimer; timers.set(id, fn); return id; }, clearTimeout: id => timers.delete(id),
    Date, JSON, Math, Number, String, Blob: BlobCapture
  });
  context.window = context; context.AudioContext = audio ? AudioContextFake : undefined; context.addEventListener = () => {};
  vm.runInContext(read('app/experiments/apparatus-kernel.js'), context);
  vm.runInContext(inline(html, /<script id="dsp-core">([\s\S]*?)<\/script>/), context);
  context.PhantomDSP.synthesize = config => ({ left: new Float32Array(8), right: new Float32Array(8), size: 8, sampleRate: config.sampleRate, meta: { config, duration: 5, binHz: 1, rmsL: .1, rmsR: .1, peak: .1, warnings: [], signalDiagnostics: { finite: true, sampleCount: 8, channelCount: 2, sampleRate: config.sampleRate, durationSeconds: 5, peak: .1, rms: .1, rmsPerChannel: [.1, .1] } } });
  vm.runInContext(inline(html, /<script>([\s\S]*?)<\/script>/), context);
  return { html, get, modes, routes, responses, vowels, cards, state: () => context.window.PhonomaLab.getState(), setSynthesis: fn => { context.PhantomDSP.synthesize = fn; }, stored, audioCount: () => audioContexts, exportData: () => JSON.parse(exported), fireEnded: () => { if (activeSource?.onended) activeSource.onended(); }, fireTimers: () => { const pending = [...timers.values()]; timers.clear(); pending.forEach(fn => fn()); } };
}

test('PHONOMA starts silent, resets tuning/routes, and preserves saved observations', () => {
  const app = phonomaApp();
  assert.equal(app.state().lifecycle, 'ready');
  assert.match(app.html, /BYPASS · Same left in both ears/);
  for (const id of ['pitch', 'f1', 'f2', 'f0', 'width', 'volume']) {
    assert.match(app.html, new RegExp(`<input id="${id}"[^>]*aria-describedby="${id}Help"`));
    assert.match(app.html, new RegExp(`id="${id}Help"`));
  }
  assert.match(app.html, /id="processingSafety" role="note"/);
  assert.match(app.html, /First listen\./);
  assert.doesNotMatch(app.html, /disable external EQ, bass boost, mono mixing, spatial audio, surround, and audio enhancement/);
  assert.equal(app.audioCount(), 0);
  assert.equal(app.state().playing, false);
  app.get('pitch').value = '900';
  app.get('volume').value = '42';
  app.modes[1].click();
  app.routes[1].click();
  app.get('resetButton').click();
  assert.equal(app.state().mode, 'huggins');
  assert.equal(app.state().route, 'binaural');
  assert.equal(Number(app.get('pitch').value), 600);
  assert.equal(app.state().lifecycle, 'ready');
  assert.equal(Number(app.get('volume').value), 18);
  assert.equal(app.audioCount(), 0);
  assert.deepEqual(JSON.parse(app.stored.get('phonoma-observations-v1')), []);
});
test('PHONOMA and BDY expose accessible processing guidance', () => {
  for (const file of ['app/experiments/phonoma-lab.html', 'app/experiments/boundary-lab.html']) {
    const html = read(file);
    const note = html.match(/<p id="processingSafety" role="note"[^>]*>([\s\S]*?)<\/p>/)?.[1];
    assert(note);
    for (const phrase of ['mono', 'spatial/virtual surround', 'crossfeed', 'EQ', 'enhancement', 'other processing', 'medically necessary hearing aids', 'change only optional settings you can safely change', 'Never raise playback level']) {
      assert(note.toLowerCase().includes(phrase.toLowerCase()), `${file} safety note missing: ${phrase}`);
    }
  }
});
test('BDY Neutral first-trial copy hides the research hypothesis in a closed disclosure', () => {
  const html = read('app/experiments/boundary-lab.html');
  const firstTrial = html.match(/<h1>Cue Disagreement<\/h1><p>(.*?)<\/p>/s)?.[1];
  const disclosure = html.match(/<details><summary>Optional research \/ guided explanation[^]*?<\/details>/)?.[0];
  assert(firstTrial);
  assert.doesNotMatch(firstTrial, /ventriloquist|one event|two events|shift|influence|may hear/i);
  assert(disclosure);
  assert.match(disclosure, /reveals the expected concept/);
  assert.match(disclosure, /ventriloquist effect/);
  assert.doesNotMatch(disclosure, /<details open/i);
  assert.match(html, /value="guided">Guided/);
});
test('PHONOMA reveals reference tone after a saved Neutral response', async () => {
  const app = phonomaApp();
  assert.equal(app.get('referenceButton').hidden, true);
  await app.get('playButton').listeners.click[0]();
  app.responses.find(button => button.dataset.response === 'no-sound').click();
  assert.equal(app.get('referenceButton').hidden, false);
  const saved = JSON.parse(app.stored.get('phonoma-observations-v1'));
  assert.equal(saved[0].instruction_mode, 'neutral');
});
test('PHONOMA Neutral shows mechanical help; Guided hints remain separate', async () => {
  const app = phonomaApp();
  assert.equal(app.get('promptMode').value, 'neutral');
  assert.equal(app.cards[0].hidden, true);
  assert.equal(app.get('reportCard').hidden, true);
  assert.equal(app.get('guidedLabelsControl').hidden, true);
  assert.equal(app.get('controlHelp').hidden, false);
  const help = app.html.match(/<details id="controlHelp"[^>]*>([\s\S]*?)<\/details>/)?.[1];
  assert(help);
  assert.doesNotMatch(help, /faint pitch|vowel-like|voice-like|speech|word recognition|expected effect/i);
  assert.equal(app.get('researchNotes').hidden, true);
  assert(app.responses.find(button => button.dataset.response === 'pitch').hidden);
  assert(app.responses.find(button => button.dataset.response === 'vowel-like').hidden);
  assert.doesNotMatch(app.get('modeDescription').textContent, /faint pitch|vowel-like|voice-like|target word/i);
  assert.doesNotMatch(app.get('modeHint').textContent, /faint pitch|vowel-like|voice-like/i);
  app.get('promptMode').value = 'guided';
  app.get('promptMode').listeners.change[0]();
  assert.equal(app.get('controlHelp').hidden, false);
  assert.equal(app.get('researchNotes').hidden, false);
  assert.match(app.get('modeHint').textContent, /faint pitch/);
  assert.equal(app.cards[0].hidden, false);
  const start = app.get('playButton').listeners.click[0]();
  await start;
  app.responses.find(button => button.dataset.response === 'pitch').click();
  const saved = JSON.parse(app.stored.get('phonoma-observations-v1'));
  assert.equal(saved[0].instruction_mode, 'guided');
});
test('PHONOMA lifecycle cancels deferred generation and rejects stale responses', async () => {
  const app = phonomaApp();
  let resolve;
  app.setSynthesis(() => new Promise(done => { resolve = done; }));
  const start = app.get('playButton').listeners.click[0]();
  assert.equal(app.state().lifecycle, 'configured');
  await Promise.resolve();
  assert.equal(app.state().lifecycle, 'presenting');
  app.get('stopButton').click();
  assert.equal(app.state().lifecycle, 'cancelled');
  resolve({});
  await start;
  assert.equal(app.state().lifecycle, 'cancelled');
  assert.equal(app.state().lastAudition, false);
  assert(app.responses.every(button => button.disabled));
  assert.equal(JSON.parse(app.stored.get('phonoma-observations-v1')).length, 0);
});
test('PHONOMA and BDY block playback when Web Audio is unsupported', async () => {
  const phonoma = phonomaApp({ audio: false });
  await phonoma.get('playButton').listeners.click[0]();
  assert.match(phonoma.get('status').textContent, /Web Audio is unavailable/);
  assert.equal(phonoma.audioCount(), 0);
  assert.equal(phonoma.state().lastAudition, false);
  assert(phonoma.responses.every(button => button.disabled));

  const boundary = boundaryApp({ audio: false });
  await boundary.get('run').listeners.click[1]();
  assert.match(boundary.get('feedback').textContent, /Playback could not start: Web Audio is unavailable/);
  assert.equal(boundary.counts().contexts, 0);
  assert.equal(boundary.state().audioState, 'not-created');
  assert.equal(boundary.state().pendingResponse, false);
  assert.equal(boundary.get('record').disabled, true);
  assert.equal(boundary.get('skipTrial').disabled, true);
});
test('PHONOMA saves distinct responses only after listening and STOP invalidates them', async () => {
  const app = phonomaApp();
  app.get('pitchReport').value = 'reported';
  app.get('voiceReport').value = 'none';
  app.get('recognitionReport').value = 'unclear';
  const start = app.get('playButton').listeners.click[0]();
  await start;
  assert.equal(app.state().lifecycle, 'response');
  assert.equal(app.state().playing, true);
  const noDifference = app.responses.find(button => button.dataset.response === 'no-difference');
  noDifference.click();
  const saved = JSON.parse(app.stored.get('phonoma-observations-v1'));
  assert.equal(saved.length, 1);
  app.get('exportButton').click();
  assert.equal(app.exportData().manifest.schema, 'limen.phonoma-observations/2');
  assert.equal(saved[0].response, 'no-difference');
  assert.equal(saved[0].heard, 'No difference');
  assert.equal(saved[0].perceived_pitch, 'reported');
  assert.equal(app.state().lifecycle, 'recorded');
  assert.equal(saved[0].speech_word_recognition, 'unclear');
  assert.equal(saved[0].instruction_mode, 'neutral');
  assert.match(app.html, /No speech target is presented, and reported recognition is not scored for correctness/);
  const second = app.get('playButton').listeners.click[0]();
  await second;
  app.get('stopButton').click();
  assert.equal(app.get('status').textContent, 'Stopped.');
  assert.equal(app.get('playButton').disabled, false);
  assert.equal(app.get('compareButton').disabled, false);
  assert.equal(app.get('stopButton').disabled, true);
  const resumed = app.get('playButton').listeners.click[0]();
  await resumed;
  assert.equal(app.state().playing, true);
  app.get('stopButton').click();
  assert.equal(app.state().playing, false);
  assert.equal(app.state().lastAudition, false);
  assert(app.responses.every(button => button.disabled));
  assert.equal(JSON.parse(app.stored.get('phonoma-observations-v1')).length, 1);
});
test('PHONOMA records suggested labels as guided only after listening', async () => {
  const app = phonomaApp();
  app.get('promptMode').value = 'guided';
  app.get('promptMode').listeners.change[0]();
  app.modes[1].click();
  const labels = app.get('showLabels');
  labels.checked = true;
  for (const listener of labels.listeners.change) listener();
  assert.equal(labels.checked, true);
  const start = app.get('playButton').listeners.click[0]();
  await start;
  labels.checked = true;
  app.fireEnded();
  for (const listener of labels.listeners.change) listener();
  app.responses.find(button => button.dataset.response === 'vowel-like').click();
  const saved = JSON.parse(app.stored.get('phonoma-observations-v1'));
  assert.equal(saved[0].instruction_mode, 'guided');
  assert.equal(saved[0].guided_labels_shown, true);
});
test('P-0005 runs seeded opaque conditions one at a time and exports stimulus separately from report', async () => {
  const app = phonomaApp({ missingConfidence: true });
  assert.equal(app.get('confidence'), null);
  app.modes.find(button => button.dataset.mode === 'missing-f0').click();
  app.get('harmonicF0').value = '200';
  app.get('harmonicSeed').value = '1';
  const firstId = Kernel.shuffle(['A', 'B'], 1)[0];
  await app.get('playButton').listeners.click[0]();
  assert.equal(app.state().mode, 'missing-f0');
  assert.equal(app.state().route, 'll');
  assert.equal(app.state().lastAudition, true);
  app.fireEnded();
  app.responses.find(button => button.dataset.harmonicOnly === 'true' && button.dataset.response === 'no-sound').click();
  const first = JSON.parse(app.stored.get('phonoma-observations-v1'))[0];
  const firstHasF0 = firstId === 'A';
  assert.equal(first.physical_stimulus.fundamental_hz, 200);
  assert.deepEqual(first.physical_stimulus.harmonics, firstHasF0 ? [1, 3, 4, 5, 6, 7, 8] : [3, 4, 5, 6, 7, 8]);
  assert.equal(first.physical_stimulus.include_f0, firstHasF0);
  assert.equal(first.subjective_outcome.response, 'no-sound');
  assert.equal(first.subjective_outcome.instruction_mode, 'neutral');
  assert.equal(app.get('exportButton').disabled, true);
  await app.get('playButton').listeners.click[0]();
  app.fireEnded();
  app.responses.find(button => button.dataset.harmonicOnly === 'true' && button.dataset.response === 'no-pitch').click();
  const pair = JSON.parse(app.stored.get('phonoma-observations-v1'));
  assert.deepEqual(pair.map(row => row.physical_stimulus.include_f0), [firstHasF0, !firstHasF0]);
  assert.deepEqual(pair.map(row => row.physical_stimulus.condition), firstId === 'A' ? ['present', 'missing'] : ['missing', 'present']);
  assert.equal(app.get('playButton').disabled, true);
  assert.equal(app.get('exportButton').disabled, false);
  app.get('exportButton').click();
  assert.equal(app.exportData().manifest.schema, 'limen.phonoma-observations/3');
});

test('P-0005 neutral labels hide the source and condition mapping; guided mode reveals both', () => {
  const app = phonomaApp();
  app.modes.find(button => button.dataset.mode === 'missing-f0').click();
  assert.equal(app.get('harmonicConditionNote').hidden, true);
  assert.equal(app.get('harmonicSourceNote').hidden, true);
  assert.match(app.html, /aria-describedby="harmonicF0Help"/);
  assert.match(app.html, /id="harmonicF0Help"/);
  assert.match(app.html, /id="harmonicSeedHelp"/);
  assert.match(app.html, /aria-describedby="harmonicSeedHelp"/);
  assert.deepEqual(app.get('harmonicCondition').options.map(option => option.textContent), ['Condition A', 'Condition B']);
  app.get('harmonicSeed').value = '2';
  app.get('harmonicSeed').listeners.change[0]();
  assert.deepEqual(app.get('harmonicCondition').options.map(option => option.textContent), ['Condition A', 'Condition B']);
  app.get('promptMode').value = 'guided';
  app.get('promptMode').listeners.change[0]();
  assert.equal(app.get('harmonicConditionNote').hidden, false);
  assert.equal(app.get('harmonicSourceNote').hidden, false);
  assert.match(app.get('harmonicConditionNote').textContent, /F0-present|missing-F0/);
  assert(app.get('harmonicCondition').options.every(option => /Missing F0|F0-present reference/.test(option.textContent)));
});

test('P-0005 STOP invalidates a pending start and prevents a stale response', async () => {
  const app = phonomaApp();
  app.modes.find(button => button.dataset.mode === 'missing-f0').click();
  const pending = app.get('playButton').listeners.click[0]();
  app.get('stopButton').click();
  await pending;
  assert.equal(app.state().lastAudition, false);
  assert(app.responses.filter(button => button.dataset.harmonicOnly === 'true').every(button => button.disabled));
  app.responses.find(button => button.dataset.harmonicOnly === 'true' && button.dataset.response === 'pitch').click();
  assert.deepEqual(JSON.parse(app.stored.get('phonoma-observations-v1')), []);
});
test('VIS P-0042 and P-0063 modes keep physical conditions separate from reports', () => {
  for (const [phenomenon, expected, response] of [
    ['P-0042', ['contrast-different', 'contrast-equal'], 'left-lighter'],
    ['P-0063', ['cube-standard', 'cube-rotated'], 'upper-left-front']
  ]) {
    const app = visualApp();
    app.get('phenomenon').value = phenomenon;
    app.get('phenomenon').listeners.change[0]();
    app.click('prepareButton');
    app.click('startButton');
    const seen = [];
    for (let trial = 0; trial < expected.length; trial++) {
      const label = app.get('conditionName').textContent;
      const condition = expected.find(id => !app.get(id).hidden);
      assert.match(label, /^Condition [AB]$/);
      assert.equal(app.get('sourceDetails').hidden, true);
      seen.push(condition);
      app.answers.find(button => button.dataset.phenomenon === phenomenon && button.dataset.answer === response).click();
      if (trial + 1 < expected.length) app.click('continueButton');
    }
    assert.deepEqual([...seen].sort(), [...expected].sort());
    app.click('exportButton');
    const manifest = app.exportData();
    assert.equal(manifest.settings.phenomenon_id, phenomenon);
    assert(manifest.schedule.every(row => row.physical_stimulus.phenomenon_id === phenomenon));
    assert(manifest.schedule.every(row => row.subjective_outcome.response === response));
    assert(manifest.schedule.every(row => !Object.hasOwn(row.physical_stimulus, 'response')));
    assert(manifest.schedule.every(row => !Object.hasOwn(row.subjective_outcome, 'condition')));
  }
});
function visualApp() {
  const ids = new Map();
  const defaults = { phenomenon: 'P-0035', instruction: 'neutral', seed: '17', confidence: '50' };
  const answers = [
    ['P-0035', 'contour'], ['P-0035', 'none'], ['P-0035', 'unclear'], ['P-0035', 'skip'],
    ['P-0042', 'left-lighter'], ['P-0042', 'same'], ['P-0042', 'right-lighter'], ['P-0042', 'unclear'], ['P-0042', 'skip'],
    ['P-0063', 'upper-left-front'], ['P-0063', 'lower-right-front'], ['P-0063', 'alternated'], ['P-0063', 'unclear'], ['P-0063', 'skip']
  ].map(([phenomenon, answer]) => {
    const button = mockElement(`answer-${phenomenon}-${answer}`);
    button.dataset = { phenomenon, answer };
    button.disabled = true;
    return button;
  });
  const get = id => {
    if (!ids.has(id)) ids.set(id, mockElement(id, defaults[id] || ''));
    return ids.get(id);
  };
  const document = { getElementById: get, querySelectorAll: selector => selector === '[data-answer]' ? answers : [], createElement: () => mockElement('download'), body: { appendChild() {} }, documentElement: { dataset: {} } };
  for (const id of ['aligned', 'rotated', 'real', 'contrast-different', 'contrast-equal', 'cube-standard', 'cube-rotated', 'contourStimulus', 'contrastStimulus', 'cubeStimulus']) get(id).hidden = true;
  let exported = '', cleanupDelay = null;
  class BlobCapture { constructor(parts) { exported = parts.join(''); } }
  const context = vm.createContext({ document, Blob: BlobCapture, URL: { createObjectURL: () => 'blob:test', revokeObjectURL() {} }, Date, JSON, Math, Number, String, setTimeout: (fn, delay) => { cleanupDelay = delay; return 1; } });
  context.window = context;
  vm.runInContext(read('app/experiments/apparatus-kernel.js'), context);
  vm.runInContext(inline(read('app/experiments/visual-lab.html'), /<script>([\s\S]*?)<\/script>/), context);
  return { get, answers, click: id => get(id).click(), state: () => document.documentElement.dataset.state, exportData: () => JSON.parse(exported), cleanupDelay: () => cleanupDelay };
}


test('VIS seeded order randomizes three conditions within selected neutral or guided prompt', () => {
  const run = instruction => {
    const app = visualApp();
    app.get('instruction').value = instruction;
    app.get('instruction').listeners.change[0]();
    app.click('prepareButton');
    assert.equal(app.state(), 'ready');
    assert.equal(app.get('trial').hidden, true);
    assert.match(app.get('status').textContent, /three conditions/);
    app.click('startButton');
    const seen = [];
    for (let trial = 0; trial < 3; trial++) {
      assert.equal(app.state(), 'presenting');
      const label = app.get('conditionName').textContent;
      const activeShape = ['aligned', 'rotated', 'real'].filter(id => !app.get(id).hidden);
      assert.equal(activeShape.length, 1);
      assert.equal(label, instruction === 'neutral' ? 'Condition ' + String.fromCharCode(65 + ['aligned', 'rotated', 'real'].indexOf(activeShape[0])) : ({aligned:'Aligned-inducer contour hypothesis',rotated:'180° rotated-inducer control',real:'Explicit real-contour control'})[activeShape[0]]);
      if (instruction === 'neutral') assert.equal(app.get('sourceDetails').hidden, true);
      assert(app.get('trialProgress').textContent.includes(`Prompt: ${instruction}`));
      seen.push(activeShape[0]);
      app.answers[trial].click();
      assert.equal(app.state(), 'response');
      assert.equal(app.get('stopButton').disabled, true);
      assert.equal(app.get('status').textContent, 'Response recorded in memory. Continue or reset.');
      app.click('continueButton');
    }
    assert.equal(app.state(), 'recorded');
    assert.equal(new Set(seen).size, 3);
    if (instruction === 'neutral') assert.equal(app.get('sourceDetails').hidden, false);
    app.click('exportButton');
    return { seen, manifest: app.exportData(), cleanupDelay: app.cleanupDelay() };
  };
  const neutral = run('neutral'), repeated = run('neutral'), guided = run('guided');
  assert.deepEqual(neutral.manifest.schedule.map(row => row.physical_stimulus.condition), neutral.seen);
  assert(neutral.manifest.schedule.every(row => row.prompt_mode === 'neutral'));
  assert(guided.manifest.schedule.every(row => row.prompt_mode === 'guided'));
  assert.equal(neutral.manifest.schema, 'limen-apparatus-export/2');
  assert.equal(neutral.manifest.apparatus, 'VIS-001');
  assert.equal(neutral.manifest.diagnostics.studyStatus, 'not_conducted');
  assert.equal(neutral.manifest.diagnostics.perceptualValidation, 'not_established');
  assert.equal(Object.hasOwn(neutral.manifest.diagnostics, 'humanEvidence'), false);
  assert.equal(neutral.cleanupDelay, 500);
});
test('VIS neutral condition IDs hide mapping for every condition; guided mode reveals it', () => {
  for (const [phenomenon, conditions, names] of [
    ['P-0042', ['contrast-different', 'contrast-equal'], ['Different surrounds · same-gray targets', 'Equal-surround control']],
    ['P-0063', ['cube-standard', 'cube-rotated'], ['Static cube · 0°', 'Static cube · 180°']]
  ]) {
    for (const instruction of ['neutral', 'guided']) {
      const app = visualApp();
      app.get('phenomenon').value = phenomenon;
      app.get('phenomenon').listeners.change[0]();
      app.get('instruction').value = instruction;
      app.get('instruction').listeners.change[0]();
      app.click('prepareButton');
      app.click('startButton');
      for (let trial = 0; trial < conditions.length; trial++) {
        const active = conditions.find(id => !app.get(id).hidden);
        const index = conditions.indexOf(active);
        assert.equal(app.get('conditionName').textContent, instruction === 'neutral' ? `Condition ${String.fromCharCode(65 + index)}` : names[index]);
        assert.equal(app.get('sourceDetails').hidden, instruction === 'neutral');
        assert.equal(app.get('sourceNoteDetails').hidden, instruction === 'neutral');
        assert.equal(app.get('neutralHelp').hidden, instruction === 'neutral');
        app.answers.find(button => button.dataset.phenomenon === phenomenon && button.dataset.answer === 'unclear').click();
        if (trial + 1 < conditions.length) app.click('continueButton');
      }
    }
  }
});

test('VIS STOP hides stimulus and rejects a stale answer; reset clears state', () => {
  const app = visualApp();
  app.click('prepareButton');
  app.click('startButton');
  app.click('stopButton');
  assert(['aligned', 'rotated', 'real', 'contrast-different', 'contrast-equal', 'cube-standard', 'cube-rotated'].every(id => app.get(id).hidden));
  app.answers[0].click();
  assert.equal(app.state(), 'cancelled');
  assert.equal(app.get('trial').hidden, true);
  assert.equal(app.get('exportButton').disabled, true);
  app.click('resetButton');
  assert.equal(app.state(), 'idle');
  assert.equal(app.get('status').textContent, 'Idle. Nothing is shown or recorded.');
});
function calibrationApp({ audio = true, panner = true, deferredResume = false, rejectResume = false } = {}) {
  const ids = new Map();
  const get = id => { if (!ids.has(id)) ids.set(id, mockElement(id)); return ids.get(id); };
  const document = { getElementById: get, documentElement: { dataset: {} } };
  let contexts = 0, releaseResume;
  const oscillators = [], panners = [], gains = [];
  class AudioContextFake {
    constructor() {
      contexts++;
      this.state = 'suspended';
      this.currentTime = 1;
      this.sampleRate = 48000;
      this.destination = { channelCount: 2, maxChannelCount: 2 };
      if (!panner) this.createStereoPanner = undefined;
    }
    resume() {
      if (rejectResume) return Promise.reject(new Error('resume rejected'));
      if (deferredResume) return new Promise(resolve => { releaseResume = () => { this.state = 'running'; resolve(); }; });
      this.state = 'running';
      return Promise.resolve();
    }
    createOscillator() {
      const source = { type: '', frequency: { value: 0 }, onended: null, stops: 0, connects: 0, connect() { this.connects++; }, disconnect() {}, start() {}, stop() { this.stops++; } };
      oscillators.push(source);
      return source;
    }
    createGain() {
      const values = [];
      const amp = { gain: { value: 0, cancelScheduledValues() {}, setValueAtTime(value) { values.push(value); }, linearRampToValueAtTime(value) { values.push(value); } }, connect() {}, disconnect() {} };
      gains.push({ amp, values });
      return amp;
    }
    createStereoPanner() {
      const node = { pan: { value: 0 }, connect() {}, disconnect() {} };
      panners.push(node);
      return node;
    }
  }
  const context = vm.createContext({ document, setTimeout, clearTimeout, Promise, Number, String });
  context.window = context;
  if (audio) context.AudioContext = AudioContextFake;
  vm.runInContext(inline(read('app/calibration.html'), /<script>([\s\S]*?)<\/script>/), context);
  return {
    get, click: id => get(id).click(), state: () => document.documentElement.dataset.calibrationState,
    counts: () => ({ contexts, oscillators: oscillators.length, panners: panners.length }),
    pans: () => panners.map(node => node.pan.value), gains: () => gains.map(item => item.values),
    stopped: () => oscillators.map(source => source.stops), release: () => releaseResume()
  };
}

test('FC-003 starts silent and requests explicit left, right, and centered software pan', async () => {
  for (const [button, pan, label] of [['playLeft', -1, 'Left'], ['playRight', 1, 'Right'], ['playCenter', 0, 'Centered reference']]) {
    const app = calibrationApp();
    assert.equal(app.state(), 'idle');
    assert.equal(app.counts().contexts, 0);
    await app.click(button);
    assert.equal(app.state(), 'presenting');
    assert.deepEqual(app.pans(), [pan]);
    assert.equal(app.get('audioContextState').textContent, 'running');
    assert.match(app.get('destinationChannels').textContent, /2 reported/);
    assert.equal(app.get('requestedPan').textContent, label);
    assert(app.gains()[0].every(value => value <= 0.035));
    assert.equal(app.get('stopRoute').disabled, false);
    app.click('stopRoute');
    assert.equal(app.state(), 'cancelled');
    assert(app.stopped()[0] >= 1);
    assert.match(app.get('routeStatus').textContent, /No response or result was saved/);
  }
});

test('FC-003 STOP and Reset invalidate deferred AudioContext resume', async () => {
  for (const control of ['stopRoute', 'resetRoute']) {
    const app = calibrationApp({ deferredResume: true });
    const pending = app.click('playLeft');
    assert.equal(app.state(), 'starting');
    app.click(control);
    assert.equal(app.state(), control === 'stopRoute' ? 'cancelled' : 'idle');
    app.release();
    await pending;
    assert.equal(app.counts().oscillators, 0);
    assert.equal(app.state(), control === 'stopRoute' ? 'cancelled' : 'idle');
  }
});

test('FC-003 reports unsupported Web Audio, missing StereoPannerNode, and resume errors', async () => {
  const noWebAudio = calibrationApp({ audio: false });
  await noWebAudio.click('playLeft');
  assert.equal(noWebAudio.state(), 'unsupported');
  assert.match(noWebAudio.get('routeStatus').textContent, /Web Audio is unavailable/);

  const noPanner = calibrationApp({ panner: false });
  await noPanner.click('playRight');
  assert.equal(noPanner.state(), 'unsupported');
  assert.match(noPanner.get('routeStatus').textContent, /Stereo panning is unavailable/);
  assert.equal(noPanner.counts().oscillators, 0);

  const resumeFailure = calibrationApp({ rejectResume: true });
  await resumeFailure.click('playCenter');
  assert.equal(resumeFailure.state(), 'error');
  assert.match(resumeFailure.get('routeStatus').textContent, /resume rejected/);
  assert.equal(resumeFailure.counts().oscillators, 0);
});
