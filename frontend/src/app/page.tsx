import Link from "next/link";
import DnaStrand from "@/components/DnaStrand";
import { colorPalette } from "@/lib/mockData";

const STEPS = [
  {
    n: "01",
    title: "Upload",
    body: "Outfits you've actually worn, pieces sitting in your closet, and the Pinterest boards you keep going back to.",
  },
  {
    n: "02",
    title: "Decode",
    body: "We read the pattern underneath — the cuts, colours and fabrics you reach for without thinking about it.",
  },
  {
    n: "03",
    title: "Generate",
    body: "A style profile, an editorial poster, and outfit ideas pulled from what you already own.",
  },
];

export default function LandingPage() {
  return (
    <div className="bg-ink">
      {/* Hero */}
      <section className="relative mx-auto max-w-7xl overflow-hidden px-6 pb-24 pt-20 md:pt-28">
        <p className="font-mono text-xs uppercase tracking-widest2 text-paper/50">
          A fashion identity system
        </p>
        <h1 className="mt-6 max-w-3xl font-display text-5xl leading-[1.05] text-paper md:text-7xl">
          Your closet already knows{" "}
          <span className="italic text-clay">who you are.</span>
        </h1>
        <p className="mt-6 max-w-xl font-body text-lg text-paper/70">
          Exude reads what you wear, what you own, and what you save —
          then turns it into a personal style profile you can actually use:
          a palette, a set of silhouettes, and outfits built from your own wardrobe.
        </p>
        <div className="mt-10 flex flex-wrap items-center gap-4">
          <Link
            href="/upload"
            className="rounded-full bg-clay px-7 py-3 font-body text-sm font-medium text-paper transition hover:bg-clay/90"
          >
            Build my Exude
          </Link>
          <Link
            href="/dashboard"
            className="rounded-full border hairline px-7 py-3 font-body text-sm text-paper/80 transition hover:border-paper/50"
          >
            See a sample profile
          </Link>
        </div>

        <div className="mt-16 flex items-center gap-4 border-t hairline pt-8">
          <DnaStrand />
          <span className="font-mono text-xs text-paper/40">
            sample sequence — burnt clay / antique gold / dried sage / bone
          </span>
        </div>
      </section>

      {/* Explanation */}
      <section className="border-t hairline bg-[#101017] px-6 py-24">
        <div className="mx-auto max-w-7xl">
          <h2 className="max-w-lg font-display text-3xl text-paper md:text-4xl">
            Three uploads. One profile that keeps working for you.
          </h2>
          <div className="mt-14 grid gap-10 md:grid-cols-3">
            {STEPS.map((s) => (
              <div key={s.n} className="border-t hairline pt-6">
                <span className="font-mono text-sm text-clay">{s.n}</span>
                <h3 className="mt-3 font-display text-2xl text-paper">
                  {s.title}
                </h3>
                <p className="mt-3 font-body text-sm leading-relaxed text-paper/60">
                  {s.body}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Palette teaser */}
      <section className="px-6 py-24">
        <div className="mx-auto max-w-7xl">
          <div className="flex flex-col items-start justify-between gap-10 border-t hairline pt-12 md:flex-row md:items-end">
            <div>
              <p className="font-mono text-xs uppercase tracking-widest2 text-paper/50">
                Not a mood board. A measurement.
              </p>
              <h2 className="mt-4 max-w-md font-display text-3xl text-paper">
                Every profile is built from pieces you actually wear.
              </h2>
            </div>
            <div className="flex gap-3">
              {colorPalette.map((c) => (
                <div key={c.hex} className="flex flex-col items-center gap-2">
                  <div
                    className="h-14 w-14 rounded-sm border border-paper/10"
                    style={{ backgroundColor: c.hex }}
                  />
                  <span className="font-mono text-[10px] text-paper/40">
                    {c.hex}
                  </span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      <footer className="border-t hairline px-6 py-10">
        <div className="mx-auto flex max-w-7xl items-center justify-between">
          <span className="font-display text-sm text-paper/50">Exude</span>
          <span className="font-mono text-xs text-paper/30">
            prototype — ML layer coming later
          </span>
        </div>
      </footer>
    </div>
  );
}
