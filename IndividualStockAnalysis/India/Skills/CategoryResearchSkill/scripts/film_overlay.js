// Draws the type that sits over the footage: one transparent picture per frame. Called by make_film.py.
//   node film_overlay.js <job.json> <worker> <workers>
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
const [, , jobFile, me, of] = process.argv;
const job = JSON.parse(fs.readFileSync(jobFile));

const PAGE = `<!doctype html><meta charset=utf8><style>
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;overflow:hidden;background:transparent;color:#fff;font-family:'Inter Display','Inter',sans-serif;-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0}#s>*{position:absolute}
.shade{inset:0;background:linear-gradient(90deg,rgba(4,8,14,.82) 0%,rgba(4,8,14,.5) 38%,rgba(4,8,14,.05) 72%),linear-gradient(0deg,rgba(4,8,14,.85) 0%,rgba(4,8,14,0) 34%),linear-gradient(180deg,rgba(4,8,14,.5) 0%,rgba(4,8,14,0) 22%)}
.shade.low{background:linear-gradient(0deg,rgba(4,8,14,.9) 0%,rgba(4,8,14,.1) 36%,rgba(4,8,14,.0) 70%),linear-gradient(180deg,rgba(4,8,14,.55) 0%,rgba(4,8,14,0) 24%)}
.shade.full{background:rgba(4,8,14,.74)}
.shade.soft{background:linear-gradient(0deg,rgba(4,8,14,.85) 0%,rgba(4,8,14,.25) 40%,rgba(4,8,14,.25) 70%,rgba(4,8,14,.55) 100%)}
.mark{left:96px;top:58px;font:600 25px Inter;letter-spacing:.02em;color:rgba(255,255,255,.88)}.mark b{color:#ffb84d;font-weight:700}
.note{left:96px;bottom:44px;font:400 21px Inter;color:rgba(255,255,255,.62)}
.cap{left:260px;right:260px;bottom:92px;text-align:center;font:600 42px/1.32 Inter;text-shadow:0 2px 14px rgba(0,0,0,.95),0 0 3px #000}
.big{left:96px;font-weight:700;font-size:112px;line-height:1.08;letter-spacing:-.022em;text-shadow:0 4px 34px rgba(0,0,0,.6);max-width:1500px}
.amber{color:#ffb84d}
.k{font:600 27px Inter;letter-spacing:.17em;text-transform:uppercase;color:#ffb84d}
.lab{font:500 40px/1.35 Inter;color:rgba(255,255,255,.88)}
.tag{right:96px;top:50px;background:#fff;color:#0b1420;border-radius:10px;padding:15px 28px;font:700 33px Inter;box-shadow:0 12px 40px rgba(0,0,0,.4)}
.rule{height:3px;background:#ffb84d}
.step{width:510px;padding:30px 34px;border-top:4px solid rgba(255,255,255,.35)}.step h3{font:700 48px 'Inter Display';margin:10px 0 8px}.step p{font:400 31px/1.35 Inter;color:rgba(255,255,255,.85)}
.blk{width:62px;height:62px;border-radius:9px}
</style><div id=s></div><script>
const c=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), ez=x=>1-Math.pow(1-c(x),3);
const esc=t=>String(t??'').replace(/&/g,'&amp;').replace(/</g,'&lt;');
// an element that rises into place from time a, over d seconds; numbers rounded so that equal frames are equal strings
const st=(t,a,d=.55,y=34)=>{const e=ez((t-a)/d);return 'opacity:'+e.toFixed(3)+';transform:translateY('+((1-e)*y).toFixed(1)+'px);'};
const words=(txt,t,a,gap=.07)=>txt.split(' ').map((w,i)=>'<span style="display:inline-block;'+st(t,a+i*gap,.45,26)+'">'+esc(w)+'</span>').join(' ');
const fmt=v=>Math.round(v).toLocaleString('en-IN');
const DRAW={
 none:()=>'',
 stamp:(o,t)=>'<div class=big style="top:400px;font-size:150px;'+st(t,.15)+'">'+esc(o.text)+'</div><div class=lab style="left:100px;top:575px;'+st(t,.45)+'">'+esc(o.sub)+'</div>',
 statement:(o,t,L)=>'<div class=big style="top:'+(o.l2?370:430)+'px">'+words(o.l1,t,L[0][0]-.1)+(o.l2?'<br><span class=amber>'+words(o.l2,t,L[o.at||0][0]-.05)+'</span>':'')+'</div>',
 title:(o,t)=>'<div class=k style="left:100px;top:330px;'+st(t,.1)+'">'+esc(o.sub)+'</div><div class=big style="top:385px;font-size:176px;line-height:1;max-width:1750px">'+words(o.l1,t,.25,.12)+'<br><span class=amber>'+words(o.l2,t,.6,.12)+'</span></div><div class=rule style="left:100px;top:775px;width:'+(ez((t-1)/1.1)*560).toFixed(0)+'px"></div>',
 number:(o,t,L)=>{const a=L[o.at||0][0],e=ez((t-a)/.95),v=o.from+(o.to-o.from)*e;return '<div class=k style="left:100px;top:345px;'+st(t,.15)+'">'+esc(o.label)+'</div><div class="big amber" style="top:395px;font-size:210px;line-height:1.05;'+st(t,a-.1)+'">'+esc(o.pre)+(o.dec?v.toFixed(o.dec):fmt(v))+esc(o.post)+'</div>'},
 switch:(o,t,L)=>{const b=L[o.at][0]-.1,q=ez((t-b)/.6);return '<div style="left:100px;top:285px;'+st(t,L[0][0])+'"><div class=k style="color:rgba(255,255,255,.75)">'+esc(o.a_label)+'</div><div style="font-weight:700;font-size:'+(150-60*q).toFixed(1)+'px;letter-spacing:-.02em;line-height:1.15;opacity:'+(1-.5*q).toFixed(2)+'">'+esc(o.a)+'</div></div><div style="left:100px;top:500px;'+st(t,b)+'"><div class=k>'+esc(o.b_label)+'</div><div class=amber style="font-weight:700;font-size:200px;letter-spacing:-.025em;line-height:1.1">'+esc(o.b)+'</div></div>'},
 steps:(o,t,L)=>o.items.map((x,i)=>{const lit=o.on==null||o.on===i;return '<div class=step style="left:'+(96+i*588)+'px;top:'+(o.on==null?400:470)+'px;'+(lit?'border-color:#ffb84d;':'')+'"><div style="'+st(t,o.on==null?L[Math.min(1,L.length-1)][0]+i*.5:.1)+'"><div style="opacity:'+(lit?1:.38)+'"><div class=k>'+(i+1)+'</div><h3>'+esc(x.title)+'</h3><p>'+esc(x.text)+'</p>'+(x.means&&lit&&o.on!=null?'<div class=lab style="color:#ffb84d;font-weight:600;margin-top:16px;'+st(t,L[L.length-1][0])+'">= '+esc(x.means)+'</div>':'')+'</div></div></div>'}).join(''),
 company:(o,t,L)=>{const f=L[Math.min(o.at||0,L.length-1)][0]-.05,w=o.watch_at==null?1e9:L[o.watch_at][0]-.05;return '<div class=tag style="'+st(t,.1,.4,-20)+'">'+esc(o.name)+'</div><div class=k style="left:100px;top:330px;'+st(t,.3)+'">'+esc(o.does)+'</div><div class=big style="top:375px;font-size:168px;'+st(t,f)+'"><span class=amber>'+esc(o.fact)+'</span></div><div class=lab style="left:100px;top:572px;max-width:900px;'+st(t,f+.2)+'">'+esc(o.fact_label)+'</div>'+(o.watch?'<div class=lab style="left:100px;top:680px;padding-left:24px;border-left:5px solid #ff6b57;font-weight:600;'+st(t,w)+'">'+esc(o.watch)+'</div>':'')},
 split:(o,t,L)=>{const lit=ez((t-L[o.at][0])/1.2)*o.lit;let h='';for(let i=0;i<100;i++){const on=i<lit,sure=i<o.lit_low;h+='<div class=blk style="left:'+(1000+(i%10)*74)+'px;top:'+(150+Math.floor(i/10)*74)+'px;'+st(t,.1+i*.006,.4,16)+'background:'+(on?(sure?'#ffb84d':'rgba(255,184,77,.55)'):'rgba(255,255,255,.17)')+'"></div>'}
  return h+'<div class=k style="left:100px;top:270px;'+st(t,.1)+'">'+esc(o.kicker)+'</div><div class=big style="top:320px;font-size:132px;'+st(t,L[o.at][0])+'"><span class=amber>'+esc(o.l1)+'</span></div><div class=lab style="left:100px;top:492px;max-width:820px;'+st(t,L[o.at][0]+.2)+'">'+esc(o.l1_label)+'</div><div class=big style="top:640px;font-size:80px;'+st(t,L[o.at2][0])+'">'+esc(o.l2)+'</div>'},
 chapter:(o,t)=>'<div class=big style="top:250px;font-size:300px;line-height:1;color:rgba(255,184,77,.95);'+st(t,.1)+'">'+esc(o.n)+'</div><div class=rule style="left:104px;top:570px;width:'+(ez((t-.4)/.9)*420).toFixed(0)+'px"></div><div class=big style="top:605px;font-size:104px">'+words(o.l1,t,.35,.08)+(o.l2?'<br><span class=amber>'+words(o.l2,t,.7,.08)+'</span>':'')+'</div>',
 list:(o,t,L)=>{const n=o.items.length,step=Math.min(150,520/n),top=(o.head?300:250);return (o.head?'<div class=k style="left:100px;top:'+(top-75)+'px;'+st(t,.15)+'">'+esc(o.head)+'</div>':'')+o.items.map((x,i)=>{const a=L[Math.min((o.first||0)+i,L.length-1)][0]+(((o.first||0)+i)>=L.length?.45*((o.first||0)+i-L.length+1):0)-.05,big=x.title!=null;return '<div style="left:100px;top:'+(top+i*step)+'px;width:1150px;padding-left:30px;border-left:5px solid #ffb84d;'+st(t,a)+'"><div style="font-weight:700;font-size:'+(n>4?46:58)+'px;letter-spacing:-.01em">'+esc(big?x.title:x)+'</div>'+(x.text?'<div class=lab style="font-size:'+(n>4?28:34)+'px">'+esc(x.text)+'</div>':'')+'</div>'}).join('')},
 layer:(o,t,L)=>{let dots='';for(let i=1;i<=o.of;i++){const on=i===o.n;dots+='<div style="right:96px;top:'+(196+(i-1)*62)+'px;width:'+(on?150:96)+'px;height:40px;border-radius:8px;background:'+(on?'#ffb84d':i<o.n?'rgba(255,184,77,.38)':'rgba(255,255,255,.16)')+';'+(on?'color:#0b1420;font:700 25px/40px Inter;text-align:center;':'')+st(t,.05+i*.03,.4,0)+'">'+(on?o.n:'')+'</div>'}
  return dots+'<div class=k style="left:100px;top:215px;'+st(t,.1)+'">Layer '+o.n+' of '+o.of+'</div><div class=big style="top:258px;font-size:124px">'+words(o.name,t,.2,.08)+'</div><div class="lab amber" style="left:100px;top:408px;font-size:46px;font-weight:600;'+st(t,.6)+'">'+esc(o.ask)+'</div>'+(o.points||[]).map((x,i)=>'<div class=lab style="left:100px;top:'+(520+i*84)+'px;max-width:1300px;padding-left:28px;border-left:4px solid rgba(255,255,255,.55);font-size:42px;font-weight:600;color:#fff;'+st(t,L[Math.min((o.first||0)+i,L.length-1)][0])+'">'+esc(x)+'</div>').join('')},
 event:(o,t,L)=>{const c=o.good===true?'#4fd18b':o.good===false?'#ff6b57':'#ffb84d',a=L[Math.min(o.at??L.length-1,L.length-1)][0]-.05;return '<div class=big style="top:290px;font-size:178px;line-height:1;'+st(t,.1)+'">'+esc(o.time)+'</div><div class=lab style="left:104px;top:490px;font-size:46px;font-weight:600;color:#fff;'+st(t,.35)+'">'+esc(o.what)+'</div><div style="left:100px;top:590px;background:'+c+';color:#0b1420;font:800 46px Inter;padding:14px 30px;border-radius:10px;letter-spacing:.02em;'+st(t,a,.35,18)+'">'+esc(o.result)+'</div>'},
 bars:(o,t,L)=>{const m=Math.max(...o.items.map(x=>Math.abs(x.value))),n=o.items.length,step=Math.min(150,650/n),hgt=Math.min(64,step*.62),top=n>5?205:320;return '<div class=k style="left:100px;top:'+(top-80)+'px;'+st(t,.1)+'">'+esc(o.head)+'</div>'+o.items.map((x,i)=>{const a=o.per_line?L[Math.min((o.first||0)+i,L.length-1)][0]:L[o.first||0][0]+i*.22,e=ez((t-a)/.8),neg=x.value<0,w=Math.max(6,Math.abs(x.value)/m*820)*e;return '<div style="left:100px;top:'+(top+i*step)+'px;width:1700px;height:'+hgt+'px;'+st(t,a,.4,0)+'"><span style="position:absolute;left:0;top:0;font:600 '+(n>5?34:42)+'px/'+hgt+'px Inter">'+esc(x.label)+'</span><span style="position:absolute;left:520px;top:0;height:'+hgt+'px;width:'+w.toFixed(1)+'px;border-radius:7px;background:'+(neg?'#ff6b57':'#ffb84d')+'"></span><span style="position:absolute;left:'+(545+w).toFixed(1)+'px;top:0;font:700 '+(n>5?36:46)+'px/'+hgt+'px Inter;color:'+(neg?'#ff8d7d':'#fff')+'">'+esc(x.text)+'</span></div>'}).join('')},
 end:(o,t,L)=>'<div class=big style="top:300px;font-size:130px;max-width:1700px">'+words(o.l1,t,.15,.1)+'<br><span class=amber>'+words(o.l2,t,.5,.1)+'</span></div>'+o.items.map((x,i)=>'<div class=lab style="left:100px;top:'+(640+i*62)+'px;'+st(t,1+i*.3)+'"><span class=amber>—</span> '+esc(x)+'</div>').join('')
};
window.draw=(shot,caps,L,t,mark)=>{
 const o=shot.overlay||{type:'none'};
 const shade=['split','end','bars','chapter'].includes(o.type)?'full':(o.type==='none'?'low':'');
 let h='<div class="shade '+(shot.shade||shade)+'"></div>'+(['title','chapter'].includes(o.type)?'':'<div class=mark>'+mark+'</div>')+(DRAW[o.type](o,t,L));
 if(shot.note) h+='<div class=note>'+esc(shot.note)+'</div>';
 if(shot.captions!==false){const i=L.findIndex(([a,b],k)=>t>=a-.08&&t<(L[k+1]?L[k+1][0]-.08:b+.35)); if(i>=0) h+='<div class=cap>'+esc(caps[i])+'</div>';}
 return h;
};</script>`;

(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.setContent(PAGE); await p.evaluate(() => document.fonts.ready);
  if (process.argv[5] === 'proof') {
    const dir = path.join(job.work, 'proof'); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    for (let i = 0; i < job.plan.length; i++) {
      const L = job.plan[i].lines, t = Math.max(1.6, L[L.length - 1][1] - .05);
      await p.evaluate(([s, c, L, t, m]) => { document.getElementById('s').innerHTML = draw(s, c, L, t, m); }, [job.film.shots[i], job.captions[i], L, t, job.film.mark || '']);
      await p.screenshot({ path: path.join(dir, String(i).padStart(3, '0') + '.png'), omitBackground: true });
    }
    await b.close(); return;
  }
  // longest shots first, dealt round so that the workers finish together
  const mine = job.plan.map((x, i) => [x.frames, i]).filter(x => !job.todo || job.todo.includes(x[1])).sort((a, c) => c[0] - a[0]).filter((_, k) => k % +of === +me).map(x => x[1]);
  for (const i of mine) {
    const dir = path.join(job.work, 'ov_' + String(i).padStart(2, '0')); fs.mkdirSync(dir, { recursive: true });
    for (const f of fs.readdirSync(dir)) fs.unlinkSync(path.join(dir, f));
    let last = null, lastFile = null;
    for (let f = 0; f < job.plan[i].frames; f++) {
      const file = path.join(dir, String(f).padStart(5, '0') + '.png');
      const html = await p.evaluate(([s, c, L, t, m]) => { const h = draw(s, c, L, t, m); if (h !== window.was) document.getElementById('s').innerHTML = window.was = h; return h; },
        [job.film.shots[i], job.captions[i], job.plan[i].lines, f / job.fps, job.film.mark || '']);
      if (html === last) fs.linkSync(lastFile, file);
      else { await p.screenshot({ path: file, omitBackground: true, type: 'png' }); last = html; lastFile = file; }
    }
  }
  await b.close();
})();
