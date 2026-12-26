"""Walschaerts gear of the K4s: pose solver (same equations as physics/valvegear.mjs) and the real forged parts."""
import math
from types import SimpleNamespace as NS
from kit import *

def complete(g):
    g = NS(**vars(g)); s = math.asin((g.valveZ + g.lapArm - g.trZ) / g.bar); g.ph0 = s
    g.f0 = (-g.footOff, -math.sqrt(g.foot ** 2 - g.footOff ** 2)); f = rot2(*g.f0, s)
    g.trX = (math.sqrt(g.eccRod ** 2 - (g.trZ + f[1] - g.ecc) ** 2) + math.sqrt(g.eccRod ** 2 - (g.trZ + f[1] + g.ecc) ** 2)) / 2 - f[0]
    g.shaftX = g.trX - g.shaftBack; g.valveX = g.trX + g.bar * math.cos(s); return g
def rot2(x, z, a): return (x * math.cos(a) - z * math.sin(a), x * math.sin(a) + z * math.cos(a))
def wrist(g, th):
    x, z = g.crank * math.cos(th), -g.crank * math.sin(th); return x + math.sqrt(g.rod ** 2 - (z - g.cylZ) ** 2)
def arm_for(g, u):
    q = g.liftAt / g.bar
    return math.asin(max(-.98, min(.98, (g.trZ + u + (g.valveZ + g.lapArm - g.trZ - u) * q + g.liftLink - g.shaftZ) / g.liftArm)))
def pose(g, th, arm):
    """All pins at crank angle th (0 = front dead centre, + forward) and lifting-arm angle arm. Main-axle origin."""
    from scipy.optimize import fsolve
    ex, ez = g.ecc * math.sin(th), g.ecc * math.cos(th); wx = wrist(g, th)
    f = lambda a: math.hypot(g.trX + rot2(*g.f0, a[0])[0] - ex, g.trZ + rot2(*g.f0, a[0])[1] - ez) - g.eccRod
    ph = float(fsolve(f, [g.ph0 + .4 * math.sin(th)], xtol=1e-12)[0])
    px, pz = g.shaftX + g.liftArm * math.cos(arm), g.shaftZ + g.liftArm * math.sin(arm); q = g.liftAt / g.bar
    def die(u):
        x, z = rot2(g.bar - math.sqrt(g.bar ** 2 - u * u), u, ph); return g.trX + x, g.trZ + z
    def res(w):
        u, be, v = w; D = die(u); T = (v + g.lapArm * math.sin(be), g.valveZ + g.lapArm * math.cos(be))
        F = (v - g.valveArm * math.sin(be), g.valveZ - g.valveArm * math.cos(be)); bx, bz = T[0] - D[0], T[1] - D[1]
        return [math.hypot(bx, bz) - g.bar, math.hypot(F[0] - wx, F[1] - g.cylZ) - g.union, math.hypot(D[0] + q * bx - px, D[1] + q * bz - pz) - g.liftLink]
    u0 = (arm - arm_for(g, 0)) * g.liftArm
    u, be, v = fsolve(res, [u0, -math.asin(max(-.9, min(.9, (wx + g.union - g.valveX) / g.valveArm))), g.valveX], xtol=1e-12)
    D = die(u); T = (v + g.lapArm * math.sin(be), g.valveZ + g.lapArm * math.cos(be)); F = (v - g.valveArm * math.sin(be), g.valveZ - g.valveArm * math.cos(be))
    return NS(u=u, be=be, v=v, ph=ph, wx=wx, E=(ex, ez), D=D, T=T, F=F, C=(v, g.valveZ), P=(px, pz), W=(wx, g.cylZ),
              foot=(g.trX + rot2(*g.f0, ph)[0], g.trZ + rot2(*g.f0, ph)[1]), L=(D[0] + q * (T[0] - D[0]), D[1] + q * (T[1] - D[1])), err=max(map(abs, res((u, be, v)))))
def stops(g):
    """Heights of the die on the link, forward and back, at which the lever must stop. Forward is the setting that gives the published 7 in of valve travel, the same as physics/valvegear.mjs. Back is computed: the die climbs up to 1.3 in as it slips, and its end must stay inside the printed slot."""
    top = lambda u: max(pose(g, i * math.pi / 12, arm_for(g, u)).u for i in range(24)); a, b = 0.0, g.slotUp - g.dieHalf
    for _ in range(12): m = (a + b) / 2; a, b = (m, b) if top(m) + g.dieHalf < g.slotUp - .04 else (a, m)
    return g.fullFwd, a
def centre_v(g):
    a = arm_for(g, g.fullFwd); return (pose(g, 0, a).v + pose(g, math.pi, a).v) / 2
