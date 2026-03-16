const fs = require('fs');
const ExcelJS = require('exceljs');

const [, , inputJson, outputFile] = process.argv;
if (!inputJson || !outputFile) {
  console.error('Usage: node generate-xlsx.js <input.json> <output.xlsx>');
  process.exit(1);
}
const rows = JSON.parse(fs.readFileSync(inputJson, 'utf8'));
const workbook = new ExcelJS.Workbook();
const ws = workbook.addWorksheet('Sheet1');
if (Array.isArray(rows) && rows.length > 0 && typeof rows[0] === 'object') {
  ws.columns = Object.keys(rows[0]).map(k => ({ header: k, key: k, width: 24 }));
  rows.forEach(r => ws.addRow(r));
}
workbook.xlsx.writeFile(outputFile);
