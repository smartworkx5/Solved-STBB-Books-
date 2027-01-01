// GBHS Sabu Rahu — Mid Term student result API (read-only).
// Student sirf seat number deta hai; server usi marks data se (jo teachers
// marks-entry page par enter karte hain) sirf usi student ka result deta hai.
// Koi write nahi hota, teachers wala page/data is se bilkul nahi badalta.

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
  totals: {},
  classSize: {}
};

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
function serverReq(method, path, bodyObj) {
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
  return arr.length <= (limit || 120);
}

function normalizeConfig(c) {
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

function overlayRolls(entries, rolls) {
  for (const [key, val] of Object.entries(rolls)) {
    const roll = key.split('/').pop();
    if (!val) continue;
    if (val.deleted) { if (!entries[roll] || (val.at || 0) >= (entries[roll].at || 0)) delete entries[roll]; }
    else if (!entries[roll] || (val.at || 0) >= (entries[roll].at || 0)) entries[roll] = { m: val.m, by: val.by || '', at: val.at || 0 };
  }
  return entries;
}

function grade(p) { return p >= 80 ? 'A+' : p >= 70 ? 'A' : p >= 60 ? 'B' : p >= 50 ? 'C' : p >= 40 ? 'D' : p >= 33 ? 'E' : 'F'; }

// Index data se ek student ka result (teachers wale Results jaisa hisaab).
function computeStudent(config, cls, sec, classData, seat) {
  const subs = (config.classes[cls] || {}).subjects || [];
  const entriesOf = s => (classData.subjects && classData.subjects[s]) || {};
  const rolls = new Set();
  subs.forEach(s => Object.keys(entriesOf(s)).forEach(roll => rolls.add(String(roll).replace(/^0+(?=\d)/, ''))));
  if (!rolls.has(seat)) return null;
  const rows = [...rolls].map(roll => {
    let obt = 0, tot = 0;
    const cells = {};
    subs.forEach(s => {
      const t = Number(config.totals[cls + '|' + s] || 100);
      const e = entriesOf(s)[roll];
      tot += t;
      if (!e) cells[s] = null;
      else if (e.m === 'A') cells[s] = 'A';
      else { cells[s] = +e.m; obt += +e.m; }
    });
    return { roll, cells, obt, tot };
  });
  const sorted = [...rows].sort((a, b) => b.obt - a.obt);
  let pos = 0, prev = null;
  sorted.forEach((row, i) => { if (row.obt !== prev) { pos = i + 1; prev = row.obt; } row.pos = pos; });
  const me = rows.find(row => row.roll === seat);
  const pct = me.tot ? me.obt / me.tot * 100 : 0;
  return {
    school: config.school || DEFAULT_CONFIG.school,
    exam: config.exam || DEFAULT_CONFIG.exam,
    name: (classData.names || {})[seat] || '',
    class: cls,
    section: sec,
    seat,
    subjects: subs.map(s => ({
      subject: s,
      obtained: me.cells[s],
      total: Number(config.totals[cls + '|' + s] || 100)
    })),
    totalObtained: me.obt,
    totalMarks: me.tot,
    percentage: Math.round(pct * 10) / 10,
    grade: grade(pct),
    position: me.pos,
    classStudents: rows.length
  };
}

let idxCache = null, idxCacheAt = 0;
async function loadIndex() {
  if (idxCache && Date.now() - idxCacheAt < 20000) return idxCache;
  let idx = await storeGet(INDEX_KEY, false);
  if (!idx || !idx.data) {
    // Index abhi nahi bana: ek dafa purana data scan karke index banao.
    // Us ke baad har search sirf index parhega (quota safe).
    const config = await getConfig();
    idx = await buildIndex(config);
  }
  idxCache = idx; idxCacheAt = Date.now();
  return idx;
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex, nofollow, noarchive');
  const ip = (req.headers['x-forwarded-for'] || 'x').split(',')[0].trim();
  if (!rateOk(ip)) return res.status(429).json({ error: 'Too many requests. Wait one minute.' });
  if (!hasServer && !hasKV && !hasBlob) return res.status(503).json({ error: 'Result abhi available nahi hai. Kuch der baad try karein.' });

  const q = req.query || {};
  // Seat number koi bhi positive number ho sakta hai, koi upper limit
  // nahi (Tasleem order 2027-01-01). Sirf khaali, ghair-adad ya zero
  // reject hota hai.
  const seatRaw = String(q.seat == null ? '' : q.seat).trim();
  const seat = /^\d+$/.test(seatRaw) ? seatRaw.replace(/^0+(?=\d)/, '') : '';
  if (!seat || seat === '0') return res.status(400).json({ error: 'Seat number sahi likhein.' });
  const wantClass = keyPart(q.class), wantSection = keyPart(q.section);

  try {
    const idx = await loadIndex();
    const config = normalizeConfig((idx.config && idx.config.classes) ? idx.config : await getConfig());
    const found = [];
    for (const [key, classData] of Object.entries(idx.data || {})) {
      const i = key.indexOf('_');
      if (i < 0) continue;
      const cls = key.slice(0, i), sec = key.slice(i + 1);
      if (!config.classes[cls]) continue;
      if (wantClass && (cls !== wantClass || (wantSection && sec !== wantSection))) continue;
      const student = computeStudent(config, cls, sec, classData, seat);
      if (student) found.push(student);
    }
    if (!found.length) {
      return res.status(404).json({ error: 'Is seat number ka result nahi mila. Seat number dobara check karein.' });
    }
    if (found.length > 1) {
      return res.json({
        needClass: true,
        seat,
        options: found.map(f => ({ class: f.class, section: f.section }))
      });
    }
    return res.json({ student: found[0] });
  } catch (e) {
    if (e && e.code === 'STORE_DOWN') return res.status(503).json({ error: e.message });
    return res.status(500).json({ error: 'Server error. Kuch der baad dobara try karein.' });
  }
};
