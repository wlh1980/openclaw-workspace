# PDF/QR/DOC Toolchain

## Purpose
Reusable base-layer document generation environment for OpenClaw agents.

## Supported
- PDF generation (`generate-pdf.js`)
- QR code generation (`generate-qr.js`)
- DOCX generation (`generate-docx.js`)
- XLSX generation (`generate-xlsx.js`)
- Image resize (`image-resize.js`)
- Bilingual font: `fonts/NotoSansCJKsc-Regular.otf`

## Node packages
- pdfkit
- qrcode
- docx
- exceljs
- jimp

## Notes
- This environment is intended to be portable and reusable across other agent workspaces.
- Other agents can call these scripts directly if they have access to this workspace path.
