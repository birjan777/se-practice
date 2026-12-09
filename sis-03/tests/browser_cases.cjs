// Run against two local Vite preview servers: node tests/browser_cases.cjs V1_URL FINAL_URL
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const cases = [
  ['11:00','12:00'], ['10:30','11:30'], ['11:00','12:00'], ['12:00','14:00'],
  ['12:00','14:01'], ['09:00','09:30'], ['12:00','11:00'], ['23:00','24:00'],
  ['23:00','24:01'], ['12:00','13:00'], ['11:00','12:00'], ['11:00','12:00'],
];

async function run(browser, url, final) {
  const page = await browser.newPage({viewport:{width:1100,height:800}});
  const results = [];
  try {
    await page.goto(url);
    const slider = page.locator('input[type=range]');
    await slider.focus();
    await slider.press('Home');
    await slider.press('ArrowRight', { delay: 0 });
    const step = Number(await slider.getAttribute('step'));
    // Dispatch a standard input change so the React state receives the fixture clock.
    await slider.evaluate(el => {
      Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(el, '540');
      el.dispatchEvent(new Event('input', { bubbles:true }));
      el.dispatchEvent(new Event('change', { bubbles:true }));
    });
    if (await slider.inputValue() !== '540' || !step) throw Error('Fixture clock unavailable');
    for (const [index, [start,end]] of cases.entries()) {
      const n = index+1;
      await page.setViewportSize(n === 12 ? {width:375,height:812} : {width:1100,height:800});
      const room = n === 3 ? 'Library Study Room A' : final
        ? (n === 10 ? 'Science Block 204' : 'Engineering Hall 101')
        : ([4,5].includes(n) ? 'Engineering Hall 101' : 'Science Block 204');
      await page.getByRole('button',{name:new RegExp(room)}).click();
      const fields = page.locator('input:not([type=range])');
      await fields.nth(0).fill(start);
      if (!final && [8,9,10].includes(n)) {
        if(n === 8) {
          await fields.nth(1).fill('23:59');
          await fields.nth(1).scrollIntoViewIfNeeded();
          await page.screenshot({path:path.join(root,'evidence/before-1.png')});
        }
        results.push('Not testable'); continue;
      }
      await fields.nth(1).fill(end);
      const button = page.getByRole('button',{name:'Check Availability'});
      await button.click();
      if(n === 11) await button.click();
      const heading = page.getByRole('heading',{name:/^(Available|Unavailable)$/});
      results.push(await heading.innerText());
      if(final && n === 8) {
        await fields.nth(1).scrollIntoViewIfNeeded();
        await page.screenshot({path:path.join(root,'evidence/after-1.png')});
      }
      if(final && n === 12) {
        if(await page.evaluate(()=>document.documentElement.scrollWidth > innerWidth)) throw Error('Horizontal overflow at 375px');
        await heading.scrollIntoViewIfNeeded();
        await page.screenshot({path:path.join(root,'evidence/final-narrow.png')});
      }
    }
  } finally {await page.close();}
  return results;
}
(async()=>{
  const urls = process.argv.slice(2).map(u=>new URL(u));
  if(urls.length!==2 || urls.some(u=>!['localhost','127.0.0.1'].includes(u.hostname))) throw Error('Supply two local preview URLs');
  const browser = await chromium.launch({channel:'chrome'});
  try {
    const original=await run(browser,urls[0].href,false), final=await run(browser,urls[1].href,true);
    const rows = cases.map((_,i)=>({case:'T'+(i+1),original:original[i],final:final[i]}));
    console.table(rows);
    fs.writeFileSync(path.join(root,'evidence/browser-cases.json'),JSON.stringify(rows,null,2)+'\n');
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
