"use client";

import { useCallback, useRef, useState } from "react";

export default function ImageUploader({
  label,
  hint,
  accentHex = "#C1573F",
}: {
  label: string;
  hint: string;
  accentHex?: string;
}) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [fileNames, setFileNames] = useState<string[]>([]);
  const [isDragging, setIsDragging] = useState(false);

  const handleFiles = useCallback((files: FileList | null) => {
    if (!files) return;
    setFileNames(Array.from(files).map((f) => f.name));
  }, []);

  return (
    <div
      onDragOver={(e) => {
        e.preventDefault();
        setIsDragging(true);
      }}
      onDragLeave={() => setIsDragging(false)}
      onDrop={(e) => {
        e.preventDefault();
        setIsDragging(false);
        handleFiles(e.dataTransfer.files);
      }}
      onClick={() => inputRef.current?.click()}
      className={`group cursor-pointer rounded-lg border p-8 transition ${
        isDragging ? "border-clay bg-clay/5" : "border-line hover:border-paper/30"
      }`}
      style={{ borderColor: isDragging ? accentHex : undefined }}
    >
      <input
        ref={inputRef}
        type="file"
        multiple
        accept="image/*"
        className="hidden"
        onChange={(e) => handleFiles(e.target.files)}
      />
      <div className="flex items-start justify-between">
        <div>
          <h3 className="font-display text-xl text-paper">{label}</h3>
          <p className="mt-2 max-w-xs font-body text-sm text-paper/50">{hint}</p>
        </div>
        <span
          className="flex h-10 w-10 shrink-0 items-center justify-center rounded-full border font-mono text-lg text-paper/60 transition group-hover:text-paper"
          style={{ borderColor: accentHex + "55" }}
        >
          +
        </span>
      </div>

      {fileNames.length > 0 ? (
        <ul className="mt-6 space-y-1 border-t hairline pt-4">
          {fileNames.map((name) => (
            <li key={name} className="font-mono text-xs text-paper/60">
              {name}
            </li>
          ))}
        </ul>
      ) : (
        <p className="mt-6 border-t hairline pt-4 font-mono text-xs text-paper/30">
          drag &amp; drop, or click to browse
        </p>
      )}
    </div>
  );
}
