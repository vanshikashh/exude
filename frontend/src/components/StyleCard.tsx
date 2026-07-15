export default function StyleCard({
  name,
  weight,
  color,
}: {
  name: string;
  weight: number;
  color: string;
}) {
  return (
    <div className="border-t hairline py-4">
      <div className="flex items-center justify-between">
        <span className="font-display text-lg text-paper">{name}</span>
        <span className="font-mono text-sm text-paper/50">{weight}%</span>
      </div>
      <div className="mt-3 h-1.5 w-full rounded-full bg-line">
        <div
          className="h-1.5 rounded-full"
          style={{ width: `${weight}%`, backgroundColor: color }}
        />
      </div>
    </div>
  );
}
