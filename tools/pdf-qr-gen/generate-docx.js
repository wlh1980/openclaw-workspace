const fs = require('fs');
const { Document, Packer, Paragraph, TextRun } = require('docx');

const [, , inputFile, outputFile] = process.argv;
if (!inputFile || !outputFile) {
  console.error('Usage: node generate-docx.js <input.txt> <output.docx>');
  process.exit(1);
}
const text = fs.readFileSync(inputFile, 'utf8');
const paragraphs = text.split(/\n\n+/).map(p => new Paragraph({ children: [new TextRun(p)] }));
const doc = new Document({ sections: [{ properties: {}, children: paragraphs }] });
Packer.toBuffer(doc).then(buf => fs.writeFileSync(outputFile, buf));
