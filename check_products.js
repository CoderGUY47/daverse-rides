const fs = require('fs');
const content = fs.readFileSync('./js/products.js', 'utf8');
const count = (content.match(/^\s+id:/mg) || []).length;
console.log('Product count:', count);
const lines = content.split('\n');
const imagelines = lines.filter(l => l.trim().startsWith('image:'));
console.log('Image entries:', imagelines.length);

// Check for export
const hasExport = content.includes('export default products');
console.log('Has export default:', hasExport);

// Analyse the script to find why products might be undefined
// Look at very first and last 10 lines
console.log('\nFirst 5 lines:');
console.log(lines.slice(0,5).join('\n'));
console.log('\nLast 5 lines:');
console.log(lines.slice(-5).join('\n'));
