"use client";

import { useState } from "react";
import { wardrobeItems, wardrobeCategories } from "@/lib/mockData";

export default function WardrobePage() {
  const [active, setActive] = useState("All");
  const items =
    active === "All"
      ? wardrobeItems
      : wardrobeItems.filter((i) => i.category === active);

  return (
    <div className="mx-auto max-w-6xl px-6 py-16">
      <p className="font-mono text-xs uppercase tracking-widest2 text-paper/50">
        Your closet, catalogued
      </p>
      <h1 className="mt-4 font-display text-4xl text-paper md:text-5xl">
        Wardrobe
      </h1>

      <div className="mt-10 flex flex-wrap gap-2 border-b hairline pb-8">
        {wardrobeCategories.map((c) => (
          <button
            key={c}
            onClick={() => setActive(c)}
            className={`rounded-full border px-4 py-1.5 font-body text-sm transition ${
              active === c
                ? "border-clay text-clay"
                : "hairline text-paper/60 hover:text-paper"
            }`}
          >
            {c}
          </button>
        ))}
      </div>

      <div className="mt-10 grid grid-cols-2 gap-5 sm:grid-cols-3 md:grid-cols-4">
        {items.map((item) => (
          <div
            key={item.id}
            className="group flex flex-col justify-between rounded-lg border hairline p-5"
          >
            <div className="flex h-28 items-center justify-center rounded border border-dashed border-paper/15 font-mono text-[10px] text-paper/25">
              image placeholder
            </div>
            <div className="mt-4">
              <p className="font-body text-sm text-paper">{item.name}</p>
              <div className="mt-2 flex items-center justify-between">
                <span className="font-mono text-[10px] uppercase text-paper/40">
                  {item.category}
                </span>
                <span className="rounded-full bg-line px-2 py-0.5 font-mono text-[10px] text-paper/60">
                  {item.tag}
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>

      {items.length === 0 && (
        <p className="mt-10 font-body text-sm text-paper/40">
          Nothing here yet — upload a few pieces from this category.
        </p>
      )}
    </div>
  );
}
