# Branding & Theme Guide: AptixVoice

**Brand Name:** AptixVoice  
**Brand Archetype:** The Magician / The Sage (Intelligent, effortless, transformative, authoritative)  
**Core Vibe:** Premium, B2B Enterprise, Trustworthy, Modern (Linear/Vercel aesthetic).

---

## 1. Typography
To maintain a high-end, highly legible interface, we rely on a dual-font system.

*   **Primary Font (UI, Headings, Body):** `Inter` or `Geist`. 
    *   *Why:* Clean, geometric, incredibly readable at small sizes (crucial for dense data dashboards).
*   **Secondary Font (Transcripts, Phone Numbers, SIDs, Code):** `Geist Mono` or `JetBrains Mono`.
    *   *Why:* Makes technical data, phone numbers (+1 555...), and call transcripts look structured and distinct from normal UI text.

---

## 2. Color Palette (Tailwind CSS Variables)

AptixVoice uses a high-contrast dark mode by default, leaning into deep grays (Zinc) with a vibrant, trustworthy primary color.

### Base Colors (The Canvas)
*   **Background (Dark):** `Zinc-950` (`#09090b`) - Deep, immersive dark background.
*   **Surface/Cards (Dark):** `Zinc-900` (`#18181b`) - Slightly elevated for panels and cards.
*   **Borders:** `Zinc-800` (`#27272a`) - Very subtle, thin borders to separate content without clutter.
*   **Text Primary:** `Zinc-50` (`#fafafa`)
*   **Text Muted:** `Zinc-400` (`#a1a1aa`)

### Brand Colors (The Accents)
*   **Primary Brand Color (Electric Indigo):** `Indigo-600` (`#4f46e5`).
    *   *Usage:* Primary call-to-action buttons (e.g., "Launch Campaign"), active states, checkboxes. Represents technology, intelligence, and trust.
*   **Primary Hover:** `Indigo-500` (`#6366f1`).

### Semantic Colors (Status Indicators)
Voice operations require instant status recognition.
*   **Success (Call Connected / Active Agent):** `Emerald-500` (`#10b981`).
*   **Warning (Voicemail / Paused):** `Amber-500` (`#f59e0b`).
*   **Destructive (Call Failed / Hangup / Delete):** `Rose-500` (`#f43f5e`).

---

## 3. UI/UX Theming Principles
*   **Border Radius:** Use medium border radii (`rounded-md` or `0.375rem` to `0.5rem`). It shouldn't be overly pill-shaped (too playful) or completely square (too harsh).
*   **Shadows:** In dark mode, rely on subtle borders rather than heavy drop shadows. In light mode, use very soft, diffused shadows (`shadow-sm`, `shadow-md`).
*   **Glassmorphism:** Use `backdrop-blur-md` mixed with semi-transparent backgrounds (`bg-zinc-950/80`) for sticky headers or floating navigation bars to give a sense of depth.

---

## 4. Logo Concept
*   **Icon:** A minimalist representation of a sound wave merging with a data chart (bar graph). 
*   **Typography:** "Aptix" in bold, "Voice" in a lighter weight (e.g., **Aptix**Voice).