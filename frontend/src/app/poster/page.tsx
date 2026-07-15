import DnaStrand from "@/components/DnaStrand";
import { colorPalette, styleTitle, aestheticTags } from "@/lib/mockData";

export default function PosterPage() {
  const topTags = aestheticTags.slice(0, 3);

  return (
    <div className="mx-auto max-w-5xl px-6 py-16">
      <p className="font-mono text-xs uppercase tracking-widest2 text-paper/50">
        Editorial poster
      </p>
      <h1 className="mt-4 font-display text-4xl text-paper md:text-5xl">
        Share your Exude
      </h1>

      {/* Poster canvas */}
      <div className="mt-12 border hairline bg-[#0F0F15] p-10 md:p-14">
        <div className="flex items-start justify-between">
          <span className="font-mono text-xs uppercase tracking-widest2 text-paper/40">
            No. 001 / Exude
          </span>
          <DnaStrand size="sm" />
        </div>

        <h2 className="mt-10 font-display text-6xl italic text-paper md:text-8xl">
          {styleTitle}
        </h2>

        <div className="mt-4 flex flex-wrap gap-x-6 gap-y-2">
          {topTags.map((t) => (
            <span key={t.name} className="font-mono text-sm text-paper/50">
              {t.name} — {t.weight}%
            </span>
          ))}
        </div>

        {/* Collage */}
        <div className="mt-12 grid grid-cols-4 gap-3">
          <div className="col-span-2 row-span-2 flex h-64 items-center justify-center border border-dashed border-paper/15 font-mono text-[10px] text-paper/25">
            outfit collage
          </div>
          <div className="flex h-30 items-center justify-center border border-dashed border-paper/15 font-mono text-[10px] text-paper/25">
            look 02
          </div>
          <div className="flex h-30 items-center justify-center border border-dashed border-paper/15 font-mono text-[10px] text-paper/25">
            look 03
          </div>
          <div className="col-span-2 flex h-30 items-center justify-center border border-dashed border-paper/15 font-mono text-[10px] text-paper/25">
            wardrobe detail
          </div>
        </div>

        {/* Palette strip */}
        <div className="mt-10 flex gap-2 border-t hairline pt-6">
          {colorPalette.map((c) => (
            <div
              key={c.hex}
              className="h-10 flex-1"
              style={{ backgroundColor: c.hex }}
              title={c.name}
            />
          ))}
        </div>

        <div className="mt-8 flex items-center justify-between">
          <span className="font-display text-sm italic text-paper/50">
            exude.app
          </span>
          <span className="font-mono text-[10px] text-paper/30">
            generated from 24 uploads
          </span>
        </div>
      </div>

      <div className="mt-10 flex justify-end gap-4">
        <button className="rounded-full border hairline px-6 py-3 font-body text-sm text-paper/80 transition hover:border-paper/50">
          Download PNG
        </button>
        <button className="rounded-full bg-clay px-6 py-3 font-body text-sm font-medium text-paper transition hover:bg-clay/90">
          Share poster
        </button>
      </div>
    </div>
  );
}
