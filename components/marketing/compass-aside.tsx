import { ChartedBackdrop } from "@/components/shared/charted-backdrop";
import { Mascot, type MascotPose } from "@/components/shared/mascot";

/**
 * The left-hand panel of the sign-in, sign-up and onboarding pages: the charted landscape in fog, a brass dial whose
 * needle swings to the current step, and one line in the display serif. Same world as the landing page.
 */
export function CompassAside({ eyebrow, title, text, step = 0, steps = 1, pose = "wave" }: { eyebrow: string; title: string; text: string; step?: number; steps?: number; pose?: MascotPose }) {
  const angle = steps > 1 ? -60 + (step / (steps - 1)) * 120 : 28;
  return (
    <aside className="cu-aside">
      <ChartedBackdrop strength={1.2} />
      <span className="cu-aside-brand">Atlas</span>
      <div className="cu-aside-dial" aria-hidden>
        <svg viewBox="0 0 200 200">
          <circle cx="100" cy="100" r="96" className="r1" /><circle cx="100" cy="100" r="82" className="r2" /><circle cx="100" cy="100" r="46" className="r2" />
          {Array.from({ length: 72 }, (_, i) => (<line key={i} x1="100" y1={i % 6 ? 9 : 5} x2="100" y2={i % 6 ? 14 : 18} transform={`rotate(${i * 5} 100 100)`} className={i % 6 ? "t1" : "t2"} />))}
          <g className="needle" style={{ transform: `rotate(${angle}deg)` }}><path d="M100 26 L108 100 L100 174 L92 100 Z" className="n2" /><path d="M100 26 L108 100 L92 100 Z" className="n1" /><circle cx="100" cy="100" r="5" className="pin" /></g>
        </svg>
      </div>
      <div className="cu-aside-copy">
        <Mascot pose={pose} float className="mb-5 w-20" />
        <p className="cu-eyebrow"><span>{eyebrow}</span></p>
        <p className="cu-aside-title">{title}</p>
        <p className="cu-aside-text">{text}</p>
      </div>
    </aside>
  );
}
