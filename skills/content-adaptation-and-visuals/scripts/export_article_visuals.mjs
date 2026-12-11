const fs = await import('node:fs/promises');
const path = await import('node:path');
const { pathToFileURL } = await import('node:url');
const { promisify } = await import('node:util');
const execFile = promisify((await import('node:child_process')).execFile);
const ownedSpace = config.spaceId == null;
const task = await taskSpace(config.spaceId ?? `文章图表预览 · ${config.manifest.batch_id ?? '本批次'}`);
const page = config.pageLabel ? task.page(config.pageLabel) : ownedSpace ? task.page('p1') : await task.newPage();
console.log(JSON.stringify({ spaceId: task.spaceId, pageLabel: page.label }));
await fs.mkdir(config.outputDir, { recursive: true });
const items = [];
for (const item of config.manifest.items) {
  let restoration = null;
  try {
    await page.goto(pathToFileURL(item.html).href);
    const width = item.viewport_width ?? 880;
    const dpr = item.dpr ?? 3;
    if (typeof dpr !== 'number' || dpr < 1 || dpr > 4) throw Error('dpr must be between 1 and 4');
    await page.cdp('Emulation.setDeviceMetricsOverride', { width, height: 1000, deviceScaleFactor: dpr, mobile: false });
    await page.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map(i => i.decode()));
    });
    const measured = await page.evaluate(({ selector, expected }) => {
      const nodes = document.querySelectorAll(selector);
      if (nodes.length !== 1) throw Error(`selector must match exactly one element: ${selector} (${nodes.length})`);
      const element = nodes[0], style = element.getAttribute('style');
      const text = element.textContent;
      if (expected.some(value => !text.includes(value))) throw Error('expected_text does not match HTML');
      const r = element.getBoundingClientRect();
      if (!r.width || !r.height || element.scrollWidth > element.clientWidth + 1) throw Error('empty or overflowing element');
      element.scrollIntoView({ block: 'center' });
      element.style.backgroundColor = '#FFFFFF';
      const after = element.getBoundingClientRect();
      return { x: after.x+scrollX, y: after.y+scrollY, width: after.width, height: after.height,
        originalStyle: style, text, sourceWidth: element.querySelector('img')?.naturalWidth ?? null };
    }, { selector: item.selector, expected: item.expected_text ?? [] });
    restoration = { selector: item.selector, style: measured.originalStyle };
    const { data } = await page.cdp('Page.captureScreenshot', { format: 'png', fromSurface: true, captureBeyondViewport: true,
      clip: { x: measured.x, y: measured.y, width: measured.width, height: measured.height, scale: 1 } }, { timeout: 15000 });
    const png = Buffer.from(data, 'base64');
    const actual = [png.readUInt32BE(16),png.readUInt32BE(20)], expected = [Math.round(measured.width*dpr),Math.round(measured.height*dpr)];
    // Chromium / the browser bridge rounds CSS clip boundaries. At DPR 3, one
    // CSS pixel is at most three device pixels; a CSS-sized capture still fails.
    if (actual.some((v,i)=>Math.abs(v-expected[i])>Math.ceil(dpr))) {
      const debug=path.join(config.outputDir,'debug');await fs.mkdir(debug,{recursive:true});
      await fs.writeFile(path.join(debug,'failed-capture.png'),png);
      await fs.writeFile(path.join(debug,'capture-failure.json'),JSON.stringify({id:item.id,actual,expected,geometry:measured},null,2));
      throw Error(`capture dimensions mismatch: ${actual} / ${expected}`);
    }
    if (!/^[A-Za-z0-9][A-Za-z0-9_-]{0,99}$/.test(item.id)) throw Error('invalid item id');
    const file = path.join(config.outputDir,`${item.id}.png`);
    await fs.writeFile(file,png);
    items.push({ ...item, png: file, expected_size: actual, css_width_px: measured.width,
      source_width_px: measured.sourceWidth, geometry: measured, review_status: 'unreviewed' });
  } finally {
    if (restoration) await page.evaluate(({selector,style})=>{
      const el=document.querySelector(selector); if(!el)return;
      if(style==null)el.removeAttribute('style');else el.setAttribute('style',style);
    },restoration);
    await page.cdp('Emulation.clearDeviceMetricsOverride',{});
  }
}
const manifest = { ...config.manifest, items };
const manifestPath = path.join(config.outputDir,'visuals-manifest.json');
await fs.writeFile(manifestPath, JSON.stringify(manifest,null,2));
await execFile(config.python,[config.builder,manifestPath,'--output-dir',config.outputDir],
  { env:{...process.env,PYTHONDONTWRITEBYTECODE:'1'} });
await page.goto(pathToFileURL(path.join(config.outputDir,'index.html')).href);
await page.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth>0),undefined,{timeout:10000});
await page.screenshot({path:path.join(config.outputDir,'dashboard-preview.png'),fullPage:true});
if(ownedSpace)await task.finish({keep:[page.label]});
console.log(JSON.stringify({spaceId:task.spaceId,pageLabel:page.label,index:path.join(config.outputDir,'index.html'),items:items.length,
  visualReview:'unreviewed',reusedSpaceNeedsCallerFinish:!ownedSpace}));
