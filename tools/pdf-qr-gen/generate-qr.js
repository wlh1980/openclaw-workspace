const fs = require('fs');
const QRCode = require('qrcode');

const [, , text, outputFile] = process.argv;
if (!text || !outputFile) {
  console.error('Usage: node generate-qr.js <text> <output.png>');
  process.exit(1);
}

QRCode.toFile(outputFile, text, {
  type: 'png',
  errorCorrectionLevel: 'M',
  margin: 2,
  width: 512,
}, (err) => {
  if (err) throw err;
  console.log(outputFile);
});
