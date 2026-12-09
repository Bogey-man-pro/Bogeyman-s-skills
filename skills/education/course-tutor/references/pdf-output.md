# PDF Output Requirements

Use this workflow whenever Course Tutor completes a requested courseware-learning scope.

## Goal

Create a polished, reviewable study handout that mirrors the organized teaching content while preserving the courseware as the primary source.

The PDF must render formulas, symbols, CJK text, images, diagrams, tables, and page references correctly.

## Default content structure

Adapt to the scope, but usually include:

1. Title and source scope
2. Learning goals
3. Knowledge map or concept structure
4. Prerequisites when relevant
5. Organized module explanations
6. Formula / theorem / mechanism index when useful
7. Important source figures, diagrams, tables, or page excerpts when they materially aid learning
8. Key connections and takeaways
9. Source locations for major concepts
10. Clearly labeled supplemental explanation, external material, or verification results when present

For long material covered across several turns, the per-turn PDF should cover the completed scope of that turn. After the full designated material is completed, create a cumulative final PDF.

## Formula rendering

- Preserve the notation used by the courseware.
- Prefer real typeset mathematics rather than screenshots or plain-text approximations.
- For formula-heavy or multilingual material, prefer LaTeX/XeLaTeX when practical.
- Use display equations for important formulas and inline math for short symbolic references.
- Keep equation conditions, assumptions, sign conventions, units, and symbol definitions near the equation they belong to.
- Never replace an unsupported source formula with a model-corrected version. If a formula is being independently checked, label the check separately.
- Inspect the final rendered PDF to confirm that subscripts, superscripts, Greek letters, radicals, matrices, fractions, integrals, summations, vectors, and special symbols are intact.

## CJK and font handling

- Use an installed CJK-capable font when Chinese, Japanese, or Korean text is present.
- Do not package or share font files.
- Prefer XeLaTeX or another Unicode-safe pipeline when a document mixes CJK text with mathematics.
- Confirm that no characters render as tofu boxes, black squares, missing glyphs, or replacement symbols.

## Image and diagram handling

- Prefer source images, source page renders, or extracted/cropped figures from the designated courseware.
- Preserve aspect ratio. Never stretch figures to fill a box.
- Keep text inside diagrams readable at normal zoom.
- Use enough resolution that labels and axes remain legible in the final PDF.
- Crop excessive margins when useful, but do not crop away legends, labels, units, annotations, or relevant context.
- Add a short caption with the source page/section when available.
- If a supplemental diagram is created because the source lacks a necessary visual, label it as supplemental rather than source-derived.
- Do not use a generated replacement for an existing courseware diagram when the original can be included clearly.

## Layout rules

- Use a readable document hierarchy with clear headings and consistent spacing.
- Keep formulas and their explanations together where possible.
- Keep figure captions with their figures.
- Avoid splitting small tables or compact diagrams across pages.
- Avoid large blank gaps caused by poor page breaks.
- Use tables only when they improve comprehension; allow cell text to wrap and never force fixed row heights that clip content.
- Do not reduce text to an uncomfortably small size merely to fit more content on a page.

## Source provenance

Keep the same provenance distinctions used in the teaching response:

- **From the courseware**
- **Supplemental explanation**
- **External source**
- **Verification**

Do not make web-sourced or model-generated content look like it came from the courseware.

## Creation pipeline

Use the dedicated PDF skill when available and follow its render-verify loop.

A strong default for formula-heavy study handouts is:

1. Author the handout in LaTeX with XeLaTeX when multilingual text or substantial mathematics is present.
2. Include source images as image assets with preserved aspect ratio.
3. Compile to PDF.
4. Render every PDF page to images at about 180-200 DPI.
5. Inspect every rendered page.
6. Fix all visual defects and repeat the render check until clean.

For material better suited to another authoring format, an alternate PDF pipeline is acceptable, but the same render-and-inspect quality standard still applies.

## Required visual QA

Before delivery, visually inspect the rendered pages and verify:

- no clipped text;
- no overlapping elements;
- no missing or broken glyphs;
- no black squares or placeholder symbols;
- no formulas running outside margins;
- no formula line-break corruption;
- no stretched, blurry, cropped, or unreadable important images;
- no detached captions;
- no tables with truncated rows or columns;
- no awkward or misleading page breaks;
- no source labels or page references attached to the wrong content.

Do not merely assume successful compilation means successful rendering.

## Delivery

The final user-facing response must include a direct link to the generated PDF artifact.

Do not expose temporary source files, render folders, extracted image directories, or font files unless the user specifically asks for an editable source and it is safe to share.
