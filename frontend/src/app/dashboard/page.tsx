import DnaStrand from "@/components/DnaStrand";
import StyleCard from "@/components/StyleCard";
import ColorPalette from "@/components/ColorPalette";
import {
  aestheticTags,
  colorPalette,
  silhouettes,
  materials,
  exudeScore,
  styleTitle,
} from "@/lib/mockData";

export default function DashboardPage() {
  return (
    <div className="mx-auto max-w-6xl px-6 py-16">
      <div className="flex flex-col justify-between gap-8 border-b hairline pb-10 md:flex-row md:items-end">
        <div>
          <p className="font-mono text-xs uppercase tracking-widest2 text-paper/50">
            Style profile
          </p>
          <h1 className="mt-4 font-display text-4xl text-paper md:text-5xl">
            {styleTitle}
          </h1>
          <p className="mt-3 max-w-md font-body text-sm text-paper/60">
            Built from your uploaded outfits, wardrobe and saved inspiration.
          </p>
        </div>
        <div className="flex items-center gap-4">
          <div className="text-right">
            <p className="font-mono text-4xl text-clay">{exudeScore}</p>
            <p className="font-mono text-[10px] uppercase tracking-wide text-paper/40">
              Exude score
            </p>
          </div>
          <DnaStrand size="lg" labels={false} />
        </div>
      </div>

      <div className="mt-12 grid gap-12 md:grid-cols-2">
        <section>
          <h2 className="font-display text-2xl text-paper">Aesthetic tags</h2>
          <div className="mt-4">
            {aestheticTags.map((t) => (
              <StyleCard key={t.name} {...t} />
            ))}
          </div>
        </section>

        <section>
          <h2 className="font-display text-2xl text-paper">Colour palette</h2>
          <div className="mt-6">
            <ColorPalette palette={colorPalette} />
          </div>

          <h2 className="mt-10 font-display text-2xl text-paper">
            Favourite silhouettes
          </h2>
          <ul className="mt-4 space-y-2">
            {silhouettes.map((s) => (
              <li
                key={s}
                className="border-t hairline py-2 font-body text-sm text-paper/70"
              >
                {s}
              </li>
            ))}
          </ul>

          <h2 className="mt-10 font-display text-2xl text-paper">
            Favourite materials
          </h2>
          <div className="mt-4 flex flex-wrap gap-2">
            {materials.map((m) => (
              <span
                key={m}
                className="rounded-full border hairline px-3 py-1 font-mono text-xs text-paper/70"
              >
                {m}
              </span>
            ))}
          </div>
        </section>
      </div>

      <div className="mt-16 flex items-center justify-between border-t hairline pt-8">
        <p className="font-mono text-xs text-paper/30">
          scores and tags are placeholder values — ML layer pending
        </p>
        <a
          href="/poster"
          className="rounded-full bg-clay px-6 py-3 font-body text-sm font-medium text-paper transition hover:bg-clay/90"
        >
          Generate my poster
        </a>
      </div>
    </div>
  );
}
