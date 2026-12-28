# NESCALIBUR — Premium DIAGONAL Story v3

**Date:** 28 December 2026  
**Status:** concept preview only; no production files changed.  
**Preview:** `design-lab/diagonal-premium-story-v3.html`

## Brief translated into design decisions

The approved visual direction remains **DIAGONAL**. The requested feeling is premium, rich and deliberate. The product photograph must belong to one coherent environment, not float as a cut-out or a card over a disconnected background. Product discovery should unfold during scroll. On desktop, the photographed station should occupy roughly half the composition. On mobile, the art direction must be composed independently, not be a reduced desktop stack.

The previous options failed because they treated the photograph as an inserted object next to a text column. The source photograph already contains its own scene: warm industrial wall, floor plane, perspective, stand, handle, cube and platform. The layout now uses that photographic negative space as part of the typography field.

## Why the vertical source is used this way

Source: `nescalibur_27.12.26.jpg`, 1449×2576, 9:16.

At a desktop image width of 56vw, the full image height is approximately 99.6vw. On a 16:9 desktop viewport this is about 1.78 viewport heights. That is intentional: it allows the whole image to remain uncropped while the visitor discovers it through scrolling. The device/base occupies approximately half the page width; the full photographic frame remains intact.

On a mobile width of 390 px, the natural 9:16 image is about 693 px tall. It can occupy the full device width and be viewed as one complete scene, with no landscape window or forced crop.

This is a genuine aspect-ratio constraint: showing a 9:16 frame at roughly half the desktop width necessarily makes it taller than a standard desktop viewport. To show the entire portrait in one 900 px-high viewport, its width would be only about 506 px (roughly 35% of a 1440 px screen). The concept therefore honours the requested half-width scale by revealing the full image during scroll rather than cutting it.

## Option A — energy stays in the opening

- The DIAGONAL image and headline form the emotional opening.
- The next section is a quiet, continuous photographic scene. The image's natural wall/floor environment stays intact.
- The copy is positioned over the empty wall area in the photograph, to the left of the display; it is not placed in a separate UI card.
- The station image is not clipped, rotated, shadowed, rounded, or placed inside a framed container.
- The horizontal action photograph appears later as a full-bleed environment for the Principles section. It is not used as the hero and does not replace the full-station photograph.
- Mobile: the headline sits in the dark upper negative space of the vertical DIAGONAL composition; the product photograph then occupies the full mobile width, with a short message in its upper-left wall area.

**Experience:** first impression comes from the DIAGONAL artwork; the actual equipment is then revealed calmly as a premium photographed object.

## Option B — light transfers into the equipment

- The DIAGONAL hero uses the same visual language and copy.
- On scroll, the next photographic scene is revealed along a diagonal edge.
- A very restrained cyan/blue ambient light continues from the visual rhythm of DIAGONAL toward the actual light cube. It is not a drawn HUD line and does not recolour or retouch the hardware.
- The portrait source itself remains whole. The diagonal clipping is a temporary scroll reveal and resolves to the complete image. Browsers without scroll-driven animation support display the complete image immediately.
- The horizontal action photograph remains in the Principles section only.
- Mobile: the headline is placed at the lower dark portion of the vertical DIAGONAL artwork; the product section has a separate order and text treatment before the full-width portrait.

**Experience:** the visual energy starts in the abstract composition and resolves into the real object, then into a real interaction frame.

## Why the horizontal action frame belongs in Principles

Source: `For_header/_C0071.MP4_snapshot_00.04.680.jpg`, converted to responsive WebP without rotation or crop.

It communicates an action: hand on the handle, cube, platform and connection point. It is not an establishing shot of the full device and should never replace one. It works as a full-bleed background for a section about the testing principles because it shows the instrument in use. The 16:9 frame is displayed at its native ratio on desktop and as a full-width 16:9 image on mobile, not cropped into a portrait card.

## Modern implementation

- Native responsive image selection with `picture`, `srcset` and `sizes`; the browser can choose the right resolution before loading.
- Separate desktop and mobile compositions, not a single image with a media-query crop.
- CSS container queries power the preview's desktop/mobile switch, so the mobile layout can be evaluated from a desktop browser.
- Scroll-driven reveal uses CSS `animation-timeline: view()` and `clip-path` as progressive enhancement. It does not depend on a scroll event loop or an animation library.
- Fallback behaviour: the product image is fully visible when scroll-driven animations are unavailable.
- Reduced-motion preference disables the scroll effects.
- No third-party JS slider or animation framework is introduced.

## Professional references used

1. **Google Chrome — Modern Web Guidance, Motion**  
   https://github.com/GoogleChrome/modern-web-guidance/blob/main/skills/modern-web-guidance/guides/ui-behaviors/motion.md  
   Recommends mask/clip-path for geometric reveals, scroll-driven animations for non-essential scroll-bound effects, and compositor-friendly transforms.
2. **web.dev — Art direction**  
   https://web.dev/articles/codelab-art-direction  
   Explains that art direction means choosing different image compositions for different screens, not merely resizing or cropping one image.
3. **Albertdesign — Technogym Ride**  
   https://www.albertdesign.net/technogym/?lang=en  
   A sports-equipment project where visual direction was planned for both horizontal and vertical formats before production; product is the focus of the storytelling.
4. **Lily Hanna — Apple product image production**  
   https://www.lilyhanna.com/production  
   Documents hardware imagery, masks, reflections and scroll transitions prepared as coherent image systems rather than decorative cards.

## Acceptance checks before production

- Desktop: 1440×900 and 1920×1080.
- Mobile: 390×844 and 430×932.
- The complete device, screen, handle, cube and platform remain present in the portrait source.
- No hard shadow, card border, rounded media frame, black mask over the object, or floating cut-out.
- Copy stays in the true negative space of the photograph and never covers the display/handle/cube.
- Option B's reveal ends at the entire unmasked source image; fallback is complete and accessible.
- The Principles section uses the horizontal action photo as background/context only.
- Verify actual image requests and scroll performance in browser DevTools on a real mobile network before the production merge.
- Keep `index.html`, `styles.css`, `test10.html`, embedded logo and existing copy untouched until a direction is selected.
