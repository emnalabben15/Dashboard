// ════════════════════════════════════════════════════════════════════
// FIGEAC AERO TUNISIE — OneDrive / SharePoint / Google Drive Sync Server
// Supports SharePoint direct download — no Azure/Graph API required
// ════════════════════════════════════════════════════════════════════

const express = require('express');
const axios   = require('axios');
const path    = require('path');
const fs      = require('fs');
const cors    = require('cors');
const { URL } = require('url');
let forecaster = null;
try { forecaster = require('./forecaster'); } catch (_) {
  // Server-side Holt-Winters module is optional — the dashboard runs
  // its own in-browser forecaster from public/dashboard.html.
}

// Load .env if present
try {
  require('dotenv').config();
} catch (_) {}

const app  = express();
const PORT = process.env.PORT || 3001;

// ══════════════════════════════════════════════════════════════════
// ▶  CONFIGURATION — THE ONLY THING YOU NEED TO CHANGE
// ══════════════════════════════════════════════════════════════════
const CONFIG = {

  // ─────────────────────────────────────────────────────────────
  // OPTION: Google Drive 
  // ─────────────────────────────────────────────────────────────
  googleDriveLink: process.env.GOOGLE_DRIVE_LINK || 'https://docs.google.com/spreadsheets/d/1qsOU0wzwQTP_AW5pBSFkp3SSyjErDrck5xMs_jeCCXg/edit?usp=sharing',
  
  refreshInterval: parseInt(process.env.REFRESH_INTERVAL, 10) || 10 * 60 * 1000,
};

// ══════════════════════════════════════════════════════════════════
// SOURCE DETECTION — automatically picks Google Drive or OneDrive
// ══════════════════════════════════════════════════════════════════
function detectSource() {
  const gdLink = CONFIG.googleDriveLink;
  const odLink = CONFIG.onedriveSharLink;

  // OneDrive / SharePoint takes priority when configured
  if (odLink && odLink !== 'PASTE_YOUR_SHARE_LINK_HERE' && odLink !== '') {
    return { type: 'onedrive', link: odLink };
  }
  if (gdLink && gdLink !== 'PASTE_YOUR_GOOGLE_DRIVE_LINK_HERE' && gdLink !== '') {
    return { type: 'googledrive', link: gdLink };
  }
  return { type: 'none', link: null };
}

function buildGoogleDriveDirectUrl(shareLink) {
  // Already a direct download / export link
  if (shareLink.includes('export=download') || shareLink.includes('/export?format=')) return shareLink;

  const sheetsMatch = shareLink.match(/\/spreadsheets\/d\/([a-zA-Z0-9_-]+)/);
  if (sheetsMatch && sheetsMatch[1]) {
    const url = `https://docs.google.com/spreadsheets/d/${sheetsMatch[1]}/export?format=xlsx`;
    console.log('   📊 Detected Google Sheets — using export endpoint');
    return url;
  }

  // ── Regular Google Drive FILE URL ──────────────────────────────────
  const patterns = [
    /\/file\/d\/([a-zA-Z0-9_-]+)/,
    /id=([a-zA-Z0-9_-]+)/,
    /\/d\/([a-zA-Z0-9_-]+)/,
  ];

  for (const pattern of patterns) {
    const match = shareLink.match(pattern);
    if (match && match[1]) {
      return `https://drive.google.com/uc?export=download&id=${match[1]}&confirm=t`;
    }
  }

  // Fallback — couldn't parse, return as-is
  console.warn('⚠️  Could not extract Google Drive file ID from link:', shareLink);
  return shareLink;
}

// ══════════════════════════════════════════════════════════════════
// ONEDRIVE: Convert share link → direct download URL
// ══════════════════════════════════════════════════════════════════
function buildOneDriveDirectUrl(shareLink) {
  // Already a direct download link — return as-is
  if (shareLink.includes('download=1') || shareLink.includes('/content')) {
    return shareLink;
  }

  // ── SharePoint Doc.aspx browser/editor URL ─────────────────────────────
  if (shareLink.includes('sharepoint.com') && shareLink.includes('Doc.aspx')) {
    try {
      const url = new URL(shareLink);
      const sourcedoc = url.searchParams.get('sourcedoc');
      if (sourcedoc) {
        const base = url.origin + url.pathname;
        const downloadUrl = base + '?sourcedoc=' + encodeURIComponent(sourcedoc) + '&action=default';
        console.log('   📁 SharePoint Doc.aspx detected — using action=default download');
        return downloadUrl;
      }
    } catch (_) {}
  }

  // ── SharePoint share link (:x:/r/) ─────────────────────────────────────
  if (shareLink.includes('sharepoint.com') && shareLink.includes(':x:/')) {
    console.log('   📁 SharePoint share link detected — appending download=1');
    return shareLink.includes('?') ? shareLink + '&download=1' : shareLink + '?download=1';
  }

  // ── Short OneDrive links (1drv.ms / onedrive.live.com) ─────────────────
  if (shareLink.includes('1drv.ms') || shareLink.includes('onedrive.live.com')) {
    const encoded = Buffer.from(shareLink).toString('base64')
      .replace(/=+$/, '')
      .replace(/\+/g, '-')
      .replace(/\//g, '_');
    return `https://api.onedrive.com/v1.0/shares/u!${encoded}/root/content`;
  }

  // Generic fallback
  return shareLink.includes('?') ? shareLink + '&download=1' : shareLink + '?download=1';
}

// ══════════════════════════════════════════════════════════════════
// STORAGE
// ══════════════════════════════════════════════════════════════════
let cachedExcelFile     = null;
let lastFetchTime       = null;
let lastFetchStatus     = 'pending';
let fetchAttempts       = 0;
let consecutiveFailures = 0;
let activeSource        = 'none';

// ══════════════════════════════════════════════════════════════════
// FETCH EXCEL (Google Drive or OneDrive)
// ══════════════════════════════════════════════════════════════════
async function fetchExcelFile() {
  fetchAttempts++;

  const source = detectSource();

  if (source.type === 'none') {
    console.error('\n❌ ERROR: No file source configured.');
    console.error('   Open server.js → CONFIG section → paste your Google Drive link.\n');
    lastFetchStatus = 'not_configured';
    return false;
  }

  activeSource = source.type;

  const downloadUrl = source.type === 'googledrive'
    ? buildGoogleDriveDirectUrl(source.link)
    : buildOneDriveDirectUrl(source.link);

  const sourceLabel = source.type === 'googledrive' ? '☁️  Google Drive' : '📁 OneDrive';
  console.log(`\n📥 [Attempt ${fetchAttempts}] Fetching Excel from ${sourceLabel}...`);
  console.log(`   URL: ${downloadUrl.substring(0, 80)}...`);

  try {
    const response = await axios.get(downloadUrl, {
      responseType: 'arraybuffer',
      timeout: 30000,
      maxContentLength: 50 * 1024 * 1024,
      headers: {
        'User-Agent': 'Mozilla/5.0 (compatible; FigeacDashboard/3.0)',
      },
      maxRedirects: 10,
    });

    // Google Drive sometimes returns an HTML "virus scan" warning page for large files.
    // Detect it and retry with confirm token.
    const contentType = response.headers['content-type'] || '';
    if (contentType.includes('text/html')) {
      const html = Buffer.from(response.data).toString('utf-8');
      const confirmMatch = html.match(/confirm=([0-9A-Za-z_-]+)/);
      if (confirmMatch) {
        console.log('   ↪ Google Drive virus-scan page detected, retrying with confirm token...');
        const fileIdMatch = downloadUrl.match(/id=([a-zA-Z0-9_-]+)/);
        if (fileIdMatch) {
          const retryUrl = `https://drive.google.com/uc?export=download&id=${fileIdMatch[1]}&confirm=${confirmMatch[1]}`;
          const retryResponse = await axios.get(retryUrl, {
            responseType: 'arraybuffer',
            timeout: 30000,
            maxRedirects: 10,
            headers: { 'User-Agent': 'Mozilla/5.0 (compatible; FigeacDashboard/3.0)' },
          });
          return processDownloadedBuffer(Buffer.from(retryResponse.data));
        }
      }
      throw new Error('Received HTML instead of Excel file. Check sharing permissions.');
    }

    return processDownloadedBuffer(Buffer.from(response.data));
  } catch (error) {
    consecutiveFailures++;
    lastFetchStatus = 'error';

    console.error('\n❌ FAILED TO FETCH EXCEL:');

    if (error.response) {
      const status = error.response.status;
      console.error(`   HTTP ${status}`);

      if (status === 401 || status === 403) {
        if (source.type === 'googledrive') {
          console.error('\n💡 FIX: The Google Drive file is not publicly shared.');
          console.error('   Go to Google Drive → Right-click file → Share');
          console.error('   → Click "Anyone with the link" → Viewer → Copy link');
        } else {
          console.error('\n💡 FIX: The OneDrive file is not publicly shared.');
          console.error('   Consider switching to Google Drive for a permanent link.');
        }
      } else if (status === 404) {
        console.error('\n💡 FIX: File not found. Check the share link is correct.');
      }
    } else {
      console.error(`   ${error.message}`);
    }

    if (consecutiveFailures >= 3) {
      console.error('\n⚠️  3+ consecutive failures. Check your share link.\n');
    }

    return false;
  }
}

// ══════════════════════════════════════════════════════════════════
// PROCESS DOWNLOADED BUFFER — validate and cache
// ══════════════════════════════════════════════════════════════════
function processDownloadedBuffer(buffer) {
  const magic = buffer.slice(0, 2).toString('hex');
  if (magic !== '504b') {
    lastFetchStatus = 'error';
    consecutiveFailures++;
    throw new Error(
      'Downloaded file is not a valid Excel (.xlsx) file. ' +
      'Make sure the shared file is an .xlsx, not a folder or web page.'
    );
  }

  cachedExcelFile     = buffer;
  lastFetchTime       = new Date();
  lastFetchStatus     = 'success';
  consecutiveFailures = 0;

  const kb = (cachedExcelFile.length / 1024).toFixed(2);
  console.log('✅ Excel fetched successfully');
  console.log(`   Size    : ${kb} KB`);
  console.log(`   Source  : ${activeSource}`);
  console.log(`   Updated : ${lastFetchTime.toLocaleString('fr-FR')}`);
  console.log(`   Next    : ${new Date(Date.now() + CONFIG.refreshInterval).toLocaleString('fr-FR')}\n`);
  return true;
}

// ══════════════════════════════════════════════════════════════════
// AUTO-REFRESH
// ══════════════════════════════════════════════════════════════════
function startAutoRefresh() {
  const mins = CONFIG.refreshInterval / 60000;
  console.log(`🔄 Auto-refresh every ${mins} minute(s)\n`);

  fetchExcelFile();

  setInterval(async () => {
    const now = new Date().toLocaleString('fr-FR');
    console.log(`⏰ [${now}] Scheduled refresh...`);
    await fetchExcelFile();
  }, CONFIG.refreshInterval);
}

// ══════════════════════════════════════════════════════════════════
// MIDDLEWARE
// ══════════════════════════════════════════════════════════════════
app.use(cors());
app.use(express.json({ limit: '2mb' }));
// Disable browser caching so dashboard.html edits are picked up on reload
app.use((req, res, next) => {
  res.set('Cache-Control', 'no-store, no-cache, must-revalidate, private');
  res.set('Pragma', 'no-cache');
  res.set('Expires', '0');
  next();
});
app.use(express.static(path.join(__dirname, 'public'), { etag: false, lastModified: false, maxAge: 0 }));

// ══════════════════════════════════════════════════════════════════
// API ROUTES
// ══════════════════════════════════════════════════════════════════

// GET /api/excel — Serve the cached Excel file
app.get('/api/excel', (req, res) => {
  if (!cachedExcelFile) {
    return res.status(503).json({
      error: 'Excel file not ready',
      message: lastFetchStatus === 'not_configured'
        ? 'Server not configured. Open server.js and set your Google Drive link in CONFIG.'
        : 'Server is still fetching the file. Please wait a few seconds.',
      status: lastFetchStatus,
      attempts: fetchAttempts,
    });
  }

  const kb = (cachedExcelFile.length / 1024).toFixed(2);
  console.log(`📤 Serving Excel to client (${kb} KB)`);

  res.setHeader('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet');
  res.setHeader('Content-Disposition', 'attachment; filename="kpi-data.xlsx"');
  res.setHeader('Cache-Control', 'no-cache, no-store, must-revalidate');
  res.send(cachedExcelFile);
});

// GET /api/status
app.get('/api/status', (req, res) => {
  const source = detectSource();
  res.json({
    server: 'online',
    source: source.type,
    configured: source.type !== 'none',
    file: cachedExcelFile ? 'ready' : 'not_ready',
    lastFetch: lastFetchTime ? lastFetchTime.toISOString() : null,
    lastFetchStatus,
    fileSizeKB: cachedExcelFile ? (cachedExcelFile.length / 1024).toFixed(2) : 0,
    nextRefresh: lastFetchTime
      ? new Date(lastFetchTime.getTime() + CONFIG.refreshInterval).toISOString()
      : null,
    fetchAttempts,
    consecutiveFailures,
    refreshIntervalMin: CONFIG.refreshInterval / 60000,
  });
});

// POST /api/ai — Proxy to Anthropic Messages API for Intelligence page
// Expects JSON: { system: string, user: string }
// Requires env: ANTHROPIC_API_KEY (optionally ANTHROPIC_MODEL, default claude-sonnet-4-5)
app.post('/api/ai', async (req, res) => {
  const apiKey = process.env.ANTHROPIC_API_KEY;
  if (!apiKey) {
    return res.status(503).json({
      error: 'not_configured',
      message: 'ANTHROPIC_API_KEY is not set on the server. Add it to the environment and restart (node server.js).',
    });
  }
  const { system, user } = req.body || {};
  if (!user || typeof user !== 'string') {
    return res.status(400).json({ error: 'bad_request', message: 'Missing "user" string in body.' });
  }
  const model = process.env.ANTHROPIC_MODEL || 'claude-sonnet-4-5';
  try {
    const r = await axios.post(
      'https://api.anthropic.com/v1/messages',
      {
        model,
        max_tokens: 1200,
        system: system || 'You are a concise industrial quality analyst. Respond in French.',
        messages: [{ role: 'user', content: user }],
      },
      {
        headers: {
          'x-api-key': apiKey,
          'anthropic-version': '2023-06-01',
          'content-type': 'application/json',
        },
        timeout: 60000,
      },
    );
    const text = r.data?.content?.map((c) => c.text || '').join('\n').trim() || '';
    res.json({ text, model, usage: r.data?.usage });
  } catch (err) {
    const status = err.response?.status || 500;
    const data = err.response?.data;
    console.error('❌ /api/ai error:', status, data || err.message);
    res.status(status).json({
      error: 'upstream_error',
      status,
      message: data?.error?.message || err.message,
    });
  }
});




// ══════════════════════════════════════════════════════════════════
// KPI MANUAL OVERRIDES — shared across all clients on the LAN
// ══════════════════════════════════════════════════════════════════
// Shape:  { "<month label>": { "<kpi key>": <number>, ... }, ... }
// Example: { "Mai 2026": { "ppm_ext": 850 }, "Juin 2026": { ... } }
const OVERRIDES_FILE = path.join(__dirname, 'overrides.json');
let overridesCache = {};
let overridesUpdatedAt = null;
try {
  if (fs.existsSync(OVERRIDES_FILE)) {
    overridesCache = JSON.parse(fs.readFileSync(OVERRIDES_FILE, 'utf-8'));
    const stat = fs.statSync(OVERRIDES_FILE);
    overridesUpdatedAt = stat.mtime.toISOString();
    console.log(`📝 Loaded ${Object.keys(overridesCache).length} month(s) of overrides from ${OVERRIDES_FILE}`);
  }
} catch (e) {
  console.warn('⚠️  Failed to load overrides.json:', e.message);
  overridesCache = {};
}

function saveOverridesToDisk() {
  try {
    fs.writeFileSync(OVERRIDES_FILE, JSON.stringify(overridesCache, null, 2), 'utf-8');
    overridesUpdatedAt = new Date().toISOString();
  } catch (e) {
    console.error('❌ Failed to write overrides.json:', e.message);
    throw e;
  }
}

// GET /api/overrides — returns the entire store (small JSON, fine to send whole)
app.get('/api/overrides', (req, res) => {
  res.json({
    overrides: overridesCache,
    updatedAt: overridesUpdatedAt,
  });
});

app.post('/api/overrides', (req, res) => {
  const body = req.body || {};
  try {
    if (body.merge && typeof body.merge === 'object') {
      for (const [month, kpis] of Object.entries(body.merge)) {
        if (!month || !kpis || typeof kpis !== 'object') continue;
        if (!overridesCache[month]) overridesCache[month] = {};
        for (const [k, v] of Object.entries(kpis)) {
          if (v === null || v === undefined) delete overridesCache[month][k];
          else overridesCache[month][k] = Number(v);
        }
        // Drop months that ended up empty
        if (!Object.keys(overridesCache[month]).length) delete overridesCache[month];
      }
    } else if (body.month && body.values && typeof body.values === 'object') {
      if (!overridesCache[body.month]) overridesCache[body.month] = {};
      for (const [k, v] of Object.entries(body.values)) {
        if (v === null || v === undefined) delete overridesCache[body.month][k];
        else overridesCache[body.month][k] = Number(v);
      }
      if (!Object.keys(overridesCache[body.month]).length) delete overridesCache[body.month];
    } else if (body.month && body.key !== undefined) {
      // Single-key save: { month, key, value }
      if (!overridesCache[body.month]) overridesCache[body.month] = {};
      if (body.value === null || body.value === undefined) {
        delete overridesCache[body.month][body.key];
        if (!Object.keys(overridesCache[body.month]).length) delete overridesCache[body.month];
      } else {
        overridesCache[body.month][body.key] = Number(body.value);
      }
    } else {
      return res.status(400).json({
        error: 'bad_request',
        message: 'Expected {month, values} or {month, key, value} or {merge}.',
      });
    }
    saveOverridesToDisk();
    res.json({
      ok: true,
      updatedAt: overridesUpdatedAt,
      overrides: overridesCache,
    });
  } catch (e) {
    res.status(500).json({ error: 'save_failed', message: e.message });
  }
});

// DELETE /api/overrides — clear one key, one month, or everything
// Query: ?month=Mai+2026&key=ppm_ext  (one key)
//        ?month=Mai+2026              (whole month)
//        ?all=1                       (everything)
app.delete('/api/overrides', (req, res) => {
  const { month, key, all } = req.query;
  try {
    if (all === '1' || all === 'true') {
      overridesCache = {};
    } else if (month && key) {
      if (overridesCache[month]) {
        delete overridesCache[month][key];
        if (!Object.keys(overridesCache[month]).length) delete overridesCache[month];
      }
    } else if (month) {
      delete overridesCache[month];
    } else {
      return res.status(400).json({ error: 'bad_request', message: 'Specify ?all=1, ?month=..., or ?month=...&key=...' });
    }
    saveOverridesToDisk();
    res.json({ ok: true, updatedAt: overridesUpdatedAt, overrides: overridesCache });
  } catch (e) {
    res.status(500).json({ error: 'delete_failed', message: e.message });
  }
});

// POST /api/refresh — Force immediate re-fetch
app.post('/api/refresh', async (req, res) => {
  console.log('\n🔄 Manual refresh via API...');
  const success = await fetchExcelFile();
  res.json({
    success,
    lastFetch: lastFetchTime ? lastFetchTime.toISOString() : null,
    fileSizeKB: cachedExcelFile ? (cachedExcelFile.length / 1024).toFixed(2) : 0,
    status: lastFetchStatus,
    source: activeSource,
  });
});

// GET /health
app.get('/health', (req, res) => {
  res.json({
    status: 'ok',
    uptime: formatUptime(process.uptime()),
    fileReady: cachedExcelFile !== null,
    source: activeSource,
    lastFetch: lastFetchTime ? lastFetchTime.toISOString() : null,
  });
});

// Root → dashboard
app.get('/', (req, res) => res.redirect('/dashboard.html'));

// ══════════════════════════════════════════════════════════════════
// HELPERS
// ══════════════════════════════════════════════════════════════════
function formatUptime(s) {
  const d = Math.floor(s / 86400);
  const h = Math.floor((s % 86400) / 3600);
  const m = Math.floor((s % 3600) / 60);
  const sec = Math.floor(s % 60);
  return [d && `${d}d`, h && `${h}h`, m && `${m}m`, `${sec}s`].filter(Boolean).join(' ');
}

// ══════════════════════════════════════════════════════════════════
// START
// ══════════════════════════════════════════════════════════════════
app.listen(PORT, '0.0.0.0', () => {
  const os = require('os');
  const nets = os.networkInterfaces();
  const lanIPs = [];
  for (const name of Object.keys(nets)) {
    for (const net of nets[name]) {
      if (net.family === 'IPv4' && !net.internal) lanIPs.push(net.address);
    }
  }
  const lanIP = lanIPs[0] || 'YOUR_PC_IP';

  console.clear();
  console.log('\n╔═══════════════════════════════════════════════════════════╗');
  console.log('║  FIGEAC AERO TUNISIE — KPI Dashboard Sync Server         ║');
  console.log('║  SharePoint Edition — Direct Download, No Azure          ║');
  console.log('╚═══════════════════════════════════════════════════════════╝\n');
  console.log('🧩 Notes        : disabled (manual CEP details in dashboard)');
  console.log(`🚀 Local        : http://localhost:${PORT}`);
  console.log(`🌐 LAN (others) : http://${lanIP}:${PORT}/dashboard.html`);
  if (lanIPs.length > 1) {
    console.log(`   Other IPs    : ${lanIPs.slice(1).map(ip => `http://${ip}:${PORT}`).join(', ')}`);
  }
  console.log(`📊 Dashboard   : http://localhost:${PORT}/dashboard.html`);
  console.log(`📡 Status API  : http://localhost:${PORT}/api/status`);
  console.log(`💚 Health      : http://localhost:${PORT}/health\n`);

  const source = detectSource();
  if (source.type === 'onedrive') {
    console.log('📁 Source      : SharePoint / OneDrive ✅');
    console.log(`🔗 Link        : ${source.link.substring(0, 65)}...\n`);
  } else if (source.type === 'googledrive') {
    console.log('☁️  Source      : Google Drive (permanent link ✅)');
    console.log(`🔗 Link        : ${source.link.substring(0, 55)}...\n`);
  } else {
    console.log('⚠️  Source      : NOT CONFIGURED\n');
    console.log('   ➜  Open server.js → find CONFIG → paste your SharePoint or Google Drive link\n');
  }

  startAutoRefresh();
});

// Graceful shutdown
process.on('SIGINT', () => {
  console.log(`\n\n👋 Shutting down. Uptime: ${formatUptime(process.uptime())}\n`);
  process.exit(0);
});
process.on('uncaughtException', (err) => console.error('\n❌ Uncaught exception:', err.message));
process.on('unhandledRejection', (reason) => console.error('\n❌ Unhandled rejection:', reason));