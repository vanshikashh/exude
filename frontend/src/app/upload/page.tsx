import ImageUploader from "@/components/ImageUploader";

export default function UploadPage() {
  return (
    <div className="mx-auto max-w-5xl px-6 py-16">
      <p className="font-mono text-xs uppercase tracking-widest2 text-paper/50">
        Step 1
      </p>
      <h1 className="mt-4 font-display text-4xl text-paper md:text-5xl">
        Feed it what you actually wear.
      </h1>
      <p className="mt-4 max-w-lg font-body text-paper/60">
        The more honest the upload, the sharper the profile. Old outfit photos
        and un-flattering closet shots are more useful than a curated few.
      </p>

      <div className="mt-14 grid gap-6 md:grid-cols-3">
        <ImageUploader
          label="Outfits worn"
          hint="Mirror selfies, going-out photos, whatever you've got."
          accentHex="#C1573F"
        />
        <ImageUploader
          label="Wardrobe pieces"
          hint="Flat lays or hanger shots of things you own."
          accentHex="#6E7A5E"
        />
        <ImageUploader
          label="Inspiration"
          hint="Pinterest saves, screenshots, editorial tears."
          accentHex="#B99A5B"
        />
      </div>

      <div className="mt-14 flex items-center justify-between border-t hairline pt-8">
        <p className="font-mono text-xs text-paper/30">
          uploads are stored as placeholders in this prototype
        </p>
        <a
          href="/dashboard"
          className="rounded-full bg-clay px-6 py-3 font-body text-sm font-medium text-paper transition hover:bg-clay/90"
        >
          Generate my Exude
        </a>
      </div>
    </div>
  );
}
