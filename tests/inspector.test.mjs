import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { runInNewContext } from 'node:vm';

const read = name => readFileSync(new URL('../sourcetrail/static/' + name, import.meta.url), 'utf8');
const script = read('index.html').match(/<script>([\s\S]*?)<\/script>/)[1];
const inspector = {
  document: { getElementById: () => ({ addEventListener() {} }), querySelectorAll: () => [] },
  fetch: async () => ({ ok: true, json: () => ({}) })
};
runInNewContext(script, inspector);

test('the saved documentation title is only a hint when no version was detected', () => {
  const source = JSON.parse(read('sample.json')).sources[0];
  assert.equal(inspector.sourceVersionLabel(source), 'Title reports 3.15.0 (unverified)');
  assert.equal(source.version, null);
  assert.equal(inspector.sourceVersionLabel({ ...source, version: '3.14' }), 'Version 3.14');
  assert.equal(inspector.sourceVersionLabel({ title: 'Report dated 2026.10.13' }), 'Version not identified');
});
