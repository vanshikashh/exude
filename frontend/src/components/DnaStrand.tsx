type Swatch = { hex: string; code: string };

const DEFAULT_SEQUENCE: Swatch[] = [
  { hex: "#C1573F", code: "CLY" },
  { hex: "#B99A5B", code: "GLD" },
  { hex: "#6E7A5E", code: "SGE" },
  { hex: "#3E5062", code: "DNM" },
  { hex: "#F6F4EF", code: "PPR" },
];

export default function DnaStrand({
  sequence = DEFAULT_SEQUENCE,
  size = "md",
  labels = true,
}: {
  sequence?: Swatch[];
  size?: "sm" | "md" | "lg";
  labels?: boolean;
}) {
  const dims = size === "sm" ? "h-3 w-3" : size === "lg" ? "h-7 w-7" : "h-5 w-5";
  return (
    <div className="flex items-end gap-1.5">
      {sequence.map((s, i) => (
        <div key={i} className="flex flex-col items-center gap-1 dna-chip">
          <span
            className={`${dims} rounded-[3px] border border-ink/20 shadow-sm`}
            style={{ backgroundColor: s.hex }}
          />
          {labels && (
            <span className="font-mono text-[9px] tracking-wider text-paper/40">
              {s.code}
            </span>
          )}
        </div>
      ))}
    </div>
  );
}
