import {plant} from './drive.mjs';
// exactly what the button does, then the visitor reads the caption for a few seconds
const L=plant(); L.mode='road'; L.v=0;L.om=0;L.throttle=0;L.brake=0;L.setCut(80);L.sand=0; let i=0; while(i<60*20&&Number.isFinite(L.p+L.om)){L.advance(1/60);i++;} console.log(i<1200?`NaN ${(i/60).toFixed(2)} s after "Take it on the road"`:'20 s, still finite');
