export default function ColorPalette({
  palette,
}: {
  palette: { hex: string; name: string }[];
}) {
  return (
    <div className="grid grid-cols-2 gap-3 sm:grid-cols-5">
      {palette.map((c) => (
        <div key={c.hex} className="flex flex-col gap-2">
          <div
            className="h-16 w-full rounded-sm border border-paper/10"
            style={{ backgroundColor: c.hex }}
          />
          <div>
            <p className="font-body text-xs text-paper/80">{c.name}</p>
            <p className="font-mono text-[10px] text-paper/40">{c.hex}</p>
          </div>
        </div>
      ))}
    </div>
  );
}
