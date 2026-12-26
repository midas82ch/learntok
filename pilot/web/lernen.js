"use strict";
const byId = (id) => document.getElementById(id);
let token = "",
  step = 0;
const code = byId("code"),
  text = byId("text"),
  statusLine = byId("status");
const intro =
  "Deine Sitzung ist abgelaufen. Melde dich mit deinem Code wieder an.";
const repeat = byId("repeat"),
  heading = byId("title"),
  help = byId("intro"),
  submit = byId("submit");
const normal = [heading.textContent, help.textContent, submit.textContent];
let invitation = "";
function configure(value) {
  invitation = value;
  repeat.value = code.value = "";
  byId("confirm").hidden = repeat.disabled = !value;
  repeat.required = !!value;
  code.autocomplete = value ? "new-password" : "current-password";
  [heading.textContent, help.textContent, submit.textContent] = value
    ? [
        "Wähle deinen Code",
        "Wähle 6 bis 20 Zeichen. Du kannst nur Buchstaben, nur Ziffern oder beides verwenden. Lass Namen und persönliche Angaben weg.",
        "Code speichern und starten",
      ]
    : normal;
}
function openLink() {
  if (!location.hash.startsWith("#einladung=")) return;
  const value = location.hash.slice("#einladung=".length);
  history.replaceState(null, "", location.pathname);
  if (token) return;
  const valid = /^[A-Za-z0-9_-]{43}$/.test(value);
  configure(valid ? value : "");
  byId("error").textContent = valid
    ? ""
    : "Der Link ist unvollständig. Öffne die ganze Einladung.";
}
openLink();
window.addEventListener("hashchange", openLink);
byId("info").onclick = () => document.querySelector("dialog").showModal();

async function send(path, data) {
  const headers = { "Content-Type": "application/json" };
  if (token) headers.Authorization = "Bearer " + token;
  const response = await fetch("/api/" + path, {
    method: "POST",
    body: JSON.stringify(data),
    headers,
    cache: "no-store",
    credentials: "omit",
    redirect: "error",
    signal: AbortSignal.timeout(85000),
  });
  if (!response.ok) throw response.status;
  const msg = await response.json();
  byId("left").textContent =
    msg.rest === 1 ? "Noch 1 KI-Aufruf" : "Noch " + msg.rest + " KI-Aufrufe";
  return msg;
}
function closeRoom(message) {
  token = "";
  step++;
  text.value = "";
  configure("");
  byId("messages").replaceChildren();
  byId("room").hidden = true;
  byId("gate").hidden = false;
  byId("error").textContent = message;
  code.focus();
}
function pause(on) {
  byId("history").hidden = byId("ask").hidden = byId("pause").hidden = on;
  byId("break").hidden = !on;
  (on ? byId("resume") : text).focus();
}
function busy(active) {
  text.disabled = byId("ask").querySelector("button").disabled = active;
  statusLine.textContent = active ? "Antwort wird geprüft …" : "";
}
byId("login").onsubmit = async (event) => {
  event.preventDefault();
  const button = event.currentTarget.querySelector("button");
  if (button.disabled) return;
  const payload = { code: code.value };
  if (invitation) {
    const first = code.value.normalize("NFC");
    if (!/^[\p{L}\p{Nd}]{6,20}$/u.test(first)) {
      byId("error").textContent =
        "Verwende 6 bis 20 Buchstaben oder Ziffern, ohne Leerzeichen oder Sonderzeichen.";
      code.focus();
      return;
    }
    if (repeat.value.normalize("NFC") !== first) {
      byId("error").textContent =
        "Die beiden Codes stimmen nicht überein. Gib deinen Code nochmals ein.";
      repeat.select();
      return;
    }
    payload.einladung = invitation;
    payload.wiederholung = repeat.value;
  }
  button.disabled = true;
  byId("error").textContent = "";
  try {
    const data = await send("zugang", payload);
    configure("");
    token = data.zugang;
    byId("gate").hidden = true;
    byId("room").hidden = false;
    busy(false);
    pause(false);
    byId("welcome").hidden = false;
    document.querySelector("#welcome h1").focus();
  } catch (e) {
    if (e === 410) configure("");
    if (e === 409) repeat.value = "";
    byId("error").textContent =
      {
        403: "Dieser Code passt nicht. Prüfe deine Eingabe.",
        409: "Dieser Code ist schon vergeben. Wähle einen anderen.",
        410: "Die Einladung ist abgelaufen oder schon eingelöst. Melde dich mit deinem Code an oder bitte um eine neue Einladung.",
        422: "Prüfe beide Eingaben. Erlaubt sind 6 bis 20 Buchstaben oder Ziffern.",
        429: "Zu viele Anmeldungen. Versuche es später nochmals.",
      }[e] || "Der Lernraum ist gerade nicht erreichbar.";
    code.focus();
    code.select();
  } finally {
    button.disabled = false;
  }
};
function bubble(person, body, mine = false) {
  const item = document.createElement("div"),
    name = document.createElement("b");
  name.textContent = person;
  item.className = mine ? "turn me" : "turn";
  item.append(name, document.createTextNode(body));
  byId("messages").append(item);
}
byId("ask").onsubmit = async (event) => {
  event.preventDefault();
  const value = text.value.trim().replace(/[\r\n\t]+/g, " ");
  if (!value || text.disabled) return;
  const current = ++step;
  busy(true);
  text.value = "";
  bubble("Du", value, true);
  byId("ask").scrollIntoView({ block: "nearest" });
  try {
    const reply = await send("dialog", { text: value });
    if (step !== current) return;
    if (reply.aktion === "schutz") {
      pause(true);
      statusLine.textContent = reply.text;
      return;
    }
    bubble("LearnTok", reply.text);
  } catch (e) {
    if (current !== step) return;
    if (e === 403) {
      closeRoom(intro);
      return;
    }
    bubble(
      "LearnTok",
      "Die Anfrage wurde unterbrochen. Es wird nichts automatisch erneut gesendet.",
    );
  } finally {
    if (current === step && !byId("ask").hidden) {
      busy(false);
      text.focus();
      byId("ask").scrollIntoView({ block: "nearest" });
    }
  }
};
text.onkeydown = (e) => {
  if (e.key === "Enter" && !e.shiftKey && !e.isComposing) {
    e.preventDefault();
    byId("ask").requestSubmit();
  }
};
async function control(command) {
  ++step;
  if (command === "pause") pause(true);
  try {
    await send("dialog", { befehl: command });
    if (command === "beenden") {
      closeRoom("Die Sitzung ist beendet.");
      return;
    }
    busy(false);
    pause(command === "pause");
  } catch (e) {
    closeRoom(
      e === 403
        ? intro
        : "Die Verbindung wurde unterbrochen. Melde dich mit deinem Code wieder an.",
    );
  }
}
byId("end").onclick = () => control("beenden");
byId("pause").onclick = () => control("pause");
byId("resume").onclick = () => control("fortsetzen");
window.addEventListener("pagehide", () => {
  if (!token) return;
  fetch("/api/dialog", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: "Bearer " + token,
    },
    body: JSON.stringify({ befehl: "beenden" }),
    keepalive: true,
    credentials: "omit",
    redirect: "error",
  }).catch(() => {});
  closeRoom("");
});
