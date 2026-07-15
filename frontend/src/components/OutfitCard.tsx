export default function OutfitCard({
  title,
  occasion,
  pieces,
  matchScore,
}: {
  title: string;
  occasion: string;
  pieces: string[];
  matchScore: number;
}) {
  return (
    <div className="flex flex-col justify-between rounded-lg border hairline p-6 transition hover:border-paper/30">
      <div>
        <div className="flex items-start justify-between gap-4">
          <h3 className="font-display text-xl text-paper">{title}</h3>
          <span className="font-mono text-xs text-clay">{matchScore}% match</span>
        </div>
        <p className="mt-1 font-mono text-xs uppercase tracking-wide text-paper/40">
          {occasion}
        </p>
        <ul className="mt-5 space-y-1.5">
          {pieces.map((p) => (
            <li key={p} className="font-body text-sm text-paper/70">
              — {p}
            </li>
          ))}
        </ul>
      </div>
      <button className="mt-6 self-start rounded-full border hairline px-4 py-2 font-body text-xs text-paper/70 transition hover:border-clay hover:text-clay">
        Save outfit
      </button>
    </div>
  );
}
