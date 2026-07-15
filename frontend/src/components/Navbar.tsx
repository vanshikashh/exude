import Link from "next/link";
import DnaStrand from "./DnaStrand";

const LINKS = [
  { href: "/upload", label: "Upload" },
  { href: "/wardrobe", label: "Wardrobe" },
  { href: "/dashboard", label: "Style Profile" },
  { href: "/recommendations", label: "Recommendations" },
  { href: "/poster", label: "Poster" },
];

export default function Navbar() {
  return (
    <header className="fixed top-0 left-0 right-0 z-50 border-b hairline bg-ink/90 backdrop-blur-md">
      <nav className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
        <Link href="/" className="flex items-center gap-3">
          <DnaStrand size="sm" labels={false} />
          <span className="font-display text-lg tracking-tight text-paper">
            Exude
          </span>
        </Link>
        <div className="hidden gap-8 md:flex">
          {LINKS.map((l) => (
            <Link
              key={l.href}
              href={l.href}
              className="font-body text-sm text-paper/70 transition hover:text-paper"
            >
              {l.label}
            </Link>
          ))}
        </div>
        <Link
          href="/upload"
          className="rounded-full border hairline px-4 py-1.5 font-body text-sm text-paper transition hover:border-clay hover:text-clay"
        >
          Get your Exude
        </Link>
      </nav>
    </header>
  );
}
