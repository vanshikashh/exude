# Exude — Frontend

Next.js 15 + TypeScript + Tailwind CSS. Product shell only — all data is
mocked from `src/lib/mockData.ts` until the backend and ML layer are wired in.

## Run locally

```bash
cd frontend
npm install
npm run dev
```

Visit http://localhost:3000

## Pages

| Route              | Purpose                                   |
|---------------------|--------------------------------------------|
| `/`                 | Landing page                               |
| `/upload`           | Upload outfits, wardrobe, inspiration      |
| `/wardrobe`         | Wardrobe gallery with category filters     |
| `/dashboard`        | Style Profile Dashboard                    |
| `/recommendations`  | Recommended outfits                        |
| `/poster`           | Editorial style poster preview             |

## Design tokens

Defined in `tailwind.config.ts`: `ink` (ground), `paper`, `clay` (primary
accent), `gold`, `sage`, `denim`. Display face is Fraunces, body is Inter,
data/labels use IBM Plex Mono. The recurring "DNA strand" swatch component
(`src/components/DnaStrand.tsx`) is the brand's signature mark.
