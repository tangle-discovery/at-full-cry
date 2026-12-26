// Backing: which way do the drivers turn on the page? node validation/outsider/reverse.mjs
import {road} from './drive.mjs'; const L=road(); L.setCut(80); L.reverse=-1; L.throttle=.6; const a=L.e.th; let d=0; for(let i=0;i<600;i++){ L.advance(1/60); d+=L.v/60; }
console.log(`train moved ${d.toFixed(1)} m; crank angle the page draws the drivers from moved ${(L.e.th-a).toFixed(1)} rad (positive = forward); the truck wheels are drawn from the distance, ${(d/.42).toFixed(1)} rad`);
