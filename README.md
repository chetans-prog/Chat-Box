<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Chat Box</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; min-height: 100vh; background: #262522; font-family: Arial, Helvetica, sans-serif; color: #e8e6e3; }
  .demo { padding: 40px; color: #9b9a97; }

  #chat { position: fixed; right: 16px; bottom: 0; width: 360px; max-width: calc(100vw - 32px);
    height: 460px; background: #2b2a27; border: 1px solid #3d3c39; border-bottom: 0;
    border-radius: 8px 8px 0 0; display: flex; flex-direction: column; box-shadow: 0 -4px 24px rgba(0,0,0,.45); }
  #chat.min { height: 44px; }
  #chat.min .body, #chat.min .compose { display: none; }
  #chat.hidden { display: none; }

  .head { display: flex; align-items: center; gap: 8px; padding: 8px 10px; background: #34332f;
    border-radius: 8px 8px 0 0; border-bottom: 1px solid #3d3c39; height: 44px; flex: none; }
  .head label { font-size: 14px; color: #bab9b6; }
  #to { flex: 1; min-width: 0; background: #262522; border: 1px solid #44433f; border-radius: 4px;
    color: #fff; padding: 6px 8px; font-size: 14px; }
  #to:focus, #msg:focus { outline: 2px solid #81b64c; outline-offset: 0; }
  .ibtn { background: none; border: 0; color: #bab9b6; font-size: 20px; line-height: 1; cursor: pointer;
    padding: 4px 6px; border-radius: 4px; }
  .ibtn:hover { background: #44433f; color: #fff; }

  .body { flex: 1; overflow-y: auto; padding: 12px; display: flex; flex-direction: column; gap: 6px; }
  .hint { margin-top: auto; font-size: 13px; color: #8b8a87; line-height: 1.4; }
  .bubble { max-width: 80%; padding: 7px 11px; border-radius: 14px; font-size: 14px; line-height: 1.35;
    word-wrap: break-word; }
  .me { align-self: flex-end; background: #81b64c; color: #10210a; border-bottom-right-radius: 4px; }
  .time { font-size: 11px; color: #8b8a87; align-self: flex-end; margin-top: -2px; }
  .err { color: #ff8a80; font-size: 13px; }

  .compose { position: relative; display: flex; align-items: center; gap: 4px; padding: 8px;
    border-top: 1px solid #3d3c39; flex: none; }
  #msg { flex: 1; min-width: 0; background: #262522; border: 1px solid #44433f; border-radius: 18px;
    color: #fff; padding: 9px 14px; font-size: 14px; }
  #send { background: #81b64c; color: #10210a; border: 0; border-radius: 18px; padding: 9px 14px;
    font-weight: bold; cursor: pointer; }
  #send:hover { background: #95c95f; }

  #emojis { position: absolute; bottom: 52px; right: 8px; width: 260px; background: #34332f;
    border: 1px solid #4a4944; border-radius: 8px; padding: 8px; display: none;
    grid-template-columns: repeat(8, 1fr); gap: 2px; box-shadow: 0 4px 16px rgba(0,0,0,.5); }
  #emojis.open { display: grid; }
  #emojis button { background: none; border: 0; font-size: 20px; cursor: pointer; padding: 3px; border-radius: 4px; }
  #emojis button:hover { background: #4a4944; }

  #opener { position: fixed; right: 16px; bottom: 16px; background: #81b64c; color: #10210a; border: 0;
    border-radius: 24px; padding: 12px 18px; font-weight: bold; cursor: pointer; display: none; }
  #chat.hidden ~ #opener { display: block; }
</style>
</head>
<body>
<div class="demo">Tumchi website content ithe asel.</div>

<div id="chat">
  <div class="head">
    <label for="to">To:</label>
    <input id="to" type="text" placeholder="username" autocomplete="off">
    <button class="ibtn" id="minBtn" title="Minimize" aria-label="Minimize">&#8211;</button>
    <button class="ibtn" id="closeBtn" title="Close" aria-label="Close">&#10005;</button>
  </div>
  <div class="body" id="body">
    <div class="hint">Please be kind and respectful. You can block and report unfriendly messages.</div>
  </div>
  <div class="compose">
    <input id="msg" type="text" placeholder="Send a message..." autocomplete="off">
    <button class="ibtn" id="emojiBtn" title="Emoji" aria-label="Emoji">&#128515;</button>
    <button id="send">Send</button>
    <div id="emojis"></div>
  </div>
</div>
<button id="opener">Chat</button>

<script>
/* ---------- Backend connect karnyachi jaga ----------
   Ithe tumcha server call lava. Server ne "to" username la message pohchavla pahije.
   Success zhala tar resolve kara, fail zhala tar throw kara. */
async function sendToServer(to, text) {
  return true; // demo: nehmi success
}

const $ = id => document.getElementById(id);
const chat = $('chat'), body = $('body'), to = $('to'), msg = $('msg'), picker = $('emojis');
const threads = {};   // { username: [ {text, time} ] }  (demo, memory madhe)

const EMOJIS = "😀 😃 😄 😁 😆 😅 😂 🤣 😊 😇 🙂 😉 😍 🥰 😘 😋 😎 🤩 🥳 😏 😢 😭 😡 🤔 😴 🤗 🙌 👍 👎 👏 🙏 💪 🔥 ❤️ 💔 🎉 ♟️ 👑 🏆 🎯 ✅ ❌ ⭐ 💯 👀 😮".split(" ");
EMOJIS.forEach(e => {
  const b = document.createElement('button');
  b.type = 'button'; b.textContent = e;
  b.onclick = () => { insertAtCursor(e); msg.focus(); };
  picker.appendChild(b);
});

function insertAtCursor(t) {
  const s = msg.selectionStart ?? msg.value.length, e = msg.selectionEnd ?? s;
  msg.value = msg.value.slice(0, s) + t + msg.value.slice(e);
  msg.selectionStart = msg.selectionEnd = s + t.length;
}

const user = () => to.value.trim().toLowerCase();

function render() {
  body.innerHTML = '';
  const list = threads[user()] || [];
  if (!list.length) {
    const h = document.createElement('div');
    h.className = 'hint';
    h.textContent = 'Please be kind and respectful. You can block and report unfriendly messages.';
    body.appendChild(h);
  }
  list.forEach(m => {
    const b = document.createElement('div'); b.className = 'bubble me'; b.textContent = m.text;
    const t = document.createElement('div'); t.className = 'time'; t.textContent = m.time;
    body.append(b, t);
  });
  body.scrollTop = body.scrollHeight;
}

function showError(t) {
  const d = document.createElement('div'); d.className = 'err'; d.textContent = t;
  body.appendChild(d); body.scrollTop = body.scrollHeight;
}

async function send() {
  const u = user(), text = msg.value.trim();
  if (!u) { to.focus(); return; }
  if (!text) return;
  try {
    await sendToServer(u, text);
    (threads[u] = threads[u] || []).push({ text, time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) });
    msg.value = ''; picker.classList.remove('open'); render();
  } catch (err) {
    showError('Message pathvata ala nahi: ' + err.message);
  }
}

$('send').onclick = send;
msg.addEventListener('keydown', e => { if (e.key === 'Enter') send(); });
to.addEventListener('input', render);
$('emojiBtn').onclick = e => { e.stopPropagation(); picker.classList.toggle('open'); };
document.addEventListener('click', e => { if (!picker.contains(e.target)) picker.classList.remove('open'); });
$('minBtn').onclick = () => chat.classList.toggle('min');
$('closeBtn').onclick = () => chat.classList.add('hidden');
$('opener').onclick = () => chat.classList.remove('hidden', 'min');
</script>
</body>
</html>
