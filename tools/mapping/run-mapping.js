const fs = require('fs');
const path = require('path');
const ExcelJS = require('/root/.openclaw/workspace/tools/pdf-qr-gen/node_modules/exceljs');

const cfg = JSON.parse(fs.readFileSync('/root/.openclaw/workspace/tools/mapping/config.json', 'utf8'));

function norm(s) {
  return String(s || '')
    .toLowerCase()
    .replace(/@.*/g, ' ')
    .replace(/\b(pte|ltd|private|limited|co|company|pte ltd|f&b|f and b)\b/g, ' ')
    .replace(/[@&]/g, ' and ')
    .replace(/[^a-z0-9\u4e00-\u9fff]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

function tokenSet(s) {
  return new Set(norm(s).split(' ').filter(Boolean));
}

function jaccard(a, b) {
  const A = tokenSet(a), B = tokenSet(b);
  if (!A.size || !B.size) return 0;
  let inter = 0;
  for (const t of A) if (B.has(t)) inter++;
  const union = new Set([...A, ...B]).size;
  return union ? inter / union : 0;
}

function baseName(outlet) {
  const s = String(outlet || '');
  return s.includes('@') ? s.split('@')[0].trim() : s.trim();
}

function parseCsv(csvPath) {
  const txt = fs.readFileSync(csvPath, 'utf8');
  const lines = txt.split(/\r?\n/).filter((l) => l.trim());
  const parseLine = (line) => {
    const out = [];
    let cur = '';
    let q = false;
    for (let i = 0; i < line.length; i++) {
      const ch = line[i];
      if (ch === '"') {
        if (q && line[i + 1] === '"') {
          cur += '"';
          i++;
        } else q = !q;
      } else if (ch === ',' && !q) {
        out.push(cur);
        cur = '';
      } else cur += ch;
    }
    out.push(cur);
    return out;
  };

  const headers = parseLine(lines[0]);
  return lines.slice(1).map((line) => {
    const vals = parseLine(line);
    const obj = {};
    headers.forEach((h, i) => (obj[h] = vals[i] || ''));
    return obj;
  });
}

async function main() {
  const wb = new ExcelJS.Workbook();
  await wb.xlsx.readFile(cfg.inputs.larkWorkbook);
  const ws = wb.getWorksheet(cfg.inputs.larkSheet);
  if (!ws) throw new Error(`Sheet not found: ${cfg.inputs.larkSheet}`);

  const h = {};
  ws.getRow(1).eachCell((cell, idx) => (h[(cell.text || '').trim()] = idx));
  const get = (row, name) => {
    const idx = h[name];
    return idx ? (row.getCell(idx).text || '').trim() : '';
  };

  const companies = parseCsv(cfg.inputs.hubspotCompaniesCsv)
    .map((r) => ({
      name: r['Company name'] || '',
      key: norm(r['Company name'] || ''),
      owner: r['Company owner'] || '',
      id: r['Record ID'] || ''
    }))
    .filter((x) => x.key);

  const deals = parseCsv(cfg.inputs.hubspotDealsCsv)
    .map((r) => ({
      name: r['Deal Name'] || '',
      key: norm(r['Deal Name'] || ''),
      owner: r['Deal owner'] || '',
      stage: r['Deal Stage'] || '',
      amount: r['Amount'] || '',
      id: r['Record ID'] || ''
    }))
    .filter((x) => x.key);

  const out = [];
  for (let r = 2; r <= ws.rowCount; r++) {
    const row = ws.getRow(r);
    const outlet = get(row, '门店名称');
    if (!outlet) continue;

    const company = get(row, 'Company Name');
    const salesperson = get(row, 'Salesperson');
    const expiry = get(row, 'Expiry Date');

    const key = norm(company || baseName(outlet));
    const outletKey = norm(outlet);

    const scoredCompanies = companies
      .map((c) => ({ ...c, score: Math.max(jaccard(c.name, company || outlet), jaccard(c.name, baseName(outlet))) }))
      .filter((c) => key && (c.key === key || c.key.includes(key) || key.includes(c.key) || c.score >= 0.55))
      .sort((a, b) => b.score - a.score);
    const candsCompany = scoredCompanies.slice(0, cfg.rules.maxMatchesPreview || 3);

    const scoredDeals = deals
      .map((d) => ({ ...d, score: Math.max(jaccard(d.name, outlet), jaccard(d.name, company || ''), jaccard(d.name, baseName(outlet))) }))
      .filter((d) => (outletKey && d.key.includes(outletKey)) || (key && d.key.includes(key)) || d.score >= 0.5)
      .sort((a, b) => b.score - a.score);
    const candsDeal = scoredDeals.slice(0, cfg.rules.maxMatchesPreview || 3);

    const remarks = [];
    if (!company) remarks.push('Lark缺Company Name');
    if (cfg.rules.requireExpiryDate && !expiry) remarks.push('缺Expiry Date');
    if (!salesperson) remarks.push('缺Salesperson');
    if (candsCompany.length === 0) remarks.push('HubSpot无Company匹配');
    if (candsDeal.length === 0) remarks.push('HubSpot无Deal匹配');
    const topCompanyScore = candsCompany[0]?.score || 0;
    const secondCompanyScore = candsCompany[1]?.score || 0;
    const topDealScore = candsDeal[0]?.score || 0;
    if (candsCompany.length > 1 && Math.abs(topCompanyScore - secondCompanyScore) < 0.12) remarks.push('Company多重匹配');
    if (topCompanyScore < 0.5 && candsCompany.length > 0) remarks.push('Company匹配置信度低');
    if (topDealScore < 0.45 && candsDeal.length > 0) remarks.push('Deal匹配置信度低');

    let status = 'MATCH';
    if (remarks.length === 0 && topCompanyScore >= 0.6) status = 'MATCH';
    else if (remarks.includes('Company多重匹配') || remarks.length >= 3) status = 'MISMATCH';
    else status = 'PARTIAL';

    out.push({
      'Company Name (Lark Master)': company,
      'Outlet Name (Lark Master)': outlet,
      Salesperson: salesperson,
      'Expiry Date': expiry,
      'HubSpot Company Match': candsCompany.map((x) => x.name).join(' | '),
      'HubSpot Deal Match': candsDeal.map((x) => x.name).join(' | '),
      'Company Match Score': Number(topCompanyScore.toFixed(2)),
      'Deal Match Score': Number(topDealScore.toFixed(2)),
      'Match Status': status,
      Highlight: status === 'MATCH' ? 'OK' : (cfg.rules.highlightEmoji || '⚠️ CHECK'),
      异常Remarks: remarks.join('；') || '正常'
    });
  }

  const summary = out.reduce((acc, r) => {
    acc.total++;
    acc[r['Match Status']] = (acc[r['Match Status']] || 0) + 1;
    return acc;
  }, { total: 0, MATCH: 0, PARTIAL: 0, MISMATCH: 0 });

  for (const p of [cfg.outputs.json, cfg.outputs.xlsx, cfg.outputs.summary]) {
    fs.mkdirSync(path.dirname(p), { recursive: true });
  }

  fs.writeFileSync(cfg.outputs.json, JSON.stringify(out, null, 2), 'utf8');
  fs.writeFileSync(cfg.outputs.summary, JSON.stringify(summary, null, 2), 'utf8');

  const owb = new ExcelJS.Workbook();
  const ows = owb.addWorksheet('Mapping');
  if (out.length > 0) {
    const cols = Object.keys(out[0]);
    ows.columns = cols.map((k) => ({ header: k, key: k, width: Math.min(50, Math.max(14, k.length + 2)) }));
    out.forEach((row) => ows.addRow(row));
  }
  const sws = owb.addWorksheet('Summary');
  sws.addRow(['Metric', 'Value']);
  Object.entries(summary).forEach(([k, v]) => sws.addRow([k, v]));

  await owb.xlsx.writeFile(cfg.outputs.xlsx);
  console.log('DONE', summary);
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
