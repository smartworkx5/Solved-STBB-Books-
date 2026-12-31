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

// ---------- storage (same store as api/marks.js, read-only here) ----------
const KV_URL = process.env.KV_REST_API_URL, KV_TOKEN = process.env.KV_REST_API_TOKEN;
const BLOB_TOKEN = process.env.BLOB_READ_WRITE_TOKEN;
const hasKV = !!(KV_URL && KV_TOKEN), hasBlob = !!BLOB_TOKEN;

async function kvCmd(cmd) {
  const r = await fetch(KV_URL, { method: 'POST', headers: { Authorization: 'Bearer ' + KV_TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify(cmd) });
  if (!r.ok) throw new Error('kv ' + r.status);
  const j = await r.json(); return j.result;
}
async function blobListAll(prefix) {
  const out = [];
  let cursor = null;
  do {
    const url = 'https://blob.vercel-storage.com/?prefix=' + encodeURIComponent(prefix) + '&limit=1000' +
      (cursor ? '&cursor=' + encodeURIComponent(cursor) : '');
    const r = await fetch(url, { headers: { Authorization: 'Bearer ' + BLOB_TOKEN } });
    if (!r.ok) throw new Error('blob list ' + r.status);
    const j = await r.json();
    out.push(...(j.blobs || []));
    cursor = j.hasMore ? j.cursor : null;
  } while (cursor);
  return out;
}
async function fetchJson(url) {
  try {
    const r = await fetch(url + '?t=' + Date.now() + Math.random(), { cache: 'no-store' });
    return r.ok ? await r.json() : null;
  } catch (e) { return null; }
}
async function storeGet(key) {
  if (hasKV) { const v = await kvCmd(['GET', 'gbhs:' + key]); return v ? JSON.parse(v) : null; }
  const blobs = await blobListAll('gbhs-marks/' + key + '.json');
  const b = blobs.find(x => x.pathname === 'gbhs-marks/' + key + '.json');
  return b ? fetchJson(b.url) : null;
}
async function storeGetPrefix(prefix) {
  const out = {};
  if (hasKV) {
    const ks = (await kvCmd(['KEYS', 'gbhs:' + prefix + '*'])) || [];
    await Promise.all(ks.map(async k => {
      const v = await kvCmd(['GET', k]);
      if (v) out[k.slice(5)] = JSON.parse(v);
    }));
    return out;
  }
  const blobs = await blobListAll('gbhs-marks/' + prefix);
  await Promise.all(blobs.map(async b => {
    const key = b.pathname.replace('gbhs-marks/', '').replace(/\.json$/, '');
    const v = await fetchJson(b.url);
    if (v) out[key] = v;
  }));
  return out;
}
async function storeKeys(prefix) {
  if (hasKV) {
    const ks = (await kvCmd(['KEYS', 'gbhs:' + prefix + '*'])) || [];
    return ks.map(k => k.slice(5));
  }
  const blobs = await blobListAll('gbhs-marks/' + prefix);
  return blobs.map(b => b.pathname.replace('gbhs-marks/', '').replace(/\.json$/, ''));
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
  const c = await storeGet('config');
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

// Ek class/section ka pura data (teachers wale Results jaisa hi hisaab).
async function loadClass(config, cls, sec) {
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
    const parts = key.split('/');
    const sub = parts[1].slice((cls + '_' + sec + '_').length);
    if (!out[sub]) continue;
    (bySubject[sub] = bySubject[sub] || {})[key] = val;
  }
  for (const sub of subjects) if (bySubject[sub]) overlayRolls(out[sub].entries, bySubject[sub]);
  return { subjects: out, names: names || {} };
}

function grade(p) { return p >= 80 ? 'A+' : p >= 70 ? 'A' : p >= 60 ? 'B' : p >= 50 ? 'C' : p >= 40 ? 'D' : p >= 33 ? 'E' : 'F'; }

function computeStudent(config, cls, sec, data, seat) {
  const subs = Object.keys(data.subjects);
  const rolls = new Set();
  subs.forEach(s => Object.keys(data.subjects[s].entries || {}).forEach(r => rolls.add(+r)));
  if (!rolls.has(seat)) return null;
  const rows = [...rolls].map(roll => {
    let obt = 0, tot = 0;
    const cells = {};
    subs.forEach(s => {
      const t = Number(config.totals[cls + '|' + s] || 100);
      const e = (data.subjects[s].entries || {})[roll];
      tot += t;
      if (!e) cells[s] = null;
      else if (e.m === 'A') cells[s] = 'A';
      else { cells[s] = +e.m; obt += +e.m; }
    });
    return { roll, cells, obt, tot };
  });
  const sorted = [...rows].sort((a, b) => b.obt - a.obt);
  let pos = 0, prev = null;
  sorted.forEach((r, i) => { if (r.obt !== prev) { pos = i + 1; prev = r.obt; } r.pos = pos; });
  const me = rows.find(r => r.roll === seat);
  const pct = me.tot ? me.obt / me.tot * 100 : 0;
  return {
    school: config.school || DEFAULT_CONFIG.school,
    exam: config.exam || DEFAULT_CONFIG.exam,
    name: (data.names || {})[seat] || '',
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

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex, nofollow, noarchive');
  const ip = (req.headers['x-forwarded-for'] || 'x').split(',')[0].trim();
  if (!rateOk(ip)) return res.status(429).json({ error: 'Too many requests. Wait one minute.' });
  if (!hasKV && !hasBlob) return res.status(503).json({ error: 'Result abhi available nahi hai. Kuch der baad try karein.' });

  const q = req.query || {};
  const seat = parseInt(q.seat, 10);
  if (!seat || seat < 1 || seat > 99999) return res.status(400).json({ error: 'Seat number sahi likhein.' });
  const wantClass = keyPart(q.class), wantSection = keyPart(q.section);

  try {
    const config = await getConfig();

    // Seat number kin class/section mein hai — pehle sirf keys dekho.
    const candidates = new Map(); // "cls|sec" -> {cls, sec}
    const addCandidate = (cls, sec) => {
      if (config.classes[cls]) candidates.set(cls + '|' + sec, { cls, sec });
    };
    const e2keys = await storeKeys('e2/');
    for (const key of e2keys) {
      const parts = key.split('/'); // e2, cls_sec_subject, roll
      if (parts.length !== 3 || +parts[2] !== seat) continue;
      const i1 = parts[1].indexOf('_'), i2 = parts[1].indexOf('_', i1 + 1);
      if (i1 < 0 || i2 < 0) continue;
      addCandidate(parts[1].slice(0, i1), parts[1].slice(i1 + 1, i2));
    }
    // Purana legacy data (e/...) bhi check karo.
    const legacy = await storeGetPrefix('e/');
    for (const [key, val] of Object.entries(legacy)) {
      if (!val || !val.entries || !val.entries[seat]) continue;
      const rest = key.slice(2); // cls_sec_subject
      const i1 = rest.indexOf('_'), i2 = rest.indexOf('_', i1 + 1);
      if (i1 < 0 || i2 < 0) continue;
      addCandidate(rest.slice(0, i1), rest.slice(i1 + 1, i2));
    }

    let list = [...candidates.values()];
    if (wantClass) list = list.filter(c => c.cls === wantClass && (!wantSection || c.sec === wantSection));

    // Har candidate ka asal data check karo (deleted entry wala match na gina jaye).
    const found = [];
    for (const c of list) {
      const data = await loadClass(config, c.cls, c.sec);
      const student = computeStudent(config, c.cls, c.sec, data, seat);
      if (student) found.push(student);
    }

    if (!found.length) {
      return res.status(404).json({ error: 'Is seat number ka result nahi mila. Seat number dobara check karein.' });
    }
    if (found.length > 1) {
      // Seat number ek se zyada class mein hai — student apni class chune.
      return res.json({
        needClass: true,
        seat,
        options: found.map(f => ({ class: f.class, section: f.section }))
      });
    }
    return res.json({ student: found[0] });
  } catch (e) {
    return res.status(500).json({ error: 'Server error. Kuch der baad dobara try karein.' });
  }
};
