export default async (page, { sleep }) => {
  await sleep(1000);

  const views = [
    // 1. Looking NORTH at TKTS Red Steps, Father Duffy Statue, Two Times Square & 3D Coca-Cola!
    { file: 'shots/02_tkts_north.png', fn: () => window.__ts.setCam(-14.0, 0.17, -135.0, 0.08, 0.16) },
    // 2. Top of TKTS Red Steps looking SOUTH across ALL of Times Square!
    { file: 'shots/03_top_tkts_south.png', fn: () => window.__ts.jump(4) },
    // 3. 45th & Broadway Heart of Bowtie (Marriott Marquis mega-screen + 1540 Broadway)
    { file: 'shots/04_45th_marriott.png', fn: () => window.__ts.jump(2) },
    // 4. 43rd & Broadway looking up at One Times Square, Recruiting Station, NYPD & Nasdaq Cylinder!
    { file: 'shots/05_one_ts_nasdaq.png', fn: () => window.__ts.jump(3) },
    // 5. 42nd St & 7th Ave looking North-East up Times Square!
    { file: 'shots/06_42nd_crossroads.png', fn: () => window.__ts.jump(5) },
    // 6. Looking East at TSX Broadway & 20 Times Square (Hershey's) from Duffy Square!
    { file: 'shots/07_tsx_20ts.png', fn: () => window.__ts.setCam(-18.0, 0.17, -162.0, -1.05, 0.20) },
    // 7. Driving NYC Yellow Cab Chase View heading South down 7th Ave!
    { file: 'shots/08_drive_chase.png', fn: () => { window.__ts.jump(6); window.__ts.setCabCam('chase'); } },
    // 8. Driving NYC Yellow Cab Interior Cockpit View!
    { file: 'shots/09_drive_cockpit.png', fn: () => { window.__ts.setCabCam('cockpit'); } },
    // 9. Rainy Midnight Neon Mode looking South at Armed Forces Neon Flag, One TS & Nasdaq!
    { file: 'shots/10_rain_night.png', fn: () => { window.__ts.setCam(18.5, 0.17, 82.0, Math.PI * 0.92, 0.16); window.__ts.setTime('night'); window.__ts.setRain(true); } },
    // 10. Crisp Midtown Daylight from Top of TKTS Steps!
    { file: 'shots/11_daylight_tkts.png', fn: () => { window.__ts.setRain(false); window.__ts.setTime('day'); window.__ts.jump(4); } },
    // 11. Manhattan Golden Hour Sunset from Duffy Square!
    { file: 'shots/12_sunset_duffy.png', fn: () => { window.__ts.setRain(false); window.__ts.setTime('sunset'); window.__ts.jump(1); } },
  ];

  for (const v of views) {
    await page.evaluate(v.fn);
    await sleep(350);
    await page.screenshot({ path: v.file });
  }
};
