// Where every number on the page comes from. A number in a sentence is written q(key,number): the key names its kind (published, measured, calculated, assumed) and what stands behind it, and foot() puts the kinds under the words, each one tap from its source or its sum. tests/run.py (every_number_says_where_it_comes_from) looks for a visible number without it.
import paper from '../assets/page.json'; import {FIG} from './figures.js';
export const KIND={p:'published',m:'measured',c:'calculated',a:'assumed',u:'called published, not read again yet',s:'set by you'};
// the page runs in a sealed frame that opens nothing: a source is its name, and under it the address to copy
export const ref=(u,s)=>`<a>${s}<small>${u.replace(/^https?:\/\//,'')}</small></a>`;
const A=(u,s)=>ref('archive.org/details/'+u,s), RAG='sim_railway-locomotives-and-cars_';
const J14=A(RAG+'1914-07_88_7/page/n4','Railway Age Gazette, Mechanical Edition, July 1914, p. 343'), M15=A(RAG+'1915-03_89_3/page/n9','Railway Age Gazette, Mechanical Edition, March 1915, p. 114'), W15=A(RAG+'1915-03_89_3/page/n6','the same, March 1915, p. 111');
const own=(paper.runs?.rows||[]).filter(r=>/^K4s/.test(r[0])).flatMap(r=>r.slice(1).map(c=>[Math.abs(parseFloat(c.e.replace('−','-'))),c.e])).sort((a,b)=>b[0]-a[0])[0];
const TAB=`<button data-table>Our figures beside the railroad’s</button>${own?`, worst miss on this class ${own[1]}`:''}.`, MOD=`The engine model on this page works it out as she runs. ${TAB}`;
const VIN=A(RAG+'1938-01_112_1/page/n7','H. S. Vincent, The Locomotive Front End, Railway Mechanical Engineer, January 1938, p. 6'), JET='The jet’s strength in our model was fitted to runs of the L1s printed in the same article, so that it agrees with those runs is no independent test. ';
// key: [kind, what stands behind it, what has to be said in sight beside it]
const S={
 press:['c','Boiler pressure over the pressure of the air. The model adds the heat the fire gives the water and takes off the steam she uses. '+TAB],
 boil:['c','The boiling point of water at her present pressure, from a formula fitted to the international steam tables.'],
 steam:['c','The steam both cylinders take, added up over the turn as each port opens and shuts. '+TAB],
 vdry:['c','Steam a second, times the room each pound takes, divided by the area of the dry pipe.'],
 dry:['p',`Bore of the dry pipe, ${J14.replace('343','344').replace('/n4','/n5')}.`],
 sheat:['c',`Heat the gas in the flues gives to the steam in the thin pipes. Two factors in it were fitted to another engine with this boiler, the L1s. ${TAB}`],
 room:['c','The room steam takes at the two temperatures at one pressure, by Callendar’s steam equation of 1900; one divided by the other.'],
 chest:['c','Boiler pressure less what is lost on the way through the pipes. That loss was fitted to test plant figures.'],
 turns:['c','Four port openings to a turn, times the turns a second at this speed.'],
 gas:['c','Pressure on one face of the piston less that on the other, times the area of the 27 inch bore, which is published. The pressures come from the model, in steps through the turn.','We know no printed card of hers. The method was held against the cards of the E6s and E3sd.'],
 cut:['c','How far the piston has gone when the port shuts, from the drawn valve gear at the place you gave the lever.'],
 jet:['c','Steam through the nozzle at this moment, times its room, over the nozzle’s opening. A one-dimensional sum; the waves in the pipe are left out.'],
 drag:['c',`Smoke a second over steam a second. ${JET.replace('the same article','a paper of 1938')}${TAB}`],
 draft:['c',`The pull the jet makes in the smokebox, balanced against what the tubes, grate and coal let through. ${JET.replace('the same article','a paper of 1938')}${TAB}`,'Easily worked, our draft comes out too strong. We do not know why.'],
 fire:['c','Heat of the burning coal shared among the gas made from it. Fitted to tests of the L1s. No thermometer reading of this engine is behind it.'],
 front:['c','What is left in the gas after the tubes have taken their share. Fitted to tests of the L1s.'],
 air:['c','The air at which the pull of the jet and the resistance of coal and tubes come out equal.'],
 boilerp:['p',`Tubes, flues and their length: ${J14}. The 1914 print was counted tube by tube. Engineering, London, 1916, prints one tube fewer.`],
 slow:['c','The push of the steam less the push that reaches the crank pin: what it takes to speed up and slow down piston and rods, their weights as published in '+W15+'.'],
 pinload:['c','The steam’s push less what the moving weights take, along the rod.'],
 box:['c','The rod’s push on the pin, carried to the axle box. Pressure from the model, weights and lengths published. The push of the rails on the wheels, which acts on the axle too, is left out.','The push of the rails on the wheel is left out of this figure.'],
 reach:['c','Two pushes to a turn, times the turns a second.'],
 pin:['p',`Main crank pin journal, ${M15}.`],
 wheel:['p',`200,000 lb on the drivers, ${J14.replace('343','347').replace('/n4','/n8')}, shared here equally among six wheels. The sharing is ours.`],
 load:['c',`200,000 lb on the drivers (${J14.replace('343','347').replace('/n4','/n8')}), less ${Math.round(FIG.wheelset/100)*100} lb of wheels, tyres, axles and crank pins, which stand on the rail and not on the bearings, shared among six boxes. The second figure is the weight of our drawn parts.`],
 frame:['p','Thickness of the main frame: '+A('sim_engineering_1916-09-01_102_2644/page/n17','Engineering, London, 1 September 1916, plate XXII')+'.'],
 rail:['c','The pressure on both pistons turned into a pull at the rim of the wheels, less friction. '+TAB],
 bal:['p',`Share of the back-and-forth weight balanced in the wheels, ${W15}.`],
 swing:['c',`Published back-and-forth weights (${W15}), times ${Math.round(FIG.balanced*100)} per cent, shared by three wheels, times crank radius and the square of the turning speed.`,'Our own drawn main wheel is too light on its counterweight side. These figures are for the railroad’s rule, not for the wheel we drew. <button data-limits>Known limits</button>'],
 pull:['c','The push at the rail less what the engine itself takes to roll and to part the air. The rolling figures are handbook ones for such engines, not measured on her.'],
 fired:['c','Coal burned a second times its heat. '+TAB],
 share:['c','Heat gone each way, divided by the heat of the coal fired: sparks and gas, water, steam, piston work, drawbar. '+TAB],
 speed:['c','Pull less all resistance, divided by the weight of engine and train, added up from moment to moment. The hill is assumed.'],
 hp:['c','Pressure on both pistons times their travel, summed over a turn, times turns a minute. '+TAB],
 train:['a','The weight of the train behind her is our choice.'],
 angle:['c','Where the right crank stands in the model, from its front dead centre.'],
 grip:['a','200,000 lb on the drivers, published, times a friction figure we chose: .27 for a dry rail, .165 for a wet one, a third more with sand.'],
 slip:['c','Speed of the wheel’s rim and speed of the engine, both from the model.'],
 coal:['c','Coal the draft burns, from the air it pulls through. '+TAB],
 inches:['c','Water in the boiler, turned into a height by the drawn shape of the shell, less the height of the roof sheet.'],
 crownT:['c','A plain sum: a bare plate moves toward the heat of the fire, a covered one stays near the water. We assumed that the warming takes about 45 seconds, and that the plate gives way at 975 kelvin, 1,300 degrees Fahrenheit.'],
 gallons:['c','Steam used a minute, turned into gallons of water.'],
 glass:['c','The water’s height against the span of the gauge glass, which we took as 13 inches.'],
 door:['c','How far the drawn crosshead still has to go to the end of its stroke.'],
 mine:['a','We chose how far to push it, to show the fault.'],
 rate:['c','Steam used, divided by the horsepower and turned into an hour. '+TAB],
 rod:['c',`A beam swung at one end: its own weight times the square of the turning speed. Depth, flanges and web as printed, ${M15}; flanges taken as 1¼ in. Steam’s push and the ends of the rod are left out.`],
 solid:['c','Our sum, against a rod of the same depth and width without the hollow: area and stiffness of the two sections, from the printed depth, flanges and web.'],
 web:['p',`Web of the main rod 7/16 in, ${M15}.`],
 big:['a','We drew the bend larger so that it can be seen.'],
 lugs:['m','Railroad’s test plant at Altoona. '+A(RAG+'1915-04_89_4/page/n44','Railway Age Gazette, Mechanical Edition, April 1915, p. 199')+'. The two runs were not alike in speed and cut-off, so the lugs alone cannot be read off them.'],
 ways:['c','The moment each port opens to the chimney, from the drawn valve gear with the valves as they are set here.'],
 lead:['c','Opening of the port when the piston turns round, from the drawn valve gear with the valve as it is set here.','No lead for this engine was found in print. Four equal leads are our own aim.'],
 beat:['c','A one-dimensional sum of the steam that leaves in each beat, with handbook figures for the ports. Waves in the pipes are left out. It is not the solved flow.'],
 even:['c','One turn, 360 degrees, shared among four beats.'],
 dead:['c','The three marks were made on the drawn solids; this is how far their middle lies from the true dead centre.'],
 small:['a','A round figure we chose for the brake pump and leaks.'],
 field:['c','Solved in cells for this turn, apart from the page. <i>What is not in it</i> tells the method and its limits.'],
 spaces:['c','The largest difference among the seven steam spaces, as a share of that space’s volume: each was cut again out of the solids on this page and laid over the one the run used.'],
 name:['a','A figure in the name we gave this part. It was not looked up on its own; what the words below it rest on says nothing about it.'],
 weight:['c','Room taken by the piece as we drew it, times the weight of its metal.'],
 unsolved:['c','From the runs of our flow program, made apart from this page, and from trying it on published tests. No figure of those runs drives what you see here. <button data-limits>Known limits</button>'],
 count:['c','Counted in our files at the last build: the parts list, and the order of steps.'],
 proof:['c','Counted from the results of our own test, which moves each drawn piece along its way in and looks for anything it strikes.'],
 year:['p',`No. 1737 was the first of her class, built at Altoona in 1914. ${J14}.`],
 lever:['s','What you have set, or what the fireman of the model has. Throttle: share of its opening. Reverse: the share of the stroke during which steam comes in. Time: how fast the picture runs.'],
 table:['m','Top figure: the railroad’s test plant at Altoona, Railway Age Gazette, Mechanical Edition, April 1915. Below it: calculated by our model. Last: ours less theirs, in per cent.'],
 table2:['c','Ours: calculated by the engine model, or summed from the drawn solids. His: calculated from printed sizes and rules fitted to tests of the E6s. Measured or published: Railway Age Gazette, Mechanical Edition, April 1915, and Engineering, London, 4 August 1916.'],
 limits:['c','Figures in this list come from our own checks of the drawn engine and the engine model. Where one is printed, assumed or borrowed the line says so.'],
};
// reasons: how a card's WHY is known. [the words in sight, what stands behind them]
export const WHY={
 model:['our model, not tried on a real engine','You can see the effect come and go here as you work the levers. That tries our model, not the real engine.'],
 sum:['our own sum, not tested','The reason follows from figures by a sum of ours. Nobody checked it on a real engine for us.'],
 jet:['has a source',`The gases “are moved forward over the boiler heating surfaces by the entraining action of the steam jet, which also induces a differential pressure between the firebox and smokebox”. ${VIN}. How much smoke each pound drags, and how strong the pull is, are figures of our own model. ${JET}`],
 field:['our own calculation, not tried on a real engine','The flow was solved apart from the page. <i>What is not in it</i> tells the method and its limits.'],
 rule:['our reasoning, not tested','This is a rule we put into the model. That she does it here proves nothing.'],
 own:['our reasoning, not tested','No source tells this reason, and we made no test of it.'],
 after:['our reasoning, not tested','The part was drawn first. This reason was written afterwards. No source is named for it, and we made no test of it.'],
 unsolved:['our own runs, not tested on a real engine','The runs were made apart from this page and stopped before they had settled. No figure of them drives what you see here.'],
 none:['none given','We give no reason here.'] };
const cited=new Map(); let cn=0;
// a source that comes with the words themselves: a note, a line out of a book
export function cite(kind,html){ const k=kind+html; let q=cited.get(k); if(!q){ cited.set(k,q='x'+cn++); S[q]=[kind,html]; } return q; }
export const q=(k,v)=>{ const s=S[k]; if(!s) throw new Error('no source '+k); return `<b class="q ${s[0]}" data-q="${k}">${v}</b>`; };
export const known=k=>S[k];
export const NUM=/(No\. ?)?(\d+\/\d+|\d[\d,]*(?:\.\d+)?(?: ?\d+\/\d+)?[¼½¾⅛⅜⅝⅞⅓⅔]?|\.\d+|[¼½¾⅛⅜⅝⅞⅓⅔])/g;
// marks every bare number of a text that has one source for all of them; links, marked numbers, engine numbers and class names stay
export const auto=(k,h)=>String(h).split(/(<a\b.*?<\/a>|<b class="q.*?<\/b>|<[^>]*>)/).map((t,i)=>i%2?t:t.replace(NUM,(m,no,n,at)=>no||/[A-Za-z]/.test(t[at-1]||'')?m:q(k,m))).join('');
const uniq=a=>[...new Set(a)];
// the line under the words: which kinds of number stand above it, how the reason is known, and what must not wait for a second tap
export function foot(root,host,o={}){ const keys=uniq([...[...root.querySelectorAll('[data-q]')].map(e=>e.dataset.q),...(o.keys||[])]), kinds=uniq(keys.map(k=>S[k][0])), warn=uniq([...keys.map(k=>S[k][2]),...(o.warn||[])].filter(Boolean)), id=JSON.stringify([keys,o.why,o.whys,warn]); if(host.fid===id) return; host.fid=id; host.keys=keys; const W=o.whys||(o.why?[['Reason',o.why]]:[]); host.whys=W.map(w=>w[1]);
  host.innerHTML=(kinds.length?`<span>${o.head||'Numbers'}: ${kinds.map((k,i)=>`<button class="${k}" data-kind="${k}">${KIND[k]}${i<kinds.length-1?',':'.'}</button>`).join(' ')}</span> `:'')+W.map(([t,w],i)=>`<span>${t}: <button data-why="${i}">${w[0]}.</button></span> `).join('')+warn.map(w=>`<em>${w}</em>`).join(''); host.hidden=!host.innerHTML; }
export function show(keys,why,kind){ const d=document.querySelector('#src'), L=keys.filter(k=>!kind||S[k][0]==kind); d.querySelector('div').innerHTML=(why?`<h2>How we know</h2><p>${why[0][0].toUpperCase()+why[0].slice(1)}. ${why[1]}</p>`:'')+Object.keys(KIND).map(t=>{ const l=uniq(L.filter(k=>S[k][0]==t).map(k=>S[k][1])); return l.length?`<h2>${KIND[t][0].toUpperCase()+KIND[t].slice(1)}</h2>${l.map(x=>`<p>${x}</p>`).join('')}`:''; }).join(''); d.showModal(); d.scrollTop=0; }
// one hand for all of them: a number, a kind or a reason that is tapped tells what stands behind it
export function listen(){ const d=document.querySelector('#src'); d.onclick=e=>{ if(e.target==d||e.target.className=='x') d.close(); }; addEventListener('click',e=>{ const t=e.target, n=t.closest?.('b[data-q],[data-kind],[data-why]'); if(!n) return; e.stopPropagation(); e.preventDefault(); const f=n.closest('.foot'); if(n.dataset.q){ show([n.dataset.q]); return; } if('why' in n.dataset) show([],f.whys[+n.dataset.why]); else show(f?f.keys:['table','hp'],null,n.dataset.kind); },true); }
