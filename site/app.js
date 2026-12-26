const REPO = "AtaCanYmc/RubberOrca";
const PAYLOAD_MAX = 1024;

// Board picker
const flashButton = document.getElementById("flashButton");
const flashLabel = document.getElementById("flashLabel");

function selectBoard(input) {
  const name = input.closest("label").querySelector("strong").textContent;
  flashButton.setAttribute("manifest", input.dataset.manifest);
  flashLabel.textContent = `Connect and flash ${name}`;
}

const boardSelector = document.getElementById("boardSelector");
boardSelector.addEventListener("change", (event) => selectBoard(event.target));
// Browsers can restore a previous radio choice on reload.
selectBoard(boardSelector.querySelector("input:checked"));

// Latest release. The static text stays in place if GitHub is unreachable.
async function loadLatestRelease() {
  try {
    const res = await fetch(`https://api.github.com/repos/${REPO}/releases/latest`);
    if (!res.ok) return;
    const { tag_name: tag, published_at: published } = await res.json();
    const version = tag.replace(/^rubber-orca-/, "");
    document.getElementById("releaseTag").textContent = version;
    document.getElementById("releaseMeta").textContent = `${version}, released ${published.slice(0, 10)}`;
  } catch {
    // Offline or rate limited.
  }
}
loadLatestRelease();

// Frame builder: STX VER SEQ LEN_HI LEN_LO PAYLOAD XOR ETX
const commandInput = document.getElementById("commandInput");
const frameEl = document.getElementById("frame");
const frameStatus = document.getElementById("frameStatus");
const copyFrame = document.getElementById("copyFrame");
let frameHex = "";

const hex = (byte) => byte.toString(16).padStart(2, "0").toUpperCase();

function field(name, bytes, className, glyph) {
  const el = document.createElement("div");
  el.className = `field ${className}`;
  const label = document.createElement("span");
  label.className = "field-name";
  label.textContent = name;
  const row = document.createElement("span");
  row.className = "bytes";
  for (const byte of bytes) {
    const cell = document.createElement("span");
    cell.textContent = hex(byte);
    if (glyph) {
      const char = document.createElement("small");
      char.textContent = byte === 0x20 ? "\u2423" : byte > 0x20 && byte < 0x7f ? String.fromCharCode(byte) : "\u00b7";
      cell.append(char);
    }
    row.append(cell);
  }
  el.append(label, row);
  return el;
}

function renderFrame() {
  const payload = new TextEncoder().encode(commandInput.value.trim());
  const tooLong = payload.length > PAYLOAD_MAX;
  copyFrame.disabled = tooLong || payload.length === 0;
  frameEl.replaceChildren();
  frameHex = "";

  if (payload.length === 0) {
    frameStatus.textContent = "Enter a command to build its frame.";
    return;
  }
  if (tooLong) {
    frameStatus.textContent = `This command is ${payload.length} bytes. The limit is ${PAYLOAD_MAX}, so split it into smaller commands.`;
    return;
  }

  const length = [payload.length >> 8, payload.length & 0xff];
  const xor = payload.reduce((acc, byte) => acc ^ byte, 0);
  frameEl.append(
    field("Start", [0x02], "edge"),
    field("Version", [0x01], "meta"),
    field("Sequence", [0x01], "meta"),
    field("Length", length, "meta"),
    field("Command", payload, "payload", true),
    field("Checksum", [xor], "check"),
    field("End", [0x03], "edge")
  );
  frameHex = [0x02, 0x01, 0x01, ...length, ...payload, xor, 0x03].map(hex).join(" ");
  frameEl.setAttribute("aria-label", `Encoded frame: ${frameHex}`);
  frameStatus.textContent = `${payload.length + 7} bytes in total, ${payload.length} of them your command.`;
}

commandInput.addEventListener("input", renderFrame);
renderFrame();

document.getElementById("commandList").addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  commandInput.value = button.textContent;
  renderFrame();
  commandInput.focus({ preventScroll: true });
  document.getElementById("protocol").scrollIntoView();
});

// Copy buttons
const copyTimers = new WeakMap();

async function copyText(button, text) {
  button.dataset.label ??= button.textContent;
  let message = "Copied";
  try {
    await navigator.clipboard.writeText(text);
  } catch {
    message = "Copy failed";
  }
  button.textContent = message;
  clearTimeout(copyTimers.get(button));
  copyTimers.set(button, setTimeout(() => (button.textContent = button.dataset.label), 2000));
}

copyFrame.addEventListener("click", () => copyText(copyFrame, frameHex));

// Client tabs
const tabs = [...document.querySelectorAll('#usageTabs [role="tab"]')];
const panelFor = (tab) => document.getElementById(tab.getAttribute("aria-controls"));

function selectTab(selected) {
  for (const tab of tabs) {
    const active = tab === selected;
    tab.setAttribute("aria-selected", String(active));
    tab.tabIndex = active ? 0 : -1;
    panelFor(tab).hidden = !active;
  }
}

tabs.forEach((tab, index) => {
  tab.addEventListener("click", () => selectTab(tab));
  tab.addEventListener("keydown", (event) => {
    const target = {
      ArrowRight: tabs[(index + 1) % tabs.length],
      ArrowLeft: tabs[(index - 1 + tabs.length) % tabs.length],
      Home: tabs[0],
      End: tabs[tabs.length - 1],
    }[event.key];
    if (!target) return;
    event.preventDefault();
    selectTab(target);
    target.focus();
  });
});

const copyCode = document.getElementById("copyCode");
copyCode.addEventListener("click", () => {
  const active = tabs.find((tab) => tab.getAttribute("aria-selected") === "true");
  copyText(copyCode, panelFor(active).textContent);
});
