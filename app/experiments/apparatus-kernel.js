(function (root) {
  'use strict';

  const VERSION = '1.0.0';
  const STATES = Object.freeze(['idle', 'configured', 'ready', 'presenting', 'response', 'recorded', 'cancelled']);

  function seedNumber(seed) {
    if (!Number.isInteger(seed) || seed < 0 || seed > 0xffffffff) {
      throw new RangeError('Seed must be an integer from 0 to 4294967295.');
    }
    return seed >>> 0;
  }

  function createRandom(seed) {
    let state = seedNumber(seed);
    return function () {
      state = (state + 0x6D2B79F5) | 0;
      let value = Math.imul(state ^ (state >>> 15), state | 1);
      value ^= value + Math.imul(value ^ (value >>> 7), value | 61);
      return ((value ^ (value >>> 14)) >>> 0) / 4294967296;
    };
  }

  function shuffle(values, seed) {
    if (!Array.isArray(values)) throw new TypeError('Shuffle input must be an array.');
    const result = values.slice(), random = createRandom(seed);
    for (let i = result.length - 1; i > 0; i--) {
      const j = Math.floor(random() * (i + 1));
      [result[i], result[j]] = [result[j], result[i]];
    }
    return result;
  }

  function signalDiagnostics(channels, sampleRate) {
    if (!Array.isArray(channels) || channels.length === 0) throw new TypeError('Signal must contain at least one channel.');
    if (!Number.isFinite(sampleRate) || sampleRate <= 0) throw new RangeError('Sample rate must be finite and positive.');
    const sampleCount = channels[0] && channels[0].length;
    if (!Number.isSafeInteger(sampleCount) || sampleCount <= 0) throw new RangeError('Signal channels must contain at least one sample.');
    let peak = 0, totalEnergy = 0;
    const rmsPerChannel = [];
    for (const channel of channels) {
      if (!channel || channel.length !== sampleCount) throw new RangeError('Signal channels must have equal sample counts.');
      let energy = 0;
      for (let i = 0; i < sampleCount; i++) {
        const sample = channel[i];
        if (!Number.isFinite(sample)) throw new RangeError('Signal contains a non-finite sample.');
        peak = Math.max(peak, Math.abs(sample));
        energy += sample * sample;
        if (!Number.isFinite(energy)) throw new RangeError('Signal RMS exceeds the finite numeric range.');
      }
      rmsPerChannel.push(Math.sqrt(energy / sampleCount));
      totalEnergy += energy;
      if (!Number.isFinite(totalEnergy)) throw new RangeError('Signal RMS exceeds the finite numeric range.');
    }
    return {
      finite: true,
      sampleCount,
      channelCount: channels.length,
      sampleRate,
      durationSeconds: sampleCount / sampleRate,
      peak,
      rms: Math.sqrt(totalEnergy / (sampleCount * channels.length)),
      rmsPerChannel
    };
  }

  function isRecord(value) {
    return value !== null && typeof value === 'object' && !Array.isArray(value);
  }

  function createManifest(fields) {
    if (!isRecord(fields)) throw new TypeError('Manifest input must be an object.');
    for (const key of ['schema', 'apparatus', 'version', 'exportedAt']) {
      if (typeof fields[key] !== 'string' || !fields[key].trim()) throw new TypeError('Manifest requires ' + key + '.');
    }
    if (!Number.isFinite(Date.parse(fields.exportedAt))) throw new RangeError('Manifest export time is invalid.');
    if (!isRecord(fields.generator) || typeof fields.generator.name !== 'string' || !fields.generator.name.trim() || typeof fields.generator.version !== 'string' || !fields.generator.version.trim()) {
      throw new TypeError('Manifest generator requires a name and version.');
    }
    if (!isRecord(fields.settings) || !isRecord(fields.diagnostics)) throw new TypeError('Manifest settings and diagnostics must be objects.');
    const seed = fields.seed == null ? null : seedNumber(fields.seed);
    if (fields.schedule !== undefined && (!Array.isArray(fields.schedule) || fields.schedule.some(item => !isRecord(item)))) {
      throw new TypeError('Manifest schedule must be an array of records.');
    }
    return {
      schema: fields.schema,
      apparatus: fields.apparatus,
      version: fields.version,
      exportedAt: fields.exportedAt,
      generator: { name: fields.generator.name, version: fields.generator.version },
      seed,
      settings: { ...fields.settings },
      diagnostics: { ...fields.diagnostics },
      ...(fields.schedule === undefined ? {} : { schedule: fields.schedule.map(item => ({ ...item })) })
    };
  }

  function createLifecycle(initial = 'idle') {
    let state = initial;
    if (!STATES.includes(state)) throw new RangeError('Unknown lifecycle state: ' + state);
    return {
      get state() { return state; },
      set(next) {
        if (!STATES.includes(next)) throw new RangeError('Unknown lifecycle state: ' + next);
        state = next;
        return state;
      }
    };
  }

  const api = Object.freeze({ VERSION, STATES, createRandom, shuffle, signalDiagnostics, createManifest, createLifecycle });
  root.LimenApparatusKernel = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
