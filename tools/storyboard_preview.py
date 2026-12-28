#!/usr/bin/env python3
"""Generate a standalone storyboard-preview HTML for a BeatKit project.

Reads projects/<slug>/narration.md + story.py (beats: say/scene/shot/mood/pause)
and emits projects/<slug>/preview.html — a 9:16 (or 16:9 with --wide) graybox
player: word-by-word captions, per-beat shots/zones, blocky cast figures,
prop level phases, sparkle bursts on pour/heal keywords, director panel.
This is a review aid only; the real preview is tools/tester/tester-<slug>.html
(python3 scripts/tester.py <slug> --copy --raw --build-only) once strict gates pass.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLORS = {
    'hero': '#d64541', 'girl': '#ba68c8', 'pell': '#607d8b', 'baker': '#e8dcc4',
    'odo': '#7a9e43', 'golem': '#9fb0ba', 'creeper': '#5cb85c', 'miller': '#8a6d3b',
    'wren': '#4fa3c9', 'sister': '#ba68c8', 'rival': '#37474f', 'mom': '#c98a4b',
    'dad': '#546e7a', 'kid': '#f2a541', 'friend': '#7a9e43', 'villager': '#8a7a5c',
}
SPOTS = {'left': (70, 355), 'center': (182, 350), 'right': (272, 355)}

def parse_story(slug):
    txt = (ROOT / 'projects' / slug / 'story.py').read_text()
    cast = {}
    m = re.search(r'cast=\{(.*?)\n    \}', txt, re.S)
    if m:
        for k, v in re.findall(r'"([\w-]+)":\s*"([\w-]+)"', m.group(1)):
            cast[k] = v
    scenes = {}
    m = re.search(r'scenes=\{(.*?)\n    \}', txt, re.S)
    if m:
        for name, kind, sky in re.findall(r'"([\w-]+)":\s*SceneSpec\("([\w_]+)",\s*sky="(\w+)"', m.group(1)):
            scenes[name] = (kind, sky)
    beats = []
    for bm in re.finditer(r'Beat\((.*?)\)\s*(?:,|\n)', txt, re.S):
        body = bm.group(1)
        if 'say=' not in body:
            continue
        def grab(pat, default=''):
            mm = re.search(pat, body)
            return mm.group(1) if mm else default
        beats.append({
            'scene': grab(r'scene="([^"]+)"'),
            'shot': grab(r'shot="([^"]+)"', 'medium'),
            'mood': grab(r'mood="([^"]+)"', 'town'),
            'action': grab(r'action=(\w+)\('),
            'pause': float(grab(r'pause=([\d.]+)')) if 'pause=' in body else 0.0,
        })
    title = grab_title(txt)
    return cast, scenes, beats, title

def grab_title(txt):
    m = re.search(r'title="([^"]+)"', txt)
    return m.group(1) if m else 'Storyboard Preview'

def parse_narration(slug):
    txt = (ROOT / 'projects' / slug / 'narration.md').read_text()
    clips = []
    for mm in re.finditer(r'# clip (\d+)-(\w+)(?:\s+wait\s+([\d.]+))?\n\[(\d+)\]\s*(.*)', txt):
        wait = float(mm.group(3)) if mm.group(3) else 0.0
        text = mm.group(5).strip().split('```')[0].strip()
        clips.append({'n': int(mm.group(1)), 'mood': mm.group(2), 'text': text, 'wait': wait})
    return clips

def person_svg(cid, preset):
    color = COLORS.get(cid, '#a1887f')
    if 'golem' in preset:
        return (f'<g id="fig-{cid}" style="display:none"><rect x="-19" y="104" width="15" height="56" fill="#8d9aa3"/><rect x="5" y="104" width="15" height="56" fill="#8d9aa3"/>'
                f'<rect x="-34" y="46" width="68" height="62" rx="7" fill="{color}"/><rect x="-24" y="0" width="48" height="46" rx="7" fill="#bcc8d0"/>'
                f'<rect x="-15" y="19" width="9" height="9" fill="#7a2e1d"/><rect x="7" y="19" width="9" height="9" fill="#7a2e1d"/>'
                f'<g id="fig-{cid}-armR"><rect x="32" y="52" width="17" height="60" rx="6" fill="#9fb0ba"/></g></g>')
    if 'creeper' in preset:
        return (f'<g id="fig-{cid}" style="display:none"><rect x="-17" y="104" width="13" height="56" fill="#57a64b"/><rect x="5" y="104" width="13" height="56" fill="#57a64b"/>'
                f'<rect x="-21" y="48" width="42" height="60" fill="#5cb85c"/><rect x="-21" y="0" width="42" height="48" rx="5" fill="#66bb6a"/>'
                f'<rect x="-14" y="18" width="9" height="13" fill="#14351a"/><rect x="6" y="18" width="9" height="13" fill="#14351a"/><rect x="-5" y="31" width="10" height="12" fill="#14351a"/></g>')
    return (f'<g id="fig-{cid}" style="display:none"><rect x="-18" y="104" width="14" height="56" rx="5" fill="#37474f"/><rect x="5" y="104" width="14" height="56" rx="5" fill="#37474f"/>'
            f'<rect x="-24" y="48" width="48" height="60" rx="8" fill="{color}"/>'
            f'<g id="fig-{cid}-armL"><rect x="-36" y="54" width="13" height="50" rx="6" fill="{color}"/><circle cx="-30" cy="106" r="7" fill="#f2c79b"/></g>'
            f'<g id="fig-{cid}-armR"><rect x="19" y="54" width="13" height="50" rx="6" fill="{color}"/><circle cx="26" cy="106" r="7" fill="#f2c79b"/></g>'
            f'<rect x="-21" y="0" width="42" height="44" rx="8" fill="#f2c79b"/><path d="M-21 12 Q0 -7 21 12 L21 20 Q0 8 -21 20 Z" fill="#5d4037"/>'
            f'<rect x="-12" y="19" width="7" height="7" fill="#263238"/><rect x="6" y="19" width="7" height="7" fill="#263238"/></g>')

HTML = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__ — storyboard preview</title><style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:linear-gradient(180deg,#0d2b36,#17485c);color:#e8f6f8;padding:20px 14px 40px}
h1{font-size:clamp(18px,3vw,27px);margin:0 0 3px;color:#fff}.sub{color:#a8d3dd;font-size:13px;margin:0 0 14px}
.layout{display:grid;grid-template-columns:__COLW__ 1fr;gap:20px;max-width:1180px;margin:0 auto;align-items:start}
@media(max-width:900px){.layout{grid-template-columns:1fr}}
.screen{position:relative;width:min(__SW__,94vw);margin:0 auto;aspect-ratio:__AR__;border-radius:24px;overflow:hidden;background:#7ec8e8;box-shadow:0 24px 60px rgba(0,0,0,.5),0 0 0 6px #10222b}
.screen svg{width:100%;height:100%;display:block}
#caption{position:absolute;left:6%;right:6%;bottom:19%;text-align:center;font-family:"Courier New",monospace;font-weight:700;font-size:clamp(14px,4.4vw,19px);line-height:1.35;color:#fff;text-shadow:2px 2px 0 #14222b,-1px -1px 0 #14222b,1px -1px 0 #14222b,-1px 1px 0 #14222b;min-height:2.4em}
#caption b{color:#ffd54d}#shotTag{position:absolute;top:10px;left:12px;background:rgba(10,25,32,.72);color:#cfeef5;font-size:11px;font-weight:700;padding:5px 9px;border-radius:999px}
#fadeBlack{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}
.controls{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:16px;padding:12px 14px;margin-top:12px}
.row{display:flex;gap:8px;align-items:center;flex-wrap:wrap}button,.sel{background:#e8483f;color:#fff;border:none;border-radius:999px;padding:8px 14px;font:inherit;font-weight:700;font-size:13px;cursor:pointer}.ghost,.sel{background:#1d4b5c}
input[type=range]{width:100%;accent-color:#ffb03a;margin:10px 0 2px}.time{font-size:12px;color:#a8d3dd;font-variant-numeric:tabular-nums}
.panel{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.15);border-radius:18px;padding:16px 18px}
.panel h2{margin:2px 0 10px;font-size:16px;color:#fff}.kv{display:grid;grid-template-columns:96px 1fr;gap:5px 12px;font-size:13.5px;margin-bottom:12px}
.kv dt{color:#8fc3d1;font-weight:700}.kv dd{margin:0}
ol.script{font-size:13.5px;line-height:1.6;padding-left:22px}ol.script li{margin-bottom:6px}ol.script .preset{color:#8fc3d1;font-size:11.5px;font-weight:700}
ol.script li.active{background:rgba(255,213,77,.16);border-radius:8px;padding:2px 6px;margin-left:-6px}
details{margin-top:12px;background:rgba(0,0,0,.22);border-radius:12px;padding:10px 14px;font-size:13.5px;line-height:1.6}summary{cursor:pointer;font-weight:700;color:#ffd54d}
#sparkles{opacity:0}#sparkles.go{animation:spark .85s ease-out forwards;transform-box:fill-box;transform-origin:center}
@keyframes spark{0%{opacity:0;transform:scale(.3) rotate(0deg)}25%{opacity:1}100%{opacity:0;transform:scale(1.35) rotate(70deg)}}
@media(prefers-reduced-motion:reduce){#sparkles.go{animation:none}}
</style></head><body>
<h1>__TITLE__</h1><p class="sub">Graybox storyboard preview generated from narration.md + story.py (63-beat source on this branch). Real 3D preview: scripts/tester.py once strict gates pass. __WIDE_NOTE__</p>
<div class="layout"><div>
<div class="screen" id="screen"><svg viewBox="__VB__" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="skyDay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fb3e8"/><stop offset="1" stop-color="#cdeffb"/></linearGradient>
<linearGradient id="skyDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a6fb0"/><stop offset=".6" stop-color="#e8865a"/><stop offset="1" stop-color="#f7c873"/></linearGradient>
<path id="sparkStar" d="M0 -15 L3.5 -3.5 L15 0 L3.5 3.5 L0 15 L-3.5 3.5 L-15 0 L-3.5 -3.5 Z" fill="#ff8ac2"/></defs>
<g id="stageCam">
<rect id="skyDayR" x="0" y="0" width="__W__" height="__H__" fill="url(#skyDay)"/>
<rect id="skyDuskR" x="0" y="0" width="__W__" height="__H__" fill="url(#skyDusk)" style="display:none"/>
<circle id="sunDisc" cx="__SUNX__" cy="70" r="24" fill="#ffd84d" stroke="#f5a623" stroke-width="2"/>
__BG__
<rect id="groundRect" x="0" y="__GY__" width="__W__" height="__GH__" fill="#e8cf8e"/>
__FIGS__
<g id="prop"><rect x="-13" y="-4" width="26" height="38" rx="6" fill="#ffd9e8" stroke="#c2185b" stroke-width="2"/><rect id="propLiquid" x="-10" y="2" width="20" height="29" rx="4" fill="#ff5da2"/><path d="M-6 -18 L6 -18 L10 -3 L-10 -3 Z" fill="#ffd9e8" stroke="#c2185b" stroke-width="2"/><rect x="-5" y="-27" width="10" height="10" rx="3" fill="#a9744f"/></g>
<g id="sparkles"><use href="#sparkStar" transform="translate(0 -26)"/><use href="#sparkStar" transform="translate(24 -10) rotate(30) scale(.7)"/><use href="#sparkStar" transform="translate(18 20) rotate(60) scale(.85)"/><use href="#sparkStar" transform="translate(-26 6) rotate(45) scale(.9)"/><use href="#sparkStar" transform="translate(-24 -20) rotate(70) scale(.6)"/></g>
</g></svg><div id="shotTag">SHOT 01</div><div id="caption"></div><div id="fadeBlack"></div></div>
<div class="controls"><div class="row"><button id="playBtn">▶ Play</button><button id="prevBtn" class="ghost">‹ Shot</button><button id="nextBtn" class="ghost">Shot ›</button>
<select id="speedSel" class="sel"><option value="1">1×</option><option value="2">2×</option><option value="4">4×</option></select></div>
<input id="scrub" type="range" min="0" max="100" step="0.1" value="0"><div class="row" style="justify-content:space-between"><span class="time" id="timeLabel">0:00 / 0:00</span><span class="time" id="zoneLabel"></span></div></div>
</div><div class="panel"><h2 id="shotTitle">—</h2><dl class="kv"><dt>Shot</dt><dd id="dShot"></dd><dt>Scene</dt><dd id="dScene"></dd><dt>Mood</dt><dd id="dMood"></dd><dt>Action</dt><dd id="dAction"></dd></dl>
<h2>Narration (__N__ beats)</h2><ol class="script" id="scriptList"></ol>
<details><summary>How to use / production next steps</summary><p>This graybox mirrors narration.md clip-for-clip. To render for real: fill PLAN.md, run preflight/reference gates, patch generated autokey (held props, bursts, camera targets), export the 3D tester (scripts/tester.py --copy --raw --build-only), inspect CI audit sheets, then ship. See projects/&lt;slug&gt;/PLAN.md + review.md on this branch.</p></details>
</div></div>
<script>
var CLIPS=__CLIPS__;
var PRESETS={three_quarter:1.3,two_shot:1.22,medium:1.08,closeup:1.5,quote_punch:1.55,whip_pan:1.3,crane_dive:.95,low_angle:1.22,high_angle:1.08,birds_eye:1.4,pull_back:.85,wide:.82,over_shoulder:1.4,pov:1.4};
function $(id){return document.getElementById(id)}
function show(id,v){$(id).style.display=v?'':'none'}
var durations=CLIPS.map(function(c){return c.t.trim().split(/\s+/).length/4.4+(c.pause||0)});
var starts=[];(function(){var a=0;for(var i=0;i<CLIPS.length;i++){starts.push(a);a+=durations[i]}})();
var TOTAL=starts[starts.length-1]+durations[durations.length-1];
function fmt(t){var m=Math.floor(t/60),s=Math.floor(t%60);return m+':'+(s<10?'0':'')+s}
function clipAt(t){for(var i=CLIPS.length-1;i>=0;i--){if(t>=starts[i])return i}return 0}
function updateCaption(idx,lt){var w=CLIPS[idx].t.trim().split(/\s+/);var k=Math.min(w.length-1,Math.max(0,Math.floor(lt*4.4)));$('caption').innerHTML=w.map(function(x,i){return i===k?'<b>'+x+'</b>':x}).join(' ')}
function updateStage(idx){
 var c=CLIPS[idx];var frac=idx/Math.max(1,CLIPS.length-1);
 var dusk=c.sky==='sunset'||c.sky==='night';
 show('skyDayR',!dusk);show('skyDuskR',dusk);
 var sun=$('sunDisc');sun.setAttribute('cy',dusk?__DUSKY__:70);sun.setAttribute('fill',dusk?'#ff9e57':'#ffd84d');sun.setAttribute('r',dusk?30:24);
 $('groundRect').setAttribute('fill',dusk?'#d9b183':'#e8cf8e');
 show('bgGateZone',c.kind==='town_porch');show('bgHomeZone',c.kind==='house_interior');show('bgVillageZone',c.kind==='organic_village'||c.kind==='smp_spawn');
 CLIPS.cast.forEach(function(cid,j){
   var el=$('fig-'+cid);if(!el)return;
   var spots=__SPOTS__;var sp=spots[j%3];
   var golem=cid.indexOf('golem')>=0;
   el.setAttribute('transform','translate('+(sp[0]+(golem?30:0))+' '+sp[1]+') scale('+(golem?1.45:.92)+')');
   el.style.display='';
   var arm=$('fig-'+cid+'-armR');
   if(arm){var pour=/pour|tipped|tip|held|hold/i.test(c.t)&&j<2;arm.setAttribute('transform','rotate('+(pour?-52:8)+' 26 58)')}
 });
 var prop=$('prop');var lvl=Math.max(8,Math.round(100-frac*55));
 var low=/nearly empty|empty bottle/i.test(c.t);if(low)lvl=8;
 prop.setAttribute('transform','translate(__PROPX__ __PROPY__) rotate('+((/tip|pour/i.test(c.t))?-30:0)+')');
 var liq=$('propLiquid');var h=29*lvl/100;liq.setAttribute('y',(31-h).toFixed(1));liq.setAttribute('height',h.toFixed(1));
 if(/sparkle|pour|heal|bounc|ring|boom/i.test(c.t)){var s=$('sparkles');s.setAttribute('transform','translate(__PROPX__ __PROPY__)');s.classList.remove('go');void s.offsetWidth;s.classList.add('go')}
 var sc=PRESETS[c.shot]||1.1;var fx=__PROPX__,fy=__PROPY__;
 $('stageCam').setAttribute('transform','translate('+(__CX__-fx*sc).toFixed(1)+' '+(__CY__-fy*sc).toFixed(1)+') scale('+sc+')');
 $('shotTag').textContent='SHOT '+(idx+1<10?'0':'')+(idx+1)+' · '+c.shot.toUpperCase();
 $('shotTitle').textContent='Shot '+(idx+1<10?'0':'')+(idx+1)+' — '+c.shot+' / '+c.scene;
 $('dShot').textContent=c.shot;$('dScene').textContent=c.scene+' ('+c.kind+', '+c.sky+')';$('dMood').textContent=c.mood;$('dAction').textContent=c.action||'—';
 $('zoneLabel').textContent=c.scene+' · '+c.sky;
 var items=document.querySelectorAll('#scriptList li');for(var j=0;j<items.length;j++)items[j].classList.toggle('active',j===idx);
 updateCaption(idx,0);
}
var playing=false,speed=1,tGlobal=0,curClip=-1,lastNow=performance.now();
function seek(t,force){tGlobal=Math.max(0,Math.min(TOTAL,t));var idx=clipAt(tGlobal);if(idx!==curClip||force){curClip=idx;updateStage(idx)}updateCaption(idx,Math.max(0,tGlobal-starts[idx]));$('scrub').value=(tGlobal/TOTAL*100).toFixed(1);$('timeLabel').textContent=fmt(tGlobal)+' / '+fmt(TOTAL);$('fadeBlack').style.opacity=tGlobal>TOTAL-1.6?((tGlobal-(TOTAL-1.6))/1.6).toFixed(2):0}
function setPlaying(p){playing=p;$('playBtn').textContent=p?'❚❚ Pause':'▶ Play';lastNow=performance.now()}
function loop(now){var dt=Math.min(.05,(now-lastNow)/1000);lastNow=now;if(playing){seek(tGlobal+dt*speed);if(tGlobal>=TOTAL-.01)setPlaying(false)}requestAnimationFrame(loop)}
var listEl=$('scriptList');CLIPS.forEach(function(c,i){var li=document.createElement('li');li.innerHTML='<span class="preset">'+(i+1<10?'0':'')+(i+1)+' · '+c.shot.toUpperCase()+' · '+c.scene+'</span><br>'+c.t;listEl.appendChild(li)});
$('playBtn').addEventListener('click',function(){if(!playing&&tGlobal>=TOTAL-.01)seek(0,true);setPlaying(!playing)});
$('prevBtn').addEventListener('click',function(){seek(starts[Math.max(0,(curClip<0?0:curClip)-1)]+.01,true)});
$('nextBtn').addEventListener('click',function(){seek(starts[Math.min(CLIPS.length-1,(curClip<0?0:curClip)+1)]+.01,true)});
$('speedSel').addEventListener('change',function(){speed=parseFloat(this.value)});
$('scrub').addEventListener('input',function(){seek(parseFloat(this.value)/100*TOTAL,true)});
updateStage(0);curClip=0;seek(0,true);requestAnimationFrame(loop);
</script></body></html>'''

def bg_svg(w, h, gy):
    return f'''<g id="bgVillageZone">
      <rect x="18" y="{gy-310}" width="66" height="300" fill="#c9a189"/><rect x="{w-84}" y="{gy-310}" width="66" height="300" fill="#b98f74"/>
      <rect x="52" y="{gy-352}" width="10" height="330" fill="#8a5a3b"/><rect x="{w-62}" y="{gy-352}" width="10" height="330" fill="#8a5a3b"/>
      <path d="M38 {gy-342} L{w-38} {gy-342} L{w-62} {gy-378} L62 {gy-378} Z" fill="#e8483f"/>
      <rect x="{w//2-54}" y="{gy-324}" width="108" height="32" rx="6" fill="#6d4c41"/>
      <rect x="{w//2-60}" y="{gy-140}" width="120" height="12" fill="#a9744f"/>
    </g>
    <g id="bgGateZone" style="display:none">
      <rect x="14" y="{gy-330}" width="58" height="320" fill="#9fb3bd"/><rect x="{w-72}" y="{gy-330}" width="58" height="320" fill="#9fb3bd"/>
      <path d="M14 {gy-310} Q{w//2} {gy-424} {w-14} {gy-310} L{w-14} {gy-276} Q{w//2} {gy-370} 14 {gy-276} Z" fill="#8ba3b0"/>
      <path d="M{w//2-14} {gy-392} L{w//2+14} {gy-368} L{w//2-14} {gy-368} Z" fill="#ffca28" stroke="#b8860b" stroke-width="2"/>
    </g>
    <g id="bgHomeZone" style="display:none">
      <rect x="30" y="{gy-330}" width="{w-60}" height="320" fill="#d9b98c"/>
      <rect x="52" y="{gy-120}" width="{w-104}" height="14" fill="#8a5a3b"/>
      <rect x="{w//2-60}" y="{gy-300}" width="120" height="70" rx="8" fill="#a9744f"/>
      <circle cx="{w-70}" cy="{gy-280}" r="18" fill="#ffe98a" stroke="#b8860b" stroke-width="3"/>
    </g>'''

def parse_sim(slug):
    txt = (ROOT / 'projects' / slug / 'anim' / 'build_autokey.py').read_text()
    cards = re.findall(r'card="([^"]+)"', txt)
    sets = re.findall(r'set_name="([^"]+)"', txt)
    helpers = re.findall(r'\n\s*(\w+)\(\s*"', txt)
    stitle = re.findall(r'title="([^"]+)"', txt)
    merged = []
    for i, card in enumerate(cards):
        sname = sets[i] if i < len(sets) else 'square-day'
        sky = 'sunset' if 'sunset' in sname else ('night' if 'night' in sname else 'day')
        merged.append({'t': card, 'shot': (helpers[i] if i < len(helpers) else 'medium'),
                       'scene': sname, 'kind': 'organic_village', 'sky': sky,
                       'mood': 'playful', 'action': '', 'pause': 0.0})
    cast = {'v001': 'itt_hero', 'v002': 'itt_girl', 'v003': 'villager_farmer', 'v004': 'villager_butcher', 'golem': 'iron_golem'}
    return cast, merged, (stitle[-1] if stitle else slug)

def main():
    slug = sys.argv[1]
    wide = '--wide' in sys.argv
    if '--sim' in sys.argv:
        cast, merged, title = parse_sim(slug)
        wide = True
    else:
        cast, scenes, beats, title = parse_story(slug)
        clips = parse_narration(slug)
        merged = []
        for i, c in enumerate(clips):
            b = beats[i] if i < len(beats) else {}
            scene = b.get('scene', 'clinic')
            kind, sky = scenes.get(scene, ('organic_village', 'day'))
            merged.append({'t': c['text'], 'shot': b.get('shot') or 'medium', 'scene': scene,
                           'kind': kind, 'sky': sky, 'mood': b.get('mood') or c['mood'],
                           'action': b.get('action') or '', 'pause': c.get('wait') or b.get('pause') or 0.0})
    if wide:
        W, H, GY, VB = 640, 360, 300, '0 0 640 360'
        AR, COLW, SW = '16/9', '560px', '560px'
        SUNX, DUSKY, PROPX, PROPY, CX, CY = 560, 150, 470, 215, 320, 215
        spots = {'left': (120, 185), 'center': (320, 180), 'right': (500, 185)}
    else:
        W, H, GY, VB = 360, 640, 520, '0 0 360 640'
        AR, COLW, SW = '9/16', '400px', '400px'
        SUNX, DUSKY, PROPX, PROPY, CX, CY = 300, 238, 252, 420, 180, 430
        spots = SPOTS
    figs = '\n'.join(person_svg(cid, preset) for cid, preset in cast.items())
    cast_js = json.dumps(list(cast.keys()))
    spots_js = json.dumps({k: list(v) for k, v in spots.items()})
    clips_js = json.dumps(merged, ensure_ascii=False)
    clips_js = clips_js.replace('.cast', "['cast']") if '.cast' in clips_js else clips_js
    # CLIPS.cast access: attach cast after definition
    clips_js = clips_js + f";CLIPS.cast={cast_js};"
    html = (HTML.replace('__TITLE__', title).replace('__COLW__', COLW).replace('__SW__', SW)
            .replace('__AR__', AR).replace('__VB__', VB).replace('__W__', str(W)).replace('__H__', str(H))
            .replace('__GY__', str(GY)).replace('__GH__', str(H-GY)).replace('__SUNX__', str(SUNX))
            .replace('__DUSKY__', str(DUSKY)).replace('__PROPX__', str(PROPX)).replace('__PROPY__', str(PROPY))
            .replace('__CX__', str(CX)).replace('__CY__', str(CY))
            .replace('__BG__', bg_svg(W, H, GY)).replace('__FIGS__', figs)
            .replace('__CLIPS__', clips_js).replace('__SPOTS__', spots_js)
            .replace('__N__', str(len(merged)))
            .replace('__WIDE_NOTE__', '16:9 widescreen storyboard (simulation topic rules: silent, face/toast/sidebar beats are in the script list).' if wide else '9:16 vertical Shorts storyboard.'))
    # fix prop Y placeholder (kept simple: PROPY token replaced above twice guard)
    out = ROOT / 'projects' / slug / 'preview.html'
    out.write_text(html)
    print(f'wrote {out} ({len(merged)} clips, wide={wide})')

if __name__ == '__main__':
    main()
