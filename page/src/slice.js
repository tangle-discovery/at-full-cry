// Long sums in the page itself, in slices: a sealed frame has no worker. A long sum is a generator that stops where the clock says so; between two slices the browser draws and hears the hand.
export const clock={n:60,end:Infinity,up(){ this.n=60; return performance.now()>this.end; }};
let port=null, wait=[]; const next=()=>new Promise(k=>{ if(!port){ const c=new MessageChannel(); port=c.port2; c.port1.onmessage=()=>wait.shift()(); } wait.push(k); port.postMessage(0); });
export async function slices(g,ms=4){ for(;;){ clock.end=performance.now()+ms; clock.n=60; let q; do{ q=g.next(); if(q.done) return q.value; }while(performance.now()<clock.end); await next(); } }
// all at once, for the packer and the tests
export const drain=g=>{ let q; const e=clock.end; clock.end=Infinity; do q=g.next(); while(!q.done); clock.end=e; return q.value; };
