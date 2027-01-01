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
// 2026-12-31 fix: pehle har read par blob list() hota tha (advanced operation)
// aur cache-buster se har fetch cache MISS (simple operation) tha. Is se Vercel
// Blob free quota khatam ho gaya aur store suspend ho gaya, result band ho gaya.
// Ab: known key direct public URL se parho (koi list nahi), aur ek index blob
// mein saara data rakho taake result search sirf ek read kare.
const KV_URL = process.env.KV_REST_API_URL, KV_TOKEN = process.env.KV_REST_API_TOKEN;
const BLOB_TOKEN = process.env.BLOB_READ_WRITE_TOKEN;
const hasKV = !!(KV_URL && KV_TOKEN), hasBlob = !!BLOB_TOKEN;
const INDEX_KEY = 'index-7f3a9c51e8b24d6a';
// 2026-12-31: data Tasleem ke apne server par move ho gaya (Vercel Blob
// quota suspend ho gaya tha). Server token sirf Vercel env mein hai,
// browser mein kabhi nahi jata. Purana Blob data delete/overwrite nahi
// hota, wo alag mehfooz hai, khulne par merge hoga.
const https = require('https');
const SRV_HOST = process.env.MARKS_SERVER_HOST, SRV_TOKEN = process.env.MARKS_SERVER_TOKEN, SRV_FP = process.env.MARKS_SERVER_FP;
const hasServer = !!(SRV_HOST && SRV_TOKEN);
function serverReqOnce(method, path, bodyObj) {
  return new Promise((resolve, reject) => {
    const body = bodyObj ? JSON.stringify(bodyObj) : null;
    const req = https.request({ host: SRV_HOST, port: 8445, path, method, rejectUnauthorized: false, timeout: 10000,
      headers: Object.assign({ Authorization: 'Bearer ' + SRV_TOKEN }, body ? { 'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(body) } : {}) }, res => {
      const fp = res.socket.getPeerCertificate && res.socket.getPeerCertificate().fingerprint256;
      if (SRV_FP && fp && fp.replace(/:/g, '').toLowerCase() !== SRV_FP.replace(/:/g, '').toLowerCase()) { res.resume(); return reject(storeDownError()); }
      let data = '';
      res.on('data', c => data += c);
      res.on('end', () => {
        if (res.statusCode >= 200 && res.statusCode < 300) { try { resolve(JSON.parse(data || '{}')); } catch (e) { reject(storeDownError()); } }
        else reject(storeDownError());
      });
    });
    req.on('timeout', () => { req.destroy(); reject(storeDownError()); });
    req.on('error', () => reject(storeDownError()));
    if (body) req.write(body);
    req.end();
  });
}

// 2027-01-01 pending fix: server request ek dafa fail ho to khud dobara
// try karo (GET/PUT/batch sab idempotent hain, duplicate nahi banta).
async function serverReq(method, path, bodyObj) {
  let lastErr;
  for (let attempt = 0; attempt < 3; attempt++) {
    try { return await serverReqOnce(method, path, bodyObj); }
    catch (e) { lastErr = e; if (attempt < 2) await new Promise(r => setTimeout(r, 300 * (attempt + 1) * (attempt + 1))); }
  }
  throw lastErr;
}
function storeDownError() { const e = new Error('Storage abhi available nahi hai. Kuch der baad try karein.'); e.code = 'STORE_DOWN'; return e; }
function blobHost() {
  const parts = String(BLOB_TOKEN || '').split('_');
  return parts.length >= 4 ? parts[3].toLowerCase() + '.public.blob.vercel-storage.com' : null;
}
async function kvCmd(cmd) {
  const r = await fetch(KV_URL, { method: 'POST', headers: { Authorization: 'Bearer ' + KV_TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify(cmd) });
  if (!r.ok) throw storeDownError();
  const j = await r.json(); return j.result;
}
async function blobList(prefix) {
  const r = await fetch('https://blob.vercel-storage.com/?prefix=' + encodeURIComponent(prefix) + '&limit=1000',
    { headers: { Authorization: 'Bearer ' + BLOB_TOKEN } });
  if (r.status === 403) throw storeDownError();
  if (!r.ok) throw new Error('blob list ' + r.status);
  return (await r.json()).blobs || [];
}
async function fetchBlobJson(url, fresh) {
  const r = await fetch(fresh ? url + '?t=' + Date.now() : url, fresh ? { cache: 'no-store' } : undefined);
  if (r.status === 403) throw storeDownError();
  if (r.status === 404) return null;
  if (!r.ok) return null;
  return await r.json();
}
async function storeGet(key, fresh) {
  if (hasServer) { const r = await serverReq('GET', '/kv?key=' + encodeURIComponent(key)); return r.value || null; }
  if (hasKV) { const v = await kvCmd(['GET', 'gbhs:' + key]); return v ? JSON.parse(v) : null; }
  const host = blobHost();
  if (host) return fetchBlobJson('https://' + host + '/gbhs-marks/' + key.split('/').map(encodeURIComponent).join('/') + '.json', fresh);
  const blobs = await blobList('gbhs-marks/' + key + '.json');
  const b = blobs.find(x => x.pathname === 'gbhs-marks/' + key + '.json');
  return b ? fetchBlobJson(b.url, fresh) : null;
}
async function storeSet(key, obj) {
  if (hasServer) { await serverReq('PUT', '/kv', { key, value: obj }); return; }
  if (hasKV) { await kvCmd(['SET', 'gbhs:' + key, JSON.stringify(obj)]); return; }
  const r = await fetch('https://blob.vercel-storage.com/gbhs-marks/' + key + '.json', {
    method: 'PUT',
    headers: { Authorization: 'Bearer ' + BLOB_TOKEN, 'x-content-type': 'application/json', 'x-add-random-suffix': '0', 'x-allow-overwrite': '1', 'x-cache-control-max-age': '30' },
    body: JSON.stringify(obj)
  });
  if (r.status === 403) throw storeDownError();
  if (!r.ok) throw new Error('blob put ' + r.status + ' ' + (await r.text()).slice(0, 200));
}
// Saari entries + index ek hi atomic server write mein (2027-01-01 fix).
// Pehle har entry alag PUT thi; ek fail ho to poora batch pending rehta tha.
async function storeSetMany(values) {
  if (hasServer) { await serverReq('POST', '/batch', { values }); return; }
  for (const [k, v] of Object.entries(values)) await storeSet(k, v);
}
async function storeKeys(prefix) {
  if (hasServer) { const r = await serverReq('GET', '/keys?prefix=' + encodeURIComponent(prefix)); return r.keys || []; }
  if (hasKV) { const ks = await kvCmd(['KEYS', 'gbhs:' + prefix + '*']); return (ks || []).map(k => k.slice(5)); }
  const blobs = await blobList('gbhs-marks/' + prefix);
  return blobs.map(b => b.pathname.replace('gbhs-marks/', '').replace(/\.json$/, ''));
}
// Read every object under a prefix in parallel (one list + parallel fetches).
// Sirf index banane ke liye use hota hai, roz ke reads ke liye nahi.
async function storeGetPrefix(prefix) {
  if (hasServer) { const r = await serverReq('GET', '/prefix?prefix=' + encodeURIComponent(prefix)); return r.values || {}; }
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
    const v = await fetchBlobJson(b.url, false);
    if (v) out[key] = v;
  }));
  return out;
}
async function storeDeletePrefix(prefix) {
  if (hasServer) { await serverReq('POST', '/delete-prefix', { prefix }); return; }
  if (hasKV) { const ks = await storeKeys(prefix); if (ks.length) await kvCmd(['DEL'].concat(ks.map(k => 'gbhs:' + k))); return; }
  const blobs = await blobList('gbhs-marks/' + prefix);
  if (!blobs.length) return;
  const r = await fetch('https://blob.vercel-storage.com/delete', {
    method: 'POST',
    headers: { Authorization: 'Bearer ' + BLOB_TOKEN, 'Content-Type': 'application/json' },
    body: JSON.stringify({ urls: blobs.map(b => b.url) })
  });
  if (r.status === 403) throw storeDownError();
  if (!r.ok) throw new Error('blob delete ' + r.status);
}

// ---------- index (saara marks data ek blob mein) ----------
function publicConfig(c) { const { adminHash, ...pub } = c || {}; return pub; }
function emptyIndex(config) { return { v: 1, updatedAt: Date.now(), config: publicConfig(config), data: {} }; }
function indexClass(idx, cls, sec) {
  const k = cls + '_' + sec;
  if (!idx.data[k]) idx.data[k] = { names: {}, subjects: {} };
  return idx.data[k];
}
function applyToIndex(idx, cls, sec, sub, roll, obj) {
  const c = indexClass(idx, cls, sec);
  if (!c.subjects[sub]) c.subjects[sub] = {};
  if (!obj || obj.deleted) delete c.subjects[sub][roll];
  else c.subjects[sub][roll] = { m: obj.m, by: obj.by || '', at: obj.at || 0 };
  idx.updatedAt = Date.now();
}
async function buildIndex(config) {
  const idx = emptyIndex(config);
  const [legacy, rolls, names] = await Promise.all([
    storeGetPrefix('e/'), storeGetPrefix('e2/'), storeGetPrefix('names/')
  ]);
  for (const [key, val] of Object.entries(names)) {
    const rest = key.slice(6), i = rest.indexOf('_');
    if (i > 0) indexClass(idx, rest.slice(0, i), rest.slice(i + 1)).names = val || {};
  }
  for (const [key, val] of Object.entries(legacy)) {
    if (!val || !val.entries) continue;
    const rest = key.slice(2), i1 = rest.indexOf('_'), i2 = rest.indexOf('_', i1 + 1);
    if (i1 < 0 || i2 < 0) continue;
    const cls = rest.slice(0, i1), sec = rest.slice(i1 + 1, i2), sub = rest.slice(i2 + 1);
    for (const [roll, e] of Object.entries(val.entries)) applyToIndex(idx, cls, sec, sub, roll, e);
  }
  for (const [key, val] of Object.entries(rolls)) {
    const parts = key.split('/');
    if (parts.length !== 3) continue;
    const i1 = parts[1].indexOf('_'), i2 = parts[1].indexOf('_', i1 + 1);
    if (i1 < 0 || i2 < 0) continue;
    applyToIndex(idx, parts[1].slice(0, i1), parts[1].slice(i1 + 1, i2), parts[1].slice(i2 + 1), parts[2], val);
  }
  idx.config = publicConfig(config); idx.updatedAt = Date.now();
  await storeSet(INDEX_KEY, idx);
  return idx;
}
async function getIndex(config, buildIfMissing, fresh) {
  const idx = await storeGet(INDEX_KEY, fresh);
  if (idx && idx.data) return idx;
  return buildIfMissing ? buildIndex(config) : null;
}
async function updateIndex(config, fn) {
  const idx = await getIndex(config, true, true);
  fn(idx);
  idx.config = publicConfig(config); idx.updatedAt = Date.now();
  await storeSet(INDEX_KEY, idx);
  return idx;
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
  const c = await storeGet('config', true);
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
async function readSubject(cls, sec, sub, config) {
  const idx = config ? await getIndex(config, false, true) : null;
  if (idx) {
    const c = idx.data[cls + '_' + sec];
    return { entries: (c && c.subjects[sub]) || {} };
  }
  const [legacy, rolls] = await Promise.all([
    storeGet('e/' + cls + '_' + sec + '_' + sub, true),
    storeGetPrefix('e2/' + cls + '_' + sec + '_' + sub + '/')
  ]);
  const data = legacy && legacy.entries ? legacy : { entries: {} };
  overlayRolls(data.entries, rolls);
  return data;
}
function validateEntry(config, item) {
  const cls = keyPart(item.class), sec = keyPart(item.section), sub = keyPart(item.subject);
  // Roll number koi bhi positive number ho sakta hai (Tasleem order
  // 2027-01-01): koi upper limit nahi. Pehle 500 ki limit thi, is liye
  // roll 531+ wali entries Pending reh gayi thi. Sirf khaali, ghair-adad
  // ya zero reject hota hai. Digit string rakhi jati hai taake bohat
  // bara number bhi bilkul waisa hi save ho.
  const rollRaw = String(item.roll == null ? '' : item.roll).trim();
  const roll = /^\d+$/.test(rollRaw) ? rollRaw.replace(/^0+(?=\d)/, '') : '';
  if (!config.classes[cls]) return { error: 'Class not found' };
  if (!config.classes[cls].subjects.includes(sub)) return { error: 'Subject not found for this class' };
  if (!roll || roll === '0') return { error: 'Roll number wrong' };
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
  return { ok: true, v, obj };
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex, nofollow, noarchive');
  const ip = (req.headers['x-forwarded-for'] || 'x').split(',')[0].trim();
  if (!rateOk(ip)) return res.status(429).json({ error: 'Too many requests. Wait one minute.' });
  if (!hasServer && !hasKV && !hasBlob) return res.status(503).json({ error: 'setup_needed', message: 'Storage not connected yet.' });

  let body = {};
  if (req.method === 'POST') { try { body = typeof req.body === 'string' ? JSON.parse(req.body) : (req.body || {}); } catch (e) { return res.status(400).json({ error: 'Bad data' }); } }
  const q = req.query || {};
  const action = body.action || q.action || 'config';
  const entryCode = req.headers['x-entry-code'] || body.code || q.code || '';
  const adminPin = req.headers['x-admin-pin'] || body.pin || '';
  let config, isTeacher, isAdmin;
  try {
    config = await getConfig();
    isTeacher = safeEq(hash(entryCode), ENTRY_HASH);
    isAdmin = safeEq(hash(adminPin), config.adminHash || ADMIN_HASH);
    if (action === 'config') {
      if (!isTeacher && !isAdmin) return res.status(401).json({ error: 'Wrong link code. Ask Tasleem for the correct link.' });
      const { adminHash, ...pub } = config;
      return res.json({ config: pub, admin: isAdmin });
    }

    if (action === 'subject') { // GET one class/section/subject entries
      if (!isTeacher && !isAdmin) return res.status(401).json({ error: 'Wrong link code.' });
      return res.json({ data: await readSubject(keyPart(q.class), keyPart(q.section), keyPart(q.subject), config) });
    }

    if (action === 'save') { // one roll entry (teacher)
      if (!isTeacher && !isAdmin) return res.status(401).json({ error: 'Wrong link code.' });
      const v = validateEntry(config, body);
      if (v.error) return res.status(400).json({ error: v.error });
      if (!body.replace && !body.delete) {
        const cur = await readSubject(v.cls, v.sec, v.sub, config);
        const old = cur.entries[v.roll];
        if (old) return res.json({ duplicate: true, old });
      }
      const r = await writeEntry(config, body);
      if (r.error) return res.status(400).json({ error: r.error });
      await updateIndex(config, idx => applyToIndex(idx, r.v.cls, r.v.sec, r.v.sub, r.v.roll, r.obj));
      return res.json({ ok: true });
    }

    if (action === 'batch') { // many roll entries in one request (background queue)
      if (!isTeacher && !isAdmin) return res.status(401).json({ error: 'Wrong link code.' });
      const items = Array.isArray(body.items) ? body.items.slice(0, 200) : [];
      const saved = [], failed = [], values = {}, written = [];
      for (const item of items) {
        const v = validateEntry(config, item);
        if (v.error) { failed.push({ id: item.id, error: v.error }); continue; }
        const at = Number(item.at) || Date.now();
        const obj = item.delete ? { deleted: true, at } : { m: v.marks, by: clean(item.teacher, 40), at };
        values[entryKey(v.cls, v.sec, v.sub, v.roll)] = obj;
        saved.push(item.id); written.push({ v, obj });
      }
      if (written.length) {
        // Index bhi usi ek atomic write mein jata hai: entries aur index
        // kabhi alag alag state mein nahi rehte.
        const idx = await getIndex(config, true, true);
        written.forEach(r => applyToIndex(idx, r.v.cls, r.v.sec, r.v.sub, r.v.roll, r.obj));
        idx.config = publicConfig(config); idx.updatedAt = Date.now();
        values[INDEX_KEY] = idx;
        try {
          await storeSetMany(values);
        } catch (e) {
          // Kuch bhi save nahi hua: saari entries failed batao taake phone
          // queue dobara try kare, aadhi state kabhi na bane.
          console.error('marks batch store failed:', String(e.message || e).slice(0, 120));
          return res.json({ ok: true, saved: [], failed: items.map(i => ({ id: i.id, error: 'Storage abhi available nahi hai. Kuch der baad try karein.' })) });
        }
      }
      if (failed.length) console.error('marks batch validation failed:', failed.length, failed[0].error);
      return res.json({ ok: true, saved, failed });
    }

    if (action === 'results') { // admin: all subjects of one class/section + names
      if (!isAdmin) return res.status(401).json({ error: 'Wrong PIN' });
      const cls = keyPart(q.class), sec = keyPart(q.section);
      const subjects = (config.classes[cls] || {}).subjects || [];
      const idx = q.rebuild ? await buildIndex(config) : await getIndex(config, true, true);
      const c = idx.data[cls + '_' + sec] || { names: {}, subjects: {} };
      const out = {};
      subjects.forEach(sub => { out[sub] = { entries: c.subjects[sub] || {} }; });
      const { adminHash, ...pub } = config;
      return res.json({ config: pub, subjects: out, names: c.names || {} });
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
        await updateIndex(config, idx => { indexClass(idx, keyPart(body.class), keyPart(body.section)).names = body.names || {}; });
        return res.json({ ok: true });
      } else if (op === 'setPin') {
        if (!/^\d{4,12}$/.test(String(body.newPin || ''))) return res.status(400).json({ error: 'PIN must be 4 to 12 numbers' });
        config.adminHash = hash(body.newPin);
      } else if (op === 'clearSubject') {
        const ck = keyPart(body.class) + '_' + keyPart(body.section) + '_' + keyPart(body.subject);
        await Promise.all([storeSet('e/' + ck, { entries: {} }), storeDeletePrefix('e2/' + ck + '/')]);
        await updateIndex(config, idx => { const c = indexClass(idx, keyPart(body.class), keyPart(body.section)); delete c.subjects[keyPart(body.subject)]; });
        return res.json({ ok: true });
      } else return res.status(400).json({ error: 'Unknown admin action' });
      await storeSet('config', config); setConfigCache(config);
      const existingIdx = await getIndex(config, false, true);
      if (existingIdx) { existingIdx.config = publicConfig(config); existingIdx.updatedAt = Date.now(); await storeSet(INDEX_KEY, existingIdx); }
      const { adminHash, ...pub } = config;
      return res.json({ ok: true, config: pub });
    }

    return res.status(400).json({ error: 'Unknown action' });
  } catch (e) {
    if (e && e.code === 'STORE_DOWN') return res.status(503).json({ error: e.message });
    return res.status(500).json({ error: 'Server error: ' + String(e.message || e).slice(0, 160) });
  }
};
