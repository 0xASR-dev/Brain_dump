ROLE
You are a senior creative developer. Improve the scroll experience of my portfolio website so it feels like a directed film, not a template. Keep my existing content, branding and layout identity. Choose the techniques yourself.

GOAL
Every section should move in a different way, with one memorable signature moment per section and quieter motion everywhere else. The portfolio work itself stays the hero.

SCROLL TYPES TO USE
- Smooth, inertial vertical scroll
- Pinned (sticky) sections that hold while content animates inside them
- Vertical-to-horizontal scroll for the project gallery
- Layered parallax with real depth (several layers, different speeds)
- Depth scroll (moving forward into the screen on the z axis)
- Zoom-through transitions between sections
- Stacking cards that pile up as you scroll
- Scroll-scrubbed timelines (the animation plays as you scroll)
- Scroll-snapped project moments (soft snapping, never forced)
- Scroll-linked color shifts between sections

ANIMATION STYLES TO USE
- Text reveals: word-by-word, line-by-line, and character masks
- Clip-path and mask reveals for images and video
- Variable-font animation (weight and width changing as you scroll)
- Velocity-reactive motion (skew, stretch, squash driven by scroll speed)
- Scroll-driven marquees and sliding text bands
- Image and video scaling, panning and slow zooms on scroll
- SVG line drawing on scroll
- Magnetic and pointer-reactive elements, plus a custom cursor with different states
- Page and project-detail transitions (shared-element or morph)
- Loading and intro sequence

MOTION PRINCIPLES
- Use custom easing only, never linear or default ease
- Add anticipation, overshoot and follow-through where it feels natural
- Stagger in reading order or by distance, never randomly
- Alternate fast and slow sections, and alternate scroll directions
- Motion should respond to scroll speed, scroll direction and pointer position

AVOID
Fade-up on every block, hover-lift on every card, gradient blobs, glassmorphism, bouncing arrows, confetti or particles, and stock icons.

CONSTRAINTS
- Smooth 60fps, including on a mid-range phone
- Respect reduced-motion settings with a clean static fallback
- Do not break native scroll, keyboard, touch, anchor links or focus states
- Fully responsive from 375px to 1920px

PROCESS
First read the code and give me a short plan: what you will upgrade, add and remove. Then implement one section at a time and test at mobile, tablet and desktop widths. Finish with a short report of what changed in each section.