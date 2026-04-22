import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Multi Timer", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding: 0 !important; max-width: 100% !important; }
    .stApp { background: #f0f2f6; }
</style>
""", unsafe_allow_html=True)

RADIUS = 62
CIRCUMFERENCE = 2 * 3.14159265 * RADIUS

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<style>
  *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    background: #f0f2f6;
    padding: 20px;
    min-height: 100vh;
  }}

  .toolbar {{
    display: flex;
    justify-content: flex-end;
    gap: 8px;
    margin-bottom: 20px;
  }}

  .tb-btn {{
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 10px;
    width: 44px;
    height: 44px;
    font-size: 20px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 1px 4px rgba(0,0,0,0.07);
    transition: background 0.15s, box-shadow 0.15s;
    line-height: 1;
    user-select: none;
  }}

  .tb-btn:hover {{ background: #f3f4f6; box-shadow: 0 2px 8px rgba(0,0,0,0.12); }}

  #timerGrid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    align-items: start;
  }}

  #timerGrid.list-view {{
    grid-template-columns: 1fr;
  }}

  .timer-card {{
    background: white;
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 2px 16px rgba(0,0,0,0.07);
    border: 2px solid transparent;
    transition: border-color 0.3s;
  }}

  @keyframes flashRed {{
    0%,100% {{ border-color: transparent; box-shadow: 0 2px 16px rgba(0,0,0,0.07); }}
    50%      {{ border-color: #ef4444;    box-shadow: 0 0 0 4px rgba(239,68,68,0.18); }}
  }}

  .timer-card.finished {{ animation: flashRed 0.8s ease-in-out infinite; }}

  .card-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
  }}

  .timer-name {{
    font-size: 15px;
    font-weight: 600;
    color: #111827;
    border: none;
    background: transparent;
    outline: none;
    border-bottom: 2px solid transparent;
    width: calc(100% - 34px);
    padding: 2px 0;
    transition: border-color 0.2s;
  }}

  .timer-name:focus {{ border-bottom-color: #22c55e; }}

  .del-btn {{
    background: none;
    border: none;
    cursor: pointer;
    color: #d1d5db;
    font-size: 15px;
    width: 28px;
    height: 28px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    transition: background 0.15s, color 0.15s;
    flex-shrink: 0;
  }}

  .del-btn:hover {{ background: #fee2e2; color: #ef4444; }}

  .time-inputs {{
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 4px;
    margin-bottom: 16px;
  }}

  .t-group {{
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;
  }}

  .t-group input[type="number"] {{
    width: 60px;
    text-align: center;
    border: 1.5px solid #e5e7eb;
    border-radius: 10px;
    padding: 8px 4px;
    font-size: 20px;
    font-weight: 700;
    color: #111827;
    background: #fafafa;
    outline: none;
    transition: border-color 0.2s, background 0.2s;
    -moz-appearance: textfield;
  }}

  .t-group input[type="number"]::-webkit-outer-spin-button,
  .t-group input[type="number"]::-webkit-inner-spin-button {{ -webkit-appearance: none; }}

  .t-group input[type="number"]:focus  {{ border-color: #22c55e; background: white; }}
  .t-group input[type="number"]:disabled {{
    background: #f3f4f6; color: #9ca3af; cursor: not-allowed;
  }}

  .t-group label {{
    font-size: 10px;
    font-weight: 600;
    color: #9ca3af;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }}

  .t-colon {{
    font-size: 22px;
    font-weight: 700;
    color: #d1d5db;
    margin-bottom: 17px;
    user-select: none;
  }}

  .ring-wrap {{
    position: relative;
    width: 150px;
    height: 150px;
    margin: 0 auto 16px;
  }}

  .ring-wrap svg {{ transform: rotate(-90deg); }}

  .ring-label {{
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 17px;
    font-weight: 700;
    font-family: 'Courier New', monospace;
    color: #111827;
    letter-spacing: 0.04em;
  }}

  .card-btns {{ display: flex; gap: 8px; }}

  .start-btn {{
    flex: 1;
    background: #22c55e;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 16px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.15s;
  }}

  .start-btn:hover {{ background: #16a34a; }}
  .start-btn:disabled {{ background: #d1d5db; cursor: not-allowed; }}

  .reset-btn {{
    background: #f3f4f6;
    color: #374151;
    border: none;
    border-radius: 10px;
    padding: 10px 16px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    transition: background 0.15s;
  }}

  .reset-btn:hover {{ background: #e5e7eb; }}

  .add-card {{
    background: transparent;
    border: 2px dashed #d1d5db;
    border-radius: 18px;
    min-height: 380px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: border-color 0.2s, background 0.2s, color 0.2s;
    color: #9ca3af;
    gap: 8px;
    user-select: none;
  }}

  .add-card:hover {{
    border-color: #22c55e;
    background: rgba(34,197,94,0.04);
    color: #22c55e;
  }}

  .add-card .plus {{ font-size: 42px; font-weight: 300; line-height: 1; }}
  .add-card .add-lbl {{ font-size: 14px; font-weight: 500; }}
</style>
</head>
<body>

<div class="toolbar">
  <button class="tb-btn" id="muteBtn" onclick="toggleMute()" title="Mute / Unmute">🔊</button>
  <button class="tb-btn" id="layoutBtn" onclick="toggleLayout()" title="Grid / List view">⊞</button>
  <button class="tb-btn" onclick="toggleFullscreen()" title="Fullscreen">⛶</button>
</div>

<div id="timerGrid"></div>

<script>
const RADIUS = {RADIUS};
const CIRC   = {CIRCUMFERENCE:.4f};

let timers = [];
let muted  = false;
let isGrid = true;
let nextId = 1;

function newTimer(name) {{
  return {{ id: nextId++, name, iH:0, iM:0, iS:0, total:0, remaining:0, running:false, finished:false, iv:null }};
}}

function find(id) {{ return timers.find(x => x.id === id); }}

/* ── add / delete ── */
function addTimer() {{
  if (timers.length >= 6) return;
  timers.push(newTimer('Timer ' + (timers.length + 1)));
  render();
}}

function deleteTimer(id) {{
  const t = find(id);
  if (t && t.iv) clearInterval(t.iv);
  timers = timers.filter(x => x.id !== id);
  render();
}}

/* ── start / pause ── */
function startPause(id) {{
  const t = find(id);
  if (!t || t.finished) return;

  if (t.running) {{
    clearInterval(t.iv); t.iv = null; t.running = false;
    updateCard(t); return;
  }}

  if (t.remaining === 0) {{
    const h = +document.getElementById('h'+id).value || 0;
    const m = +document.getElementById('m'+id).value || 0;
    const s = +document.getElementById('s'+id).value || 0;
    t.iH = h; t.iM = m; t.iS = s;
    t.total     = h*3600 + m*60 + s;
    t.remaining = t.total;
    if (t.remaining === 0) return;
  }}

  t.running = true;
  t.iv = setInterval(() => tick(id), 1000);
  updateCard(t);
}}

function tick(id) {{
  const t = find(id);
  if (!t) return;
  t.remaining = Math.max(0, t.remaining - 1);
  if (t.remaining === 0) {{
    t.running = false; t.finished = true;
    clearInterval(t.iv); t.iv = null;
  }}
  updateCard(t);
}}

/* ── reset ── */
function resetTimer(id) {{
  const t = find(id);
  if (!t) return;
  clearInterval(t.iv); t.iv = null;
  t.running = false; t.finished = false;
  t.remaining = 0; t.total = 0;
  t.iH = 0; t.iM = 0; t.iS = 0;
  updateCard(t);
  ['h','m','s'].forEach(u => {{
    const el = document.getElementById(u+id);
    if (el) {{ el.disabled = false; el.value = 0; }}
  }});
}}

/* ── helpers ── */
function fmt(secs) {{
  const h = Math.floor(secs / 3600);
  const m = Math.floor((secs % 3600) / 60);
  const s = secs % 60;
  return [h,m,s].map(v => String(v).padStart(2,'0')).join(':');
}}

/* ── live DOM update (no re-render) ── */
function updateCard(t) {{
  const card = document.getElementById('card'+t.id);
  if (!card) return;

  card.classList.toggle('finished', t.finished);

  const sb = document.getElementById('sb'+t.id);
  if (sb) {{
    sb.textContent = t.running ? 'Pause' : (t.remaining > 0 && !t.finished ? 'Resume' : 'Start');
    sb.disabled    = t.finished;
  }}

  const lbl = document.getElementById('lbl'+t.id);
  if (lbl) lbl.textContent = fmt(t.remaining);

  const ring = document.getElementById('ring'+t.id);
  if (ring) {{
    const frac = t.total > 0 ? t.remaining / t.total : 1;
    ring.style.strokeDashoffset = CIRC * (1 - frac);
    ring.setAttribute('stroke', t.finished ? '#ef4444' : '#22c55e');
  }}

  const busy = t.running || t.remaining > 0;
  ['h','m','s'].forEach(u => {{
    const el = document.getElementById(u+t.id);
    if (el) el.disabled = busy;
  }});
}}

/* ── toolbar ── */
function toggleMute() {{
  muted = !muted;
  document.getElementById('muteBtn').textContent = muted ? '🔇' : '🔊';
}}

function toggleLayout() {{
  isGrid = !isGrid;
  document.getElementById('timerGrid').classList.toggle('list-view', !isGrid);
}}

function toggleFullscreen() {{
  if (!document.fullscreenElement) document.documentElement.requestFullscreen().catch(()=>{{}});
  else document.exitFullscreen();
}}

/* ── build card HTML ── */
function cardHTML(t) {{
  const frac   = t.total > 0 ? t.remaining / t.total : 1;
  const offset = CIRC * (1 - frac);
  const rColor = t.finished ? '#ef4444' : '#22c55e';
  const busy   = t.running || t.remaining > 0;
  const finCls = t.finished ? 'finished' : '';
  const sbTxt  = t.running ? 'Pause' : (t.remaining > 0 && !t.finished ? 'Resume' : 'Start');
  const sbDis  = t.finished ? 'disabled' : '';

  return `<div class="timer-card ${{finCls}}" id="card${{t.id}}">
  <div class="card-header">
    <input class="timer-name" type="text" value="${{t.name.replace(/"/g,'&quot;')}}"
      oninput="find(${{t.id}}).name=this.value">
    <button class="del-btn" onclick="deleteTimer(${{t.id}})" title="Remove timer">✕</button>
  </div>

  <div class="time-inputs">
    <div class="t-group">
      <input type="number" id="h${{t.id}}" min="0" max="99" value="${{t.iH}}" ${{busy?'disabled':''}}
        oninput="find(${{t.id}}).iH=+this.value||0">
      <label>HH</label>
    </div>
    <div class="t-colon">:</div>
    <div class="t-group">
      <input type="number" id="m${{t.id}}" min="0" max="59" value="${{t.iM}}" ${{busy?'disabled':''}}
        oninput="find(${{t.id}}).iM=+this.value||0">
      <label>MM</label>
    </div>
    <div class="t-colon">:</div>
    <div class="t-group">
      <input type="number" id="s${{t.id}}" min="0" max="59" value="${{t.iS}}" ${{busy?'disabled':''}}
        oninput="find(${{t.id}}).iS=+this.value||0">
      <label>SS</label>
    </div>
  </div>

  <div class="ring-wrap">
    <svg width="150" height="150" viewBox="0 0 150 150">
      <circle cx="75" cy="75" r="${{RADIUS}}" fill="none" stroke="#e5e7eb" stroke-width="10"/>
      <circle id="ring${{t.id}}" cx="75" cy="75" r="${{RADIUS}}"
        fill="none" stroke="${{rColor}}" stroke-width="10"
        stroke-linecap="round"
        stroke-dasharray="${{CIRC}}"
        stroke-dashoffset="${{offset}}"/>
    </svg>
    <div class="ring-label" id="lbl${{t.id}}">${{fmt(t.remaining)}}</div>
  </div>

  <div class="card-btns">
    <button class="start-btn" id="sb${{t.id}}" onclick="startPause(${{t.id}})" ${{sbDis}}>${{sbTxt}}</button>
    <button class="reset-btn" onclick="resetTimer(${{t.id}})">Reset</button>
  </div>
</div>`;
}}

function addCardHTML() {{
  return `<div class="add-card" onclick="addTimer()">
  <div class="plus">+</div>
  <div class="add-lbl">Add Timer</div>
</div>`;
}}

/* ── full re-render (only on add/delete) ── */
function render() {{
  const grid = document.getElementById('timerGrid');
  let html = timers.map(cardHTML).join('');
  if (timers.length < 6) html += addCardHTML();
  grid.innerHTML = html;
  grid.classList.toggle('list-view', !isGrid);
}}

// Kick off with one timer
addTimer();
</script>
</body>
</html>
"""

components.html(HTML, height=980, scrolling=True)
