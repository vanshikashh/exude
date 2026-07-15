import OutfitCard from "@/components/OutfitCard";
import { recommendations } from "@/lib/mockData";

export default function RecommendationsPage() {
  return (
    <div className="mx-auto max-w-6xl px-6 py-16">
      <p className="font-mono text-xs uppercase tracking-widest2 text-paper/50">
        Built from what you own
      </p>
      <h1 className="mt-4 font-display text-4xl text-paper md:text-5xl">
        Recommended outfits
      </h1>
      <p className="mt-4 max-w-lg font-body text-paper/60">
        Combinations pulled from your wardrobe, ranked against your Exude.
      </p>

      <div className="mt-12 grid gap-6 sm:grid-cols-2">
        {recommendations.map((r) => (
          <OutfitCard key={r.id} {...r} />
        ))}
      </div>
    </div>
  );
}
