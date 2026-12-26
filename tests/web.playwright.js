// LT-002/018 · Frische Einladung mit null Modellaufrufen. Keine Zugänge ausgeben.
const assert = require("node:assert/strict");
module.exports = async (page, link, code, snapshot) => {
  const base = new URL(link).origin + "/";
  await page.goto(base);
  await page.locator("#login").waitFor();
  assert.equal(await page.locator("#repeat").isVisible(), false);
  let widths = [320, 375, 768, 1024, 1440],
    problem = [];
  async function check(mode) {
    for (let colorScheme of ["light", "dark"]) {
      await page.emulateMedia({ colorScheme, reducedMotion: "reduce" });
      for (let width of widths) {
        await page.setViewportSize({ width, height: 830 });
        let info = await page.evaluate(() => [
          document.documentElement.scrollWidth,
          ...Array.from(
            document.querySelectorAll("button:not([hidden]),input,textarea"),
          )
            .filter((x) => x.offsetWidth > 0)
            .map((e) => Math.min(e.offsetWidth, e.offsetHeight)),
        ]);
        if (info[0] > width || info.slice(1).some((v) => v < 44))
          problem.push({ mode, width, colorScheme, info });
      }
    }
  }
  await check("Login");
  await page.getByRole("button", { name: "Hinweise" }).click();
  await page.keyboard.press("Escape");
  await page.locator("#code").fill("!");
  await page.keyboard.press("Enter");
  await page.getByText(/Code passt nicht/).waitFor({ timeout: 5000 });
  await page.goto(link);
  await page.locator("#repeat").waitFor({ timeout: 5000 });
  assert.equal(page.url(), base);
  await check("Einladung");
  if (snapshot) {
    await page.emulateMedia({ colorScheme: "light" });
    await page.setViewportSize({ width: 1200, height: 850 });
    await page.screenshot({ path: snapshot, fullPage: true });
  }
  for (const invalid of ["12345", "A".repeat(21), "A bc123", "Abc123!"]) {
    await page.locator("#code").fill(invalid);
    await page.locator("#repeat").fill(invalid);
    await page.keyboard.press("Enter");
    assert.match(await page.locator("#error").innerText(), /6 bis 20/);
  }
  await page.locator("#code").fill(code);
  await page.locator("#repeat").fill(code + "!");
  await page.keyboard.press("Enter");
  await page.getByText(/stimmen nicht überein/).waitFor({ timeout: 3000 });
  await page.locator("#repeat").fill(code);
  await page.keyboard.press("Enter");
  await page.locator("#ask").waitFor({ timeout: 8000 });
  assert.equal(await page.locator("#code").inputValue(), "");
  assert.equal(await page.locator("#repeat").inputValue(), "");
  await page.locator("#end").click();
  await page.locator("#login").waitFor();
  await page.goto(link);
  await page.locator("#repeat").waitFor();
  await page.locator("#code").fill(code);
  await page.locator("#repeat").fill(code);
  await page.keyboard.press("Enter");
  await page.getByText(/schon eingelöst/).waitFor({ timeout: 5000 });
  await page.locator("#code").fill(code);
  await page.keyboard.press("Enter");
  await page.locator("#ask").waitFor({ timeout: 8000 });
  await page.locator("#text").fill("Hilf mir.");
  await page.keyboard.press("Enter");
  await page.locator(".turn:not(.me)").waitFor({ timeout: 5000 });
  await check("Dialog");
  await page.setViewportSize({ width: 375, height: 840 });
  await page.locator("#pause").click();
  await page.locator("#break").waitFor({ timeout: 2500 });
  await page.waitForTimeout(350);
  await page.locator("#resume").click();
  await page.locator("#ask").waitFor({ timeout: 2500 });
  await page.locator("#end").click();
  await page.locator("#login").waitFor();
  assert.deepEqual(problem, []);
  return { problem, ansichten: 3 * 2 * widths.length };
};
