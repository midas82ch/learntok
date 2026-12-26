async (page) => {
  if (!page.url().startsWith("http://127.0.0.1:18731/"))
    throw Error("Nur in der Testumgebung ausführen.");
  const assert = (condition, name) => {
    if (!condition) throw Error(name);
  };
  const el = (selector) => page.locator(selector);
  const checkSize = async () =>
    page.evaluate(() => ({
      width: document.documentElement.scrollWidth,
      viewport: innerWidth,
      small: [...document.querySelectorAll("button, select")]
        .filter((e) => e.offsetWidth && (e.offsetHeight < 44 || e.offsetWidth < 44))
        .map((e) => e.innerText),
    }));
  const origin = "http://127.0.0.1:18731";
  const api = origin + "/api/katalog";
  const headers = { Authorization: "Bearer fiktiv", Origin: origin };
  const get = await page.request.get(api, { headers });
  assert(get.status() === 200 && (await get.json()).fassungen[0].id === "M01", "Testkatalog");
  assert((await page.request.get(api)).status() === 403, "Lesen ohne Zugang");
  const post = (data, h = headers) => page.request.post(api, { headers: h, data });
  const stale = { id: "M01", fassung: 2, bereich: "test", entscheid: "freigegeben", stand: 0 };
  assert((await post(stale, { Origin: origin })).status() === 403, "Schreiben ohne Zugang");
  assert(
    (await post(stale, { ...headers, Origin: "https://example.org" })).status() === 403,
    "Fremde Herkunft",
  );
  assert((await post({ ...stale, user: "agent" })).status() === 400, "Unzulässiges Feld");
  assert((await post(stale)).status() === 409, "Veraltete Fassung");
  await page.goto(origin + "/#fiktiv");
  await page.reload();
  await el("#app").waitFor({ timeout: 4000 });
  await el(".skip").focus();
  await page.keyboard.press("Enter");
  await page.reload();
  await el("#app").waitFor({ timeout: 4000 });
  const reports = [
    ["M04", "Harders", 3],
    ["M08", "Siebert", 2],
    ["M10", "Vorwissen", 4],
  ];
  assert((await el("#items button").count()) >= 5, "Fünf Pilotmethoden");
  for (const [id, evidence, count] of reports) {
    await el("#items button").filter({ hasText: id }).click();
    await el("#evidence").click();
    assert((await el("#code").innerText()).includes(id + " · Fassung 3"), id);
    assert((await el("#body").innerText()).includes(evidence), "Prüfbericht " + id);
    assert((await el("#body a").count()) === count, "Quellen " + id);
    assert((await el("#controls .badge").allInnerTexts()).join() === "Gesperrt,Gesperrt", id);
    await el("#controls button").first().click();
    assert((await el("#desc").innerText()).includes(id + " · Fassung 3 · Fiktive Fälle"), id);
    await el("#cancel").click();
  }
  await el("#items button").nth(1).click();
  await el("#evidence").click();
  const report = await el("#body").innerText();
  assert(
    report.includes("Gegenbefunde") &&
      report.includes("Yan und Zhou") &&
      report.includes("Gewichtung der Belege") &&
      report.includes("Was unsicher bleibt"),
    "Befunde M02",
  );
  assert((await el("#body a").count()) === 5, "Quellen M02");
  const sizes = [];
  for (const colorScheme of ["light", "dark"]) {
    await page.emulateMedia({ colorScheme, reducedMotion: "reduce" });
    const contrasts = await page.evaluate(() => {
      const luminance = (color) => {
        const [r, g, b] = color.match(/[\d.]+/g).map((value) => {
          const v = Number(value) / 255;
          return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4;
        });
        return 0.2126 * r + 0.7152 * g + 0.0722 * b;
      };
      const selectors = ["#items [aria-current]", "#evidence", ".badge", "#controls .primary"];
      return selectors.map((selector) => {
        const style = getComputedStyle(document.querySelector(selector));
        const text = luminance(style.color);
        const surface = luminance(style.backgroundColor);
        const ratio = (Math.max(text, surface) + 0.05) / (Math.min(text, surface) + 0.05);
        return { selector, ratio, duration: style.transitionDuration };
      });
    });
    for (const { selector, ratio, duration } of contrasts) {
      assert(duration === "0s", "Farbwechsel bei reduzierter Bewegung " + selector);
      assert(ratio >= 4.5, "Textkontrast " + selector + " " + ratio);
    }
    for (const width of [320, 375, 768, 1024, 1440]) {
      await page.setViewportSize({ width, height: 850 });
      const info = await checkSize();
      assert(info.width <= width && !info.small.length, JSON.stringify(info));
      sizes.push([colorScheme, width]);
    }
  }
  await page.setViewportSize({ width: 375, height: 750 });
  await el("#items button").first().click();
  const testButton = el("#controls button").first();
  const liveButton = el("#controls button").last();
  await liveButton.focus();
  await page.keyboard.press("Enter");
  assert(
    await el("#desc")
      .innerText()
      .then((t) => t.includes("Einsatz mit Lernenden")),
    "Bereich",
  );
  assert((await page.evaluate(() => document.activeElement.id)) === "cancel", "Sicherer Fokus");
  await page.keyboard.press("Escape");
  assert(
    await page.evaluate(
      () => document.activeElement === document.querySelectorAll("#controls button")[1],
    ),
    "Fokus zurück",
  );
  await testButton.click();
  assert((await checkSize()).width <= 375, "Dialogbreite");
  assert((await el("#desc").innerText()).includes("M01 · Fassung 3 · Fiktive Fälle"), "Fassung");
  await el("#save").click();
  await el("#controls .ok").waitFor({ timeout: 4000 });
  assert((await liveButton.textContent()) === "Freigeben", "Keine Freigabe für Lernende");
  await page.reload();
  await el("#controls .ok").waitFor({ timeout: 4000 });
  await testButton.click();
  await el("#save").click();
  await el("#info").filter({ hasText: "Zurückgezogen" }).waitFor({ timeout: 4000 });
  await el("#history").click();
  assert((await el(".entry").count()) >= 2, "Verlauf");
  assert(
    (await el(".entry strong").first().innerText()) === "Fiktive Fälle · Zurückgezogen",
    "Letzter Entscheid",
  );
  await el("#items button").last().click();
  assert((await el("#info").innerText()) === "", "Meldung gehört zur vorherigen Methode");
  return { sizes, api: "bestanden", result: "bestanden" };
};
