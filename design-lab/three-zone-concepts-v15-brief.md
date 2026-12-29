# NESCALIBUR — Visual Study 15

**Purpose:** implement the selected PLATE direction as the sole composition, with the requested brand and photographic assets, aligned section headings, and live opacity controls. This is a separate preview page; production files are untouched.

## What it is

The approved paragraph is preserved verbatim:

> NESCALIBUR — станция измерения скоростно-силовых характеристик. Она переводит ощущения в данные и выводит результат на экран. Один тест занимает 10–60 секунд в зависимости от режима измерения. Ощущения остаются частью тренировки. Измерение помогает сопоставить их с зарегистрированным результатом и вернуться к тем же условиям при повторном тесте.

- Desktop uses PLATE: a semi-transparent rectangle in the left negative space.
- Mobile uses the same Principles-card language, with a large panel overlapping the lower part of the photograph and extending below it.
- Both fills have independent range controls. Default desktop opacity is 82%; default mobile opacity is 72%. The controls change only the background alpha and show the selected percentage.

## Photographic and logo assets

- **What / station photograph with logo:** `For_header/nescalibur_hires_4K_logo.png`; Git blob SHA `21763e5a89e14f8c7a3b46f50d0d6abe7b50c978`; browser natural dimensions verified at 3840 × 2161.
- **Principles frame:** `For_header/_C0071.MP4_snapshot_00.04.680.jpg`; Git blob SHA `2d66942d8f2219e298b60a0f005a027eef8b4dc7`; natural dimensions 3840 × 2160. It is horizontal on desktop and rotated counter-clockwise by 90° on mobile so the hand is above the luminous cube.
- **Header brand lockup:** root `logo-sword.png`; Git blob SHA `93591f359c15fcf26de2dad946769df64032b58f`. The lockup is slightly cropped at the lower edge within a clipping wrapper; the source file is not modified.

## Header and typography

- Removed the “Инструментальный чек-ап…” overline.
- On mobile the copy group is moved down to 72% of the hero image; the second line “Отслеживает прогресс” is smaller and subordinate.
- The sword logo replaces the prior StoneLogo in the navigation.
- Section indices and titles share a coordinated size scale and baseline: index remains slightly smaller but preserves JetBrains Mono; titles remain Space Grotesk.

## Acceptance checks

- Desktop 1440px and mobile 390×844 rendered in Chromium / Playwright.
- Both image sources and the header logo loaded successfully.
- Both opacity sliders changed the actual rendered card alpha independently.
- Mobile Principles image is rotated -90°; cards overlay the photo; photo extends 38.3px beyond the last card.
- Mobile document width remained 390px with no horizontal overflow.
- No JavaScript page errors.
- Physical phone and large-monitor testing remains outstanding.

## Scope

- Study file: `design-lab/three-zone-concepts-v15.html`.
- This does not change `index.html`, `test10.html`, or `styles.css`.
