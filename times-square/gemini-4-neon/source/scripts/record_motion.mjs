export default async (page, { sleep }) => {
  // Phase 1 (0-3.2s): Walk across Duffy Square & climb RIGHT UP the 27 glowing ruby-red TKTS Steps!
  await page.evaluate(() => window.__ts.setCam(-12.2, 0.17, -158.0, 0.04, 0.12));
  await sleep(250);
  await page.keyboard.down('KeyW');
  await page.keyboard.down('ShiftLeft');
  await sleep(2100);
  await page.keyboard.up('KeyW');
  await page.keyboard.up('ShiftLeft');
  // Turn around at the top of the TKTS steps to overlook all of Times Square!
  await page.evaluate(() => window.__ts.jump(4));
  await sleep(500);

  // Phase 2 (3.2-6.5s): Jump to Duffy Sq & trigger NYE Ball Drop countdown + drive!
  await page.evaluate(() => window.__ts.jump(1));
  await page.keyboard.press('KeyN');
  await sleep(1600);

  // Phase 3 (6.5-12s): Jump behind the wheel of our NYC Yellow Cab & drive South down 7th Ave!
  await page.keyboard.press('Digit6');
  await sleep(400);
  await page.keyboard.down('KeyW');
  await sleep(1800);
  // Subtle lane weave + horn + switch to Cockpit View!
  await page.keyboard.down('KeyA');
  await sleep(350);
  await page.keyboard.up('KeyA');
  await page.keyboard.press('KeyH');
  await page.keyboard.press('KeyC');
  await sleep(1500);
  // Brake smoothly & verify Chase View + solid car-to-car separation + clean HUD!
  await page.keyboard.up('KeyW');
  await page.keyboard.down('KeyS');
  await page.keyboard.press('KeyC');
  await sleep(1100);
  await page.keyboard.up('KeyS');
};
