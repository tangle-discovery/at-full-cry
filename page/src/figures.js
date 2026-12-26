// Figures that do not move, worked out at every build by pack/figures.mjs from machine.json, the engine model and the parts list
export const FIG=typeof __FIG__=='undefined'?{drawn:{}}:__FIG__;
const W=['no','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty'];
// inches or feet as somebody says them: to the nearest half
export const said=v=>{ const h=Math.round(v*2)/2, i=Math.floor(h); return (W[i]||i)+(h>i?' and a half':''); }, TRAIN=(Math.round(FIG.trainTons/10)*10).toLocaleString('en-US'), WHEEL=FIG.onDrivers/6, BOX=(FIG.onDrivers-FIG.wheelset)/6; // WHEEL: what one wheel presses on the rail; BOX: what one bearing carries, without the wheels, tyres and axles that lie under it
