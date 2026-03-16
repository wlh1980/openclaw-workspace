const JimpMod = require('jimp');
const Jimp = JimpMod.Jimp || JimpMod;

const [, , inputFile, outputFile, widthArg] = process.argv;
if (!inputFile || !outputFile || !widthArg) {
  console.error('Usage: node image-resize.js <input> <output> <width>');
  process.exit(1);
}
(async () => {
  const image = await Jimp.read(inputFile);
  const width = parseInt(widthArg, 10);
  image.resize({ w: width });
  await image.write(outputFile);
})();
