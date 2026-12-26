"use strict";
const byId = (id) => document.getElementById(id);
const tokenKey = "learntok-zugang";
if (location.hash && location.hash !== "#methode") {
  sessionStorage.setItem(tokenKey, location.hash.slice(1));
  history.replaceState(null, "", location.pathname);
}
const token = sessionStorage.getItem(tokenKey);
const tabs = [...document.querySelectorAll(".tabs button")];
const scopes = { test: "Fiktive Fälle", einsatz: "Einsatz mit Lernenden" };
const statuses = {
  gesperrt: "Gesperrt",
  freigegeben: "Freigegeben",
  zurueckgezogen: "Zurückgezogen",
};
const report = {
  befund: "Was die Studien zeigen",
  gegenbefund: "Gegenbefunde",
  gewichtung: "Gewichtung der Belege",
  unsicherheit: "Was unsicher bleibt",
  erwartung: "Erwartete Wirkung in LearnTok",
};
const date = new Intl.DateTimeFormat("de-CH", {
  dateStyle: "medium",
  timeStyle: "medium",
  timeZone: "UTC",
});
let methods = [];
let selected;
let view = "method";
let busy = false;
let pending;
const dialog = byId("confirm");

function element(tag, text, cls) {
  const el = document.createElement(tag);
  if (text !== undefined) el.textContent = text;
  if (cls) el.className = cls;
  return el;
}

function renderText() {
  const panel = byId("body");
  panel.replaceChildren();
  for (const tab of tabs) tab.setAttribute("aria-pressed", String(tab.id === view));
  if (view === "method") {
    panel.append(
      element("h3", "Wann die Methode passt"),
      element("p", selected.voraussetzung),
      element("h3", "Ablauf"),
      element("p", selected.ablauf),
      element("blockquote", "«" + selected.impuls + "»"),
      element("h3", "Einsatzgrenzen"),
      element("p", selected.grenze),
    );
  } else if (view === "evidence") {
    for (const [key, title] of Object.entries(report)) {
      panel.append(element("h3", title), element("p", selected.bericht[key]));
    }
    panel.append(element("h3", "Wissenschaftliche Quellen"));
    const ol = element("ol");
    for (const source of selected.quellen) {
      const li = element("li");
      const a = element("a", source.titel);
      const url = new URL(source.url);
      if (url.protocol !== "https:") continue;
      a.href = url.href;
      a.rel = "noopener noreferrer";
      a.target = "_blank";
      li.append(a);
      ol.append(li);
    }
    panel.append(ol);
  } else {
    panel.append(element("h3", "Entscheidungen für Fassung " + selected.fassung));
    if (!selected.verlauf.length)
      panel.append(element("p", "Noch keine Entscheidung für diese Fassung."));
    for (const event of selected.verlauf) {
      const row = element("div", undefined, "entry");
      row.append(
        element("strong", scopes[event.bereich] + " · " + statuses[event.entscheid]),
        element("p", date.format(new Date(event.zeit_utc)) + " UTC · " + event.verantwortlich),
      );
      panel.append(row);
    }
  }
}

function renderControls() {
  const controls = byId("controls");
  controls.replaceChildren();
  if (!selected.aktuell) {
    controls.append(element("p", "Archivierte Fassung. Sie ist für neue Vorschläge gesperrt."));
    return;
  }
  for (const [area, label] of Object.entries(scopes)) {
    const status = selected.status[area];
    const granted = status.entscheid === "freigegeben";
    const group = element("section");
    const badge = element("p", statuses[status.entscheid], granted ? "badge ok" : "badge");
    const change = element(
      "button",
      granted ? "Zurücknehmen" : "Freigeben",
      granted ? "danger" : area === "test" ? "primary" : "secondary",
    );
    change.setAttribute("aria-label", change.textContent + " · " + label);
    change.onclick = () => {
      if (busy) return;
      pending = {
        id: selected.id,
        fassung: selected.fassung,
        bereich: area,
        stand: status.nr,
        entscheid: granted ? "zurueckgezogen" : "freigegeben",
      };
      const verb = granted ? "Freigabe zurücknehmen" : "Methode freigeben";
      byId("question").textContent = verb + "?";
      const effect = granted
        ? "Ab dem nächsten Vorschlag gilt die Sperre für diesen Bereich."
        : area === "test"
          ? "Die Freigabe gilt nur für fiktive Fälle."
          : "Diese Fassung darf bei passendem Anliegen und Zustimmung Lernenden vorgeschlagen werden.";
      byId("desc").textContent =
        selected.id +
        " · Fassung " +
        selected.fassung +
        " · " +
        label +
        "\n" +
        selected.titel +
        "\n\n" +
        effect;
      byId("save").textContent = granted ? "Freigabe zurücknehmen" : "Jetzt freigeben";
      byId("save").className = granted ? "danger" : "primary";
      dialog.showModal();
    };
    group.append(element("h3", label), badge, change);
    controls.append(group);
  }
}

function choose(method) {
  byId("info").textContent = "";
  selected = method;
  const items = byId("items");
  items.replaceChildren();
  for (const m of methods.filter((x) => x.aktuell)) {
    const b = element("button");
    b.append(element("span", m.id), element("strong", m.titel));
    if (m.id === selected.id) b.setAttribute("aria-current", "true");
    b.onclick = () => {
      choose(m);
      byId("methode").focus();
    };
    items.append(b);
  }
  const versions = methods.filter((m) => m.id === selected.id);
  byId("versions").hidden = versions.length < 2;
  byId("revision").replaceChildren(
    ...versions.map(
      (m) =>
        new Option(
          m.fassung + (m.aktuell ? " · aktuell" : " · Archiv"),
          m.fassung,
          false,
          m.fassung === selected.fassung,
        ),
    ),
  );
  byId("code").textContent =
    selected.id + (versions.length === 1 ? " · Fassung " + selected.fassung : "");
  byId("target").textContent = selected.zielgruppe;
  byId("title").textContent = selected.titel;
  byId("goal").textContent = selected.ziel;
  renderText();
  renderControls();
}

async function load(decision) {
  if (busy) return;
  busy = true;
  byId("reload").disabled = true;
  byId("app").inert = true;
  byId("error").textContent = "";
  byId("info").textContent = decision
    ? "Entscheidung wird gespeichert …"
    : "Katalog wird geladen …";
  try {
    if (!token) throw new Error("Bitte die Verwaltung über den persönlichen Startbefehl öffnen.");
    const response = await fetch("/api/katalog", {
      method: decision ? "POST" : "GET",
      headers: { Authorization: "Bearer " + token, "Content-Type": "application/json" },
      body: decision ? JSON.stringify(decision) : undefined,
    });
    if (response.status === 409)
      throw new Error("Der Stand hat sich geändert. Bitte aktualisieren und neu prüfen.");
    if (response.status === 403)
      throw new Error("Zugang fehlt oder ist abgelaufen. Bitte die Verwaltung neu starten.");
    if (!response.ok)
      throw new Error(
        "Verbindung zum Katalog fehlgeschlagen. Bitte den SSH-Zugang prüfen und aktualisieren.",
      );
    methods = (await response.json()).fassungen;
    if (!methods.length) throw new Error("Im Katalog sind noch keine Methoden vorhanden.");
    byId("app").hidden = false;
    choose(methods.find((m) => m.id === selected?.id && m.aktuell) || methods[0]);
    byId("info").textContent = decision
      ? decision.id + " · " + scopes[decision.bereich] + " · " + statuses[decision.entscheid]
      : "";
  } catch (err) {
    byId("info").textContent = "";
    byId("error").textContent =
      err.constructor === Error ? err.message : "Stand unbekannt. Bitte den Katalog aktualisieren.";
    byId("app").hidden = true;
  } finally {
    byId("app").inert = false;
    byId("reload").disabled = false;
    busy = false;
    if (byId("app").hidden) byId("reload").focus();
    else if (decision) byId("methode").focus();
  }
}
byId("revision").onchange = (e) =>
  choose(methods.find((m) => m.id === selected.id && m.fassung === Number(e.target.value)));
byId("reload").onclick = () => load();
for (const tab of tabs)
  tab.onclick = () => {
    view = tab.id;
    renderText();
  };
byId("cancel").onclick = () => dialog.close();
byId("save").onclick = () => {
  dialog.close();
  load(pending);
};
load();
