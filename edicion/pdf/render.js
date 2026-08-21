const { chromium } = require('playwright');
const path = require('path');

async function main(){
  const [,, entrada, salida] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(entrada), { waitUntil: 'networkidle' });
  await page.evaluateHandle('document.fonts.ready');
  await page.pdf({ path: path.resolve(salida), preferCSSPageSize: true, printBackground: true });
  await browser.close();
  console.log('OK', salida);
}
main().catch(e => { console.error(e); process.exit(1); });
