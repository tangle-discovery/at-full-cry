// the page's program travels deflated; this unpacks it and sets it going
import {bytesOf,inflate} from './bytes.js';
// so does the panorama of the place, as the plain bytes of its picture with their length before them
const b64=b=>{ let s=''; for(let i=0;i<b.length;i+=8190) s+=btoa(String.fromCharCode(...b.subarray(i,i+8190))); return s; };
{ const e=document.getElementById('k4s-g'); if(e){ const g=bytesOf(e.textContent); document.getElementById('pano').src='data:image/jpeg;base64,'+b64(g.subarray(4,4+new DataView(g.buffer).getUint32(0,true))); e.remove(); } }
const b=bytesOf(document.getElementById('k4s-p').textContent), n=new DataView(b.buffer).getUint32(0,true); inflate(b.slice(4,4+n)).then(t=>{ const s=document.createElement('script'); s.type='module'; s.textContent=new TextDecoder().decode(t); document.body.append(s); });
