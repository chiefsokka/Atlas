"use client";

/** Subject-colored circular progress ring — part of the signature design system. */
export function ProgressRing({
  value,
  color,
  size = 56,
  strokeWidth = 5,
  label,
}: {
  value: number; // 0–100
  color?: string;
  size?: number;
  strokeWidth?: number;
  label?: string;
}) {
  const radius = (size - strokeWidth) / 2;
  const circumference = 2 * Math.PI * radius;
  const clamped = Math.max(0, Math.min(100, value));
  const offset = circumference - (clamped / 100) * circumference;

  return (
    <div className="relative inline-flex items-center justify-center" role="img" aria-label={label ?? `${clamped}% complete`}>
      <svg width={size} height={size} className="-rotate-90">
        <circle cx={size / 2} cy={size / 2} r={radius} fill="none" stroke="currentColor" strokeWidth={strokeWidth} className="text-border" />
        <circle
          cx={size / 2}
          cy={size / 2}
          r={radius}
          fill="none"
          stroke={color}
          strokeWidth={strokeWidth}
          strokeDasharray={circumference}
          strokeDashoffset={offset}
          strokeLinecap="round"
          style={{ transition: "stroke-dashoffset 0.6s ease", ...(color ? {} : { stroke: "rgb(var(--color-accent))" }) }}
        />
      </svg>
      <span className="absolute font-mono text-xs font-semibold text-text-primary">{clamped}%</span>
    </div>
  );
}
