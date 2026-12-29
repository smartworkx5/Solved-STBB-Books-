// GBHS Sabu Rahu — Mid Term marks entry API (Vercel serverless function)
// Storage: Vercel KV (Upstash REST) if KV_REST_API_URL/KV_REST_API_TOKEN set,
// else Vercel Blob if BLOB_READ_WRITE_TOKEN set. No other dependencies.
const crypto = require('crypto');

const SALT = 'gbhs-marks-v1:';
const ENTRY_HASH = '4cdfd892ecc993dfec4ebddadd7a40d8d0e23e407295d693d061d4245bbd354c';
const ADMIN_HASH = 'd425ffe7786a84fce01bd1bc744e8b0ef927d7e67e0d0e214b0265876a3a8884';

const JUNIOR = ['English','Mathematics','General Science','Islamiat','Mother Tongue','Non Mother Tongue','Social Studies'];
const REMOVED_SUBJECTS = ['Asan Sindhi','Asan Urdu','Urdu Lazmi'];
const DEFAULT_CONFIG = {
  school: 'Government Boys High School Sabu Rahu',
  exam: 'Mid Term 2026-2027',
  classes: {
    '4': { sections: ['A','B','None'], subjects: JUNIOR.slice() },
    '5': { sections: ['A','B','None'], subjects: JUNIOR.slice() },
    '6': { sections: ['A','B','None'], subjects: JUNIOR.slice() },
    '7': { sections: ['A','B','None'], subjects: JUNIOR.slice() },
    '8': { sections: ['A','B','None'], subjects: JUNIOR.concat(['Arabic']) },
    '9': { sections: ['A','B','None'], subjects: ['English','Mathematics','Physics','Chemistry','Biology','Computer Science','Islamiat','Mother Tongue','Non Mother Tongue','Social Studies'] },
    '10': { sections: ['A','B','None'], subjects: ['English','Mathematics','Physics','Chemistry','Biology','Computer Science','Pakistan Studies','Mother Tongue','Non Mother Tongue'] }
  },
  totals: {},        // "class|subject" -> total marks (default 100)
  classSize: {},     // "class|section" -> expected students (default 60)
  adminHash: null    // changed PIN hash, if Tasleem changes it
};

function hash(s) { return crypto.createHash('sha256').update(SALT + String(s || '')).digest('hex'); }
function safeEq(a, b) { try { return crypto.timingSafeEqual(Buffer.from(a), Buffer.from(b)); } catch (e) { return false; } }
function clean(s, n) { return String(s == null ? '' : s).replace(/[<>&"']/g, '').trim().slice(0, n || 60); }
function keyPart(s) { return clean(s, 40).replace(/[^A-Za-z0-9 ._-]/g, ''); }

// ---------- storage ----------
const KV_URL = process.env.KV_REST_API_URL, KV_TOKEN = process.env.KV_REST_API_TOKEN;
const BLOB_TOKEN = process.env.BLOB_READ_WRITE_TOKEN;
const hasKV = !!(KV_URL && KV_TOKEN), hasBlob = !!BLOB_TOKEN;

async function kvCmd(cmd) {
  const r = await fetch(KV_URL, { method: 'POST', headers: { Authorization: 'Bearer ' + KV_TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify(cmd) });
  if (!r.ok) throw new Error('kv ' + r.status);
  const j = await r.json(); return j.result;
}
async function blobList(prefix) {
  const r = await fetch('https://blob.vercel-storage.com/?prefix=' + encodeURIComponent(prefix) + '&limit=1000',
    { headers: { Authorization: 'Bearer ' + BLOB_TOKEN } });
  if (!r.ok) throw new Error('blob list ' + r.status);
  return (await r.json()).blobs || [];
}
const urlCache = new Map();
async function storeGet(key) {
  if (hasKV) { const v = await kvCmd(['GET', 'gbhs:' + key]); return v ? JSON.parse(v) : null; }
  const cached = urlCache.get(key);
  if (cached) {
    const r = await fetch(cached + '?t=' + Date.now() + Math.random(), { cache: 'no-store' });
    if (r.ok) return await r.json();
    urlCache.delete(key);
  }
  const blobs = await blobList('gbhs-marks/' + key + '.json');
  const b = blobs.find(x => x.pathname === 'gbhs-marks/' + key + '.json');
  if (!b) return null;
  urlCache.set(key, b.url);
  const r = await fetch(b.url + '?t=' + Date.now() + Math.random(), { cache: 'no-store' });
  if (!r.ok) return null;
  return await r.json();
}
async function storeSet(key, obj) {
  if (hasKV) { await kvCmd(['SET', 'gbhs:' + key, JSON.stringify(obj)]); return; }
  const r = await fetch('https://blob.vercel-storage.com/gbhs-marks/' + key + '.json', {
    method: 'PUT',
    headers: { Authorization: 'Bearer ' + BLOB_TOKEN, 'x-content-type': 'application/json', 'x-add-random-suffix': '0', 'x-allow-overwrite': '1', 'x-cache-control-max-age': '0' },
    body: JSON.stringify(obj)
  });
  if (!r.ok) throw new Error('blob put ' + r.status + ' ' + (await r.text()).slice(0, 200));
  try { const j = await r.json(); if (j && j.url) urlCache.set(key, j.url); } catch (e) {}
}
async function storeKeys(prefix) {
  if (hasKV) { const ks = await kvCmd(['KEYS', 'gbhs:' + prefix + '*']); return (ks || []).map(k => k.slice(5)); }
  const blobs = await blobList('gbhs-marks/' + prefix);
  return blobs.map(b => b.pathname.replace('gbhs-marks/', '').replace(/\.json$/, ''));
}
// Read every object under a prefix in parallel (one list + parallel fetches).
async function storeGetPrefix(prefix) {
  if (hasKV) {
    const ks = await storeKeys(prefix);
    const vals = await Promise.all(ks.map(k => storeGet(k)));
    const out = {}; ks.forEach((k, i) => { if (vals[i]) out[k] = vals[i]; });
    return out;
  }
  const blobs = await blobList('gbhs-marks/' + prefix);
  const out = {};
  await Promise.all(blobs.map(async b => {
    const key = b.pathname.replace('gbhs-marks/', '').replace(/\.json$/, '');
    urlCache.set(key, b.url);
    try { const r = await fetch(b.url + '?t=' + Date.now() + Math.random(), { cache: 'no-store' }); if (r.ok) out[key] = await r.json(); } catch (e) {}
  }));
  return out;
}
async function storeDeletePrefix(prefix) {
  if (hasKV) { const ks = await storeKeys(prefix); if (ks.length) await kvCmd(['DEL'].concat(ks.map(k => 'gbhs:' + k))); return; }
  const blobs = await blobList('gbhs-marks/' + prefix);
  if (!blobs.length) return;
  const r = await fetch('https://blob.vercel-storage.com/delete', {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + BLOB_TOKEN, 'Content-Type': 'application/json' },
    body: JSON.stringify({ urls: blobs.map(b => b.url) })
  });
  if (!r.ok) throw new Error('blob delete ' + r.status);
  blobs.forEach(b => urlCache.delete(b.pathname.replace('gbhs-marks/', '').replace(/\.json$/, '')));
}

// ---------- rate limit (per instance, best effort) ----------
const hits = new Map();
function rateOk(ip, limit) {
  const now = Date.now(), arr = (hits.get(ip) || []).filter(t => now - t < 60000);
  arr.push(now); hits.set(ip, arr);
  return arr.length <= (limit || 240);
}

function normalizeConfig(c) {
  // Tasleem 2026-12-29: Mother Tongue ke baad Non Mother Tongue;
  // Asan Sindhi / Asan Urdu / Urdu Lazmi list se hatao.
  // Sirf subject list badalti hai, purana marks data delete nahi hota.
  for (const cls of Object.values(c.classes || {})) {
    if (!Array.isArray(cls.subjects)) continue;
    cls.subjects = cls.subjects.filter(s => !REMOVED_SUBJECTS.includes(s));
    const i = cls.subjects.indexOf('Mother Tongue');
    if (i >= 0 && !cls.subjects.includes('Non Mother Tongue')) cls.subjects.splice(i + 1, 0, 'Non Mother Tongue');
  }
  return c;
}

let cfgCache = null, cfgCacheAt = 0;
async function getConfig() {
  if (cfgCache && Date.now() - cfgCacheAt < 30000) return cfgCache;
  const c = await storeGet('config');
  cfgCache = normalizeConfig((c && c.classes) ? c : JSON.parse(JSON.stringify(DEFAULT_CONFIG)));
  cfgCacheAt = Date.now();
  return cfgCache;
}
function setConfigCache(c) { cfgCache = c; cfgCacheAt = Date.now(); }

// Entries: legacy one-blob-per-subject data stays as base; every new save is
// one small object per roll (e2/...) so two teachers never overwrite each
// other and a batch save is parallel puts, no read-modify-write.
function entryKey(cls, sec, sub, roll) { return 'e2/' + cls + '_' + sec + '_' + sub + '/' + roll; }
function overlayRolls(entries, rolls) {
  for (const [key, val] of Object.entries(rolls)) {
    const roll = key.split('/').pop();
    if (!val) continue;
    if (val.deleted) { if (!entries[roll] || (val.at || 0) >= (entries[roll].at || 0)) delete entries[roll]; }
    else if (!entries[roll] || (val.at || 0) >= (entries[roll].at || 0)) entries[roll] = { m: val.m, by: val.by || '', at: val.at || 0 };
  }
  return entries;
}
async function readSubject(cls, sec, sub) {
  const [legacy, rolls] = await Promise.all([
    storeGet('e/' + cls + '_' + sec + '_' + sub),
    storeGetPrefix('e2/' + cls + '_' + sec + '_' + sub + '/')
  ]);
  const data = legacy && legacy.entries ? legacy : { entries: {} };
  overlayRolls(data.entries, rolls);
  return data;
}
function validateEntry(config, item) {
  const cls = keyPart(item.class), sec = keyPart(item.section), sub = keyPart(item.subject);
  const roll = parseInt(item.roll, 10);
  if (!config.classes[cls]) return { error: 'Class not found' };
  if (!config.classes[cls].subjects.includes(sub)) return { error: 'Subject not found for this class' };
  if (!roll || roll < 1 || roll > 500) return { error: 'Roll number wrong' };
  const total = Number(config.totals[cls + '|' + sub] || item.total || 100);
  let marks = item.marks;
  if (marks !== 'A' && !item.delete) { marks = Number(marks); if (!isFinite(marks) || marks < 0 || marks > total) return { error: 'Marks must be 0 to ' + total + ', or A for absent' }; }
  return { cls, sec, sub, roll, total, marks };
}
async function writeEntry(config, item) {
  const v = validateEntry(config, item);
  if (v.error) return v;
  const at = Number(item.at) || Date.now();
  const obj = item.delete ? { deleted: true, at } : { m: v.marks, by: clean(item.teacher, 40), at };
  await storeSet(entryKey(v.cls, v.sec, v.sub, v.roll), obj);
  return { ok: true };
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex, nofollow, noarchive');
  const ip = (req.headers['x-forwarded-for'] || 'x').split(',')[0].trim();
  if (!rateOk(ip)) return res.status(429).json({ error: 'Too many requests. Wait one minute.' });
  if (!hasKV && !hasBlob) return res.status(503).json({ error: 'setup_needed', message: 'Storage not connected yet.' });

  let body = {};
  if (req.method === 'POST') { try { body = typeof req.body === 'string' ? JSON.parse(req.body) : (req.body || {}); } catch (e) { return res.status(400).json({ error: 'Bad data' }); } }
  const q = req.query || {};
  const action = body.action || q.action || 'config';
  const entryCode = req.headers['x-entry-code'] || body.code || q.code || '';
  const adminPin = req.headers['x-admin-pin'] || body.pin || '';
  const config = await getConfig();
  const isTeacher = safeEq(hash(entryCode), ENTRY_HASH);
  const isAdmin = safeEq(hash(adminPin), config.adminHash || ADMIN_HASH);

  try {
    if (action === 'config') {
      if (!isTeacher && !isAdmin) return res.status(401).json({ error: 'Wrong link code. Ask Tasleem for the correct link.' });
      const { adminHash, ...pub } = config;
      return res.json({ config: pub, admin: isAdmin });
    }

    if (action === 'subject') { // GET one class/section/subject entries
      if (!isTeacher && !isAdmin) return res.status(401).json({ error: 'Wrong link code.' });
      return res.json({ data: await readSubject(keyPart(q.class), keyPart(q.section), keyPart(q.subject)) });
    }

    if (action === 'save') { // one roll entry (teacher)
      if (!isTeacher && !isAdmin) return res.status(401).json({ error: 'Wrong link code.' });
      const v = validateEntry(config, body);
      if (v.error) return res.status(400).json({ error: v.error });
      if (!body.replace && !body.delete) {
        const cur = await readSubject(v.cls, v.sec, v.sub);
        const old = cur.entries[v.roll];
        if (old) return res.json({ duplicate: true, old });
      }
      const r = await writeEntry(config, body);
      if (r.error) return res.status(400).json({ error: r.error });
      return res.json({ ok: true });
    }

    if (action === 'batch') { // many roll entries in one request (background queue)
      if (!isTeacher && !isAdmin) return res.status(401).json({ error: 'Wrong link code.' });
      const items = Array.isArray(body.items) ? body.items.slice(0, 200) : [];
      const saved = [], failed = [];
      for (let i = 0; i < items.length; i += 20) {
        await Promise.all(items.slice(i, i + 20).map(async item => {
          try {
            const r = await writeEntry(config, item);
            if (r.error) failed.push({ id: item.id, error: r.error });
            else saved.push(item.id);
          } catch (e) { failed.push({ id: item.id, error: String(e.message || e).slice(0, 120) }); }
        }));
      }
      return res.json({ ok: true, saved, failed });
    }

    if (action === 'results') { // admin: all subjects of one class/section + names
      if (!isAdmin) return res.status(401).json({ error: 'Wrong PIN' });
      const cls = keyPart(q.class), sec = keyPart(q.section);
      const subjects = (config.classes[cls] || {}).subjects || [];
      const [legacies, rolls, names] = await Promise.all([
        Promise.all(subjects.map(sub => storeGet('e/' + cls + '_' + sec + '_' + sub))),
        storeGetPrefix('e2/' + cls + '_' + sec + '_'),
        storeGet('names/' + cls + '_' + sec)
      ]);
      const out = {};
      subjects.forEach((sub, i) => { out[sub] = legacies[i] && legacies[i].entries ? legacies[i] : { entries: {} }; });
      const bySubject = {};
      for (const [key, val] of Object.entries(rolls)) {
        const parts = key.split('/'); // e2, cls_sec_subject, roll
        const sub = parts[1].slice((cls + '_' + sec + '_').length);
        if (!out[sub]) continue;
        (bySubject[sub] = bySubject[sub] || {})[key] = val;
      }
      for (const sub of subjects) if (bySubject[sub]) overlayRolls(out[sub].entries, bySubject[sub]);
      const namesObj = names || {};
      const { adminHash, ...pub } = config;
      return res.json({ config: pub, subjects: out, names: namesObj });
    }

    if (action === 'admin') { // admin changes: add class/subject, totals, size, names, PIN
      if (!isAdmin) return res.status(401).json({ error: 'Wrong PIN' });
      const op = body.op;
      if (op === 'addClass') {
        const cls = keyPart(body.class); if (!cls) return res.status(400).json({ error: 'Class name empty' });
        if (!config.classes[cls]) config.classes[cls] = { sections: ['A','B','None'], subjects: JUNIOR.slice() };
      } else if (op === 'addSubject') {
        const cls = keyPart(body.class), sub = keyPart(body.subject);
        if (!config.classes[cls] || !sub) return res.status(400).json({ error: 'Class/subject empty' });
        if (!config.classes[cls].subjects.includes(sub)) config.classes[cls].subjects.push(sub);
        if (body.total) config.totals[cls + '|' + sub] = Number(body.total);
      } else if (op === 'removeSubject') {
        const cls = keyPart(body.class), sub = keyPart(body.subject);
        if (config.classes[cls]) config.classes[cls].subjects = config.classes[cls].subjects.filter(s => s !== sub);
      } else if (op === 'setTotal') {
        config.totals[keyPart(body.class) + '|' + keyPart(body.subject)] = Number(body.total);
      } else if (op === 'setSize') {
        config.classSize[keyPart(body.class) + '|' + keyPart(body.section)] = Number(body.size);
      } else if (op === 'setNames') {
        await storeSet('names/' + keyPart(body.class) + '_' + keyPart(body.section), body.names || {});
        return res.json({ ok: true });
      } else if (op === 'setPin') {
        if (!/^\d{4,12}$/.test(String(body.newPin || ''))) return res.status(400).json({ error: 'PIN must be 4 to 12 numbers' });
        config.adminHash = hash(body.newPin);
      } else if (op === 'clearSubject') {
        const ck = keyPart(body.class) + '_' + keyPart(body.section) + '_' + keyPart(body.subject);
        await Promise.all([storeSet('e/' + ck, { entries: {} }), storeDeletePrefix('e2/' + ck + '/')]);
        return res.json({ ok: true });
      } else return res.status(400).json({ error: 'Unknown admin action' });
      await storeSet('config', config); setConfigCache(config);
      const { adminHash, ...pub } = config;
      return res.json({ ok: true, config: pub });
    }

    return res.status(400).json({ error: 'Unknown action' });
  } catch (e) {
    return res.status(500).json({ error: 'Server error: ' + String(e.message || e).slice(0, 160) });
  }
};
