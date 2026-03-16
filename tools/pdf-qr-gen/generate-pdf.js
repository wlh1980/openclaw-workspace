const fs = require('fs');
const path = require('path');
const PDFDocument = require('pdfkit');

const [, , inputFile, outputFile] = process.argv;
if (!inputFile || !outputFile) {
  console.error('Usage: node generate-pdf.js <input.txt> <output.pdf>');
  process.exit(1);
}

const fontPath = path.join(__dirname, 'fonts', 'NotoSansCJKsc-Regular.otf');
const text = fs.readFileSync(inputFile, 'utf8');
const doc = new PDFDocument({ margin: 50, size: 'A4' });
doc.pipe(fs.createWriteStream(outputFile));
if (fs.existsSync(fontPath)) doc.font(fontPath);
doc.fontSize(12).text(text, { align: 'left', lineGap: 4 });
doc.end();
