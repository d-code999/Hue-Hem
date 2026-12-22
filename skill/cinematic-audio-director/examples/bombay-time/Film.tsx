// Every move reads timing.json, so re-recording the voice re-times the film. Needs remotion and @remotion/google-fonts.
import React from "react"
import { AbsoluteFill, Composition, Easing, interpolate, registerRoot, useCurrentFrame } from "remotion"
import { loadFont } from "@remotion/google-fonts/BricolageGrotesque"
import timing from "./timing.json"

const { fontFamily } = loadFont("normal", { weights: ["500", "800"], subsets: ["latin"] })
const FPS = 30
const line = (id: string) => timing.lines.find((l) => l.id === id)!
const word = (id: string, w: string) =>
  line(id).words.find((x) => x.w.toLowerCase().replace(/[^\p{L}\p{N}-]/gu, "") === w.toLowerCase())!.start
const ease = Easing.inOut(Easing.cubic)
const ramp = (t: number, a: number, b: number, from = 0, to = 1, e = ease) =>
  interpolate(t, [a, b], [from, to], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e })

const INK = "#0d2436", FACE = "#f6ead2", TEAL = "#2f8f8a", HERO = "#ff7431"
const COLS = 9, ROWS = 5, GAP = 460, HX = 5, HY = 2
const T = {
  back: line("l03").start - 0.35, wide: line("l04").start, look: line("l05").start, no: word("l06", "no"),
  push: line("l07").start, left: word("l09", "left"), years: line("l10").start, last: line("l11").start, bell: word("l11", "grudge") + 0.35,
}
// Minutes Bombay runs behind: late from the start, in step for the flashback, late again on "no", and level after the bell.
const lag = (t: number) =>
  39 * (t < T.no ? 1 - ramp(t, T.back, T.back + 0.6) : ramp(t, T.no, T.no + 0.45, 0, 1, Easing.out(Easing.back(1.4))) - ramp(t, T.bell, T.bell + 1.3))

const Clock: React.FC<{ minutes: number; hero?: boolean; ghost?: number; glow?: number }> = ({ minutes, hero, ghost = 0, glow = 0 }) => {
  const m = minutes * 6, h = minutes / 2, wedge = ghost * 6
  const p = (deg: number, r: number) => [Math.sin((deg * Math.PI) / 180) * r, -Math.cos((deg * Math.PI) / 180) * r]
  const [x1, y1] = p(m, 142), [x2, y2] = p(m + wedge, 142)
  return (
    <svg viewBox="-200 -200 400 400" width={400} height={400} style={{ overflow: "visible" }}>
      {hero && <circle r={196 + glow * 16} fill={HERO} opacity={glow * 0.35} />}
      <circle r={184} fill={hero && glow > 0.05 ? HERO : TEAL} />
      <circle r={164} fill={FACE} />
      {ghost > 0.2 && <path d={`M0 0L${x1} ${y1}A142 142 0 ${wedge > 180 ? 1 : 0} 1 ${x2} ${y2}Z`} fill={HERO} opacity={0.32} />}
      {Array.from({ length: 12 }, (_, i) => (
        <line key={i} x1={0} x2={0} y1={-152} y2={i % 3 ? -138 : -124} stroke={INK} strokeWidth={i % 3 ? 5 : 10} transform={`rotate(${i * 30})`} />
      ))}
      {ghost > 0.2 && <line y1={0} y2={-132} stroke={TEAL} strokeWidth={7} strokeDasharray="13 9" transform={`rotate(${m + wedge})`} />}
      <line y1={16} y2={-82} stroke={INK} strokeWidth={15} strokeLinecap="round" transform={`rotate(${h})`} />
      <line y1={22} y2={-132} stroke={hero && glow > 0.05 ? HERO : INK} strokeWidth={10} strokeLinecap="round" transform={`rotate(${m})`} />
      <circle r={13} fill={INK} />
    </svg>
  )
}

const Film: React.FC = () => {
  const t = useCurrentFrame() / FPS
  const cx = (HX - (COLS - 1) / 2) * GAP, cy = (HY - (ROWS - 1) / 2) * GAP
  // [time, x, y, zoom]: one move from the first frame to the last
  const keys: [number, number, number, number][] = [
    [0, cx, cy, 1.55], [T.back - 0.6, cx, cy, 1.85], [T.back + 0.5, cx - 330, cy, 1.25], [T.wide - 0.6, cx - 330, cy, 1.2], [T.wide + 1.2, 0, 0, 0.62], [T.look - 0.2, 0, 0, 0.47], [T.no - 0.1, cx, cy, 1.25],
    [T.push, cx, cy, 1.32], [line("l08").end, cx - 260, cy, 0.8], [T.left, 0, 0, 0.5], [T.years + 1.5, cx - 330, cy, 0.95], [T.last, cx - 330, cy, 1.0],
    [T.last + 2, cx, cy, 1.6], [T.bell + 0.3, cx, cy, 1.66], [timing.duration, 0, 0, 0.5],
  ]
  const cam = (k: 1 | 2 | 3) => interpolate(t, keys.map((q) => q[0]), keys.map((q) => q[k]), { easing: ease, extrapolateRight: "clamp" })
  const now = 605 + t * 1.5, L = lag(t)
  const glow = Math.max(1 - ramp(t, T.back, T.back + 0.5), ramp(t, T.look + 0.6, T.look + 1.4))
  const dawn = ramp(t, T.left, T.left + 2)
  const active = timing.lines.find((l) => t >= l.start - 0.05 && t < l.end + Math.min(l.pause_after * 0.6, 0.7))
  const year = Math.min(1950, Math.floor(ramp(t, T.years + 0.2, line("l10").end - 0.4, 1906, 1950.99)))
  const date = ramp(t, line("l03").start, line("l03").start + 0.4) - ramp(t, T.wide - 0.4, T.wide)
  const count = ramp(t, T.years, T.years + 0.4) - ramp(t, T.last - 0.4, T.last)
  const shown = active?.text.split(" ") ?? []
  const spokenShare = active ? (t - active.start) / (active.end - active.start) : 0
  return (
    <AbsoluteFill style={{ fontFamily, background: `radial-gradient(circle at 50% 38%, ${dawn > 0 ? `color-mix(in srgb, #b9573a ${dawn * 100}%, #24597a)` : "#24597a"}, ${INK} 78%)` }}>
      <AbsoluteFill style={{ transform: `translateY(-70px) scale(${cam(3)}) translate(${-cam(1)}px, ${-cam(2)}px)` }}>
        {Array.from({ length: COLS * ROWS }, (_, i) => {
          const x = i % COLS, y = Math.floor(i / COLS), hero = x === HX && y === HY
          const far = Math.hypot(x - HX, y - HY)
          // The rest of the country appears in the flashback, rippling out from Bombay.
          const inn = hero ? 1 : ramp(t, T.wide - 0.7 + far * 0.09, T.wide - 0.2 + far * 0.09) * (1 - count * 0.86)
          return (
            <div key={i} style={{ position: "absolute", left: 960 - 200 + (x - (COLS - 1) / 2) * GAP, top: 540 - 200 + (y - (ROWS - 1) / 2) * GAP, opacity: inn, transform: `scale(${0.7 + inn * 0.3})` }}>
              <Clock minutes={now - (hero ? L : 0)} hero={hero} ghost={hero ? L : 0} glow={hero ? glow : 0} />
            </div>
          )
        })}
      </AbsoluteFill>
      <AbsoluteFill style={{ background: `linear-gradient(transparent 62%, ${INK}ee 86%)` }} />
      <div style={{ position: "absolute", left: 120, top: 330, color: FACE, fontWeight: 800, fontSize: 170, lineHeight: 0.95, opacity: date, textShadow: `0 0 60px ${INK}, 0 0 24px ${INK}` }}>1 January<br />1906</div>
      <div style={{ position: "absolute", left: 120, top: 300, color: FACE, fontWeight: 800, fontSize: 300, opacity: count, fontVariantNumeric: "tabular-nums", textShadow: `0 0 60px ${INK}` }}>{year}{year === 1950 ? "s" : ""}</div>
      {active && (
        <div style={{ position: "absolute", left: 200, right: 200, bottom: 92, textAlign: "center", color: FACE, fontWeight: 800, fontSize: active.text.length < 16 ? 118 : 62, lineHeight: 1.12, textWrap: "balance" }}>
          {shown.map((w, i) => {
            const share = active.text.split(" ").slice(0, i).join(" ").length / active.text.length
            const spoken = active.words.length === shown.length ? t >= active.words[i].start - 0.04 : spokenShare >= share
            return <span key={i} style={{ opacity: spoken ? 1 : 0.38, color: /^(39|no\.|purpose\.|grudge\.)$/.test(w) && spoken ? HERO : FACE }}>{w} </span>
          })}
        </div>
      )}
    </AbsoluteFill>
  )
}

registerRoot(() => <Composition id="BombayTime" component={Film} fps={FPS} width={1920} height={1080} durationInFrames={Math.round(timing.duration * FPS)} />)
