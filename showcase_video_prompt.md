Agent Brief: Create a Premium Cinematic Project Showcase Video
Your Role

Act as a world-class motion designer, creative director, product filmmaker, sound designer, and senior creative frontend engineer.

Your task is to inspect my existing project and create a stunning, cinematic project showcase video that feels like a premium launch film for a cutting-edge SaaS product or developer tool.

The final result should combine:

Premium product UI animation
Cinematic camera movements
Beautiful typography and composition
Sophisticated motion design
Rich, synchronized sound effects
Smooth, intentional transitions
Carefully designed lighting, shadows, gradients, and depth
A polished, professional final video suitable for posting on X/Twitter

Use high-quality motion design references from modern SaaS launch videos, creative developer portfolios, premium product advertisements, and Opus-style motion graphics. Use these as inspiration for quality and pacing, but create an original visual identity rather than copying any specific video frame by frame.

Do not simply explain how to do this. Inspect the codebase, implement the animations, render the video, and verify the final output.

1. Inspect the Existing Project First

Before making changes:

Inspect the repository structure, package.json, existing frontend framework, UI components, assets, fonts, and available scripts.
Identify the core purpose of the project, its most impressive features, and its existing visual identity.
Run the project if possible and inspect its actual interface.
Reuse existing product components, screenshots, data, branding, and assets wherever appropriate.
Identify which features would be most visually compelling in a short promotional video.
Check which animation libraries and rendering tools are already installed.
Choose the simplest reliable implementation that fits the current codebase.

Do not replace working application code unnecessarily. Keep the showcase implementation isolated from the main product wherever practical.

If the repository contains a real product interface, showcase the actual product. Do not invent features, statistics, customer logos, testimonials, or functionality that the product does not have.

If essential information is missing, make sensible visual decisions and continue instead of blocking progress on minor questions.

2. Technical Stack

Prefer the following stack when compatible with the existing repository.

Core technologies
React for composing scenes and reusable interface elements.
TypeScript for maintainable animation code.
Tailwind CSS for rapid, consistent styling.
Motion for React for component transitions, spring animations, and staggered reveals.
GSAP for complex timelines, sequencing, and coordinated motion.
Remotion for rendering the composition into a real video file.
Lucide icons for consistent interface iconography.
Optional tools
SVG for crisp illustrations, paths, and animated graphics.
Canvas or WebGL for custom particles or shader effects when justified.
Three.js or React Three Fiber only if genuine 3D adds meaningful visual value.
A suitable audio library or Remotion-compatible workflow for timing and mixing sound effects.
FFmpeg for final encoding, audio mixing, and output validation if available.

Do not install every library automatically. Inspect the existing dependencies first, select only what is needed, and avoid creating conflicting animation systems.

Use Motion for individual UI elements and GSAP for scene-level orchestration when both are useful. Establish a clear division of responsibilities so animations do not fight over the same properties.

For a video deliverable, use deterministic, frame-based timing wherever possible. Avoid animations that depend on unpredictable real-time interaction, browser timing, or external network requests during rendering.

3. Creative Direction

Create a visual experience that feels like a premium product launch rather than a conventional software demo.

Visual identity

Use a sophisticated, restrained visual system:

Deep charcoal or near-black backgrounds where appropriate.
Carefully chosen accent colors inspired by the actual product.
Subtle radial gradients and ambient color fields.
Glass-like surfaces only when they improve the composition.
Thin borders, realistic shadows, and layered interface surfaces.
Crisp typography with strong contrast and deliberate hierarchy.
Soft atmospheric lighting and restrained bloom-like effects.
Subtle texture or grain if it improves the final image.
Generous negative space and precise alignment.

Avoid making everything glow, float, rotate, or blur simultaneously. Every effect must have a purpose.

The interface should remain readable throughout the video. Product screenshots, cards, typography, and key interface details must not become distorted or illegible.

Composition

Use a clear focal point for every scene.

Compose the interface as if it were a physical product being filmed:

Centered hero compositions.
Layered floating panels with controlled depth.
Slight perspective shifts.
Smooth push-ins and pull-backs.
Carefully framed close-ups.
Controlled parallax.
Clean transitions between wide and detailed views.

Do not randomly rotate the entire interface in 3D. Use subtle perspective and camera-like movement to communicate depth without sacrificing readability.

Animation quality

Prioritize:

Natural acceleration and deceleration.
Spring motion with controlled overshoot.
Smooth staggered reveals.
Carefully timed pauses.
Intentional anticipation before major transitions.
Coordinated movement between related elements.
Seamless handoffs between scenes.
Consistent animation timing and visual rhythm.

Avoid linear movement unless it serves a deliberate purpose. Avoid generic fade-ins for every element, excessive bounce, overused blur transitions, random particles, and template-like animations.

4. Storyboard and Timeline

Create a cinematic showcase approximately 20–25 seconds long. The following timings are targets; adjust them to fit the product and soundtrack.

Use a 1920 × 1080 canvas at 30 frames per second by default. Use a 16:9 aspect ratio for the master video and keep important elements within a safe area suitable for social-media playback.

Scene 1 — The Hook

Time: 0.0–2.5 seconds

Start with a deliberate visual hook.

Possible sequence:

Begin with a dark, atmospheric frame or an abstract form derived from the product's visual identity.
Introduce a subtle light sweep or a controlled accent-color reveal.
Reveal the product name or a short, impactful headline.
Bring the primary interface into view through a smooth scale-and-position transition.
Add a distinctive sound accent synchronized with the main visual reveal.

The opening should feel intentional and premium within the first second.

Do not waste the opening on a long logo animation or a generic loading sequence.

Scene 2 — Hero Product Reveal

Time: 2.5–6.0 seconds

Reveal the main application interface.

Animation sequence:

The main browser or application frame enters with controlled depth.
The interface scales into its final position using a smooth, carefully tuned easing curve.
Navigation elements appear in a deliberate sequence.
Main cards and panels reveal with subtle staggered motion.
Important values, charts, or visual elements animate into their final states.
A soft ambient shadow gives the interface depth.

The product should be the hero. Decorative elements must remain secondary.

Use the real interface wherever possible instead of building a fake generic dashboard.

Scene 3 — Feature Spotlight

Time: 6.0–10.0 seconds

Show the most visually compelling feature.

Possible effects:

A camera-like push-in toward a key interface component.
A chart that animates from its initial state to its actual data.
A selected card that lifts slightly above the interface.
A highlight ring, subtle outline, or accent-color sweep.
A contextual tooltip or notification that appears at the right moment.
Related interface elements that shift slightly to establish visual hierarchy.

Use animation to explain what the feature does.

Avoid animating arbitrary data solely to create visual movement. If sample data is needed, label it as illustrative.

Scene 4 — Signature Transition

Time: 10.0–13.0 seconds

Create one memorable transition that gives the video a distinctive visual identity.

Choose a technique that fits the product:

A smooth camera push through layered UI panels.
A card expanding into a full-screen feature view.
A masked reveal between two interface states.
A coordinated slide and scale transition.
A restrained parallax move with layered interface depth.
A clean match cut between visually related elements.

The transition should connect the scenes logically.

Avoid unnecessary spinning, glitching, excessive motion blur, or transitions that make the product difficult to follow.

Scene 5 — Secondary Feature Showcase

Time: 13.0–17.0 seconds

Show one or two additional product capabilities.

Possible sequence:

Transition into a second meaningful interface state.
Reveal supporting panels with synchronized timing.
Animate an actual interaction or state change.
Emphasize the relationship between the feature and its benefit.
Use a short close-up to show detail before returning to a wider composition.

Maintain a coherent visual language across every scene.

Scene 6 — Final Hero Shot

Time: 17.0–21.0 seconds

Return to the most compelling overall product composition.

Bring the main interface back into a clean hero position.
Allow secondary panels to settle into place.
Introduce a concise tagline if appropriate.
Reveal the product logo or name.
Finish with a satisfying visual accent synchronized with the soundtrack.

The ending should feel resolved rather than abruptly cut off.

Scene 7 — Optional End Card

Time: 21.0–23.0 seconds

Only include this if it improves the pacing.

Show a restrained end card with:

Product name.
Short tagline or value proposition.
Website or GitHub URL, if available.
A subtle final sound accent.

Keep the end card minimal. Do not clutter it with unnecessary social handles or calls to action.

5. High-End Motion Design Requirements

Create a reusable animation system instead of implementing every transition independently.

Establish motion tokens

Define reusable values for:

Fast, medium, and slow transitions.
Standard easing curves.
Spring stiffness and damping.
Stagger intervals.
Scene transition durations.
Standard border radii.
Shadow levels.
Camera movement distances.
Blur and opacity ranges.

Use a consistent timing system so all animations feel as though they belong to the same product.

UI animation

Implement where appropriate:

Staggered card entrances.
Smooth text reveals.
Number count-ups.
Chart drawing or value transitions.
Animated progress indicators.
Notification entrances and exits.
Subtle hover-like movement for decorative emphasis.
Layout transitions between related interface states.
Button presses or clicks when they support the story.
Focus highlights that draw attention to important features.
Camera and scene movement

Build a reusable scene-level motion system for:

Push-in and pull-back.
Horizontal or vertical pan.
Subtle parallax.
Layered UI movement.
Scene transitions.
Focal-point changes.

Prefer moving a composed scene as a unit when possible. Avoid introducing conflicting transforms to the same element through different animation libraries.

Advanced effects

Add optional effects only when they improve the result:

SVG path reveals.
Animated masks.
Gradient movement.
Subtle particles.
Perspective transforms.
Controlled depth-of-field simulation.
Light sweeps and restrained glow.
Custom shader effects for a genuinely valuable hero moment.

Performance and visual clarity take priority over complexity.

6. Sound Design — A Major Priority

Sound design is essential. The video should feel physically responsive and rhythmically intentional, not silent or accompanied by generic background music alone.

Build an original soundscape that complements the visuals.

Sound palette

Use an appropriate combination of:

Short, clean UI clicks.
Soft digital ticks.
Subtle whooshes for directional movement.
Low-frequency impacts for major reveals.
Light metallic or glass-like accents for premium transitions.
Soft risers before significant scene changes.
Tiny confirmation sounds for successful feature reveals.
An understated electronic or cinematic music bed.

The sound palette should be coherent. Avoid mixing unrelated sci-fi effects, harsh notification sounds, and oversized cinematic impacts.

Sound-to-motion mapping

Synchronize sounds with actual visual events.

Examples:

Headline reveal: a restrained tonal accent.
Main interface landing: a short, low-impact sound with a soft high-frequency detail.
Card stagger: a few subtle ticks, not a sound for every card.
Camera push: a smooth, short whoosh.
Chart completion: a quiet confirmation accent.
Feature transition: a brief riser followed by a controlled impact.
Final logo reveal: a distinctive, memorable sonic signature.

Use silence or reduced sound between important moments to create contrast.

Do not play a whoosh on every movement. Sound should reinforce visual hierarchy, not compete with it.

Music and mixing

Choose music that fits the product's personality:

Modern electronic.
Minimal cinematic.
Sophisticated ambient.
Rhythmic technology-inspired music.

Use properly licensed or original audio assets. Do not download copyrighted music or sound effects without permission.

Requirements:

Align major visual events with meaningful musical beats where appropriate.
Keep the music below important sound effects.
Avoid clipping and harsh transients.
Use short fades and smooth audio transitions.
Prevent abrupt audio cutoffs at the end.
Keep dialogue absent unless the project genuinely benefits from narration.
Use a consistent audio sample rate and verify that the final export contains the intended soundtrack.

Use separate audio tracks or a structured audio timeline so music, impacts, UI sounds, and ambience can be mixed independently.

If no suitable licensed audio assets are available, create a simple original soundscape from available assets or synthesized tones rather than using random placeholder sounds.

Do not claim a sound effect is synchronized unless it is actually timed to the corresponding event.

7. Typography and Visual Communication

Typography should be treated as part of the motion design.

Use:

One primary display typeface.
One complementary text typeface when needed.
A clear scale for headlines, labels, body text, and annotations.
Strong contrast against the background.
Deliberate line breaks.
Short, memorable copy.

Animate typography with restrained techniques such as:

Opacity and vertical-position reveals.
Word-by-word or line-by-line staggering.
Masked reveals.
Subtle scaling.
Carefully controlled tracking changes.

Do not animate every character individually unless there is a clear creative reason.

Keep text on screen long enough to be read. Avoid placing important text near the edges of the frame.

Do not invent marketing claims. Derive the headline and feature descriptions from the actual product.

8. Implementation Architecture

Organize the project so the video can be modified without rewriting the entire animation.

Suggested architecture:

src/ showcase/ ShowcaseComposition.tsx scenes/ HookScene.tsx ProductRevealScene.tsx FeatureScene.tsx TransitionScene.tsx FinalScene.tsx components/ BrowserFrame.tsx DashboardMockup.tsx FeatureCard.tsx AnimatedHeadline.tsx SceneTransition.tsx animation/ motionTokens.ts easing.ts timeline.ts audio/ audioAssets.ts audioTiming.ts config/ videoConfig.ts

Adapt this structure to the repository instead of blindly creating duplicate files.

Requirements:

Keep scene components reusable.
Store scene timing and video dimensions in a central configuration.
Use deterministic animation state.
Avoid hard-coded timing values scattered across many files.
Use local assets where possible.
Avoid relying on live API responses during video rendering.
Ensure animations work in the renderer, not just in a browser preview.
Make the overall composition easy to extend or shorten.

Use Remotion's frame-based primitives and sequencing where appropriate. If the project is incompatible with Remotion, explain why and choose a reliable alternative for producing the final video.

9. Video Output Specifications

Produce a final deliverable with these default settings:

Resolution: 1920 × 1080.
Frame rate: 30 fps.
Duration: approximately 20–25 seconds.
Aspect ratio: 16:9.
Video format: MP4.
Video codec: H.264.
Audio codec: AAC.
Audio: stereo.
Color: consistent, natural-looking colors with clean contrast.
Quality: high-quality encoding suitable for social media.

If feasible, also export:

A clean master without music or sound effects.
A version with the complete sound mix.
A vertical 9:16 adaptation for mobile-first platforms.
A project configuration that allows the video to be rendered again.

Do not stretch the 16:9 composition into 9:16. Create a deliberate vertical layout with adjusted framing and typography.

Use descriptive filenames and save outputs in an appropriate project directory, such as:

output/ project-showcase.mp4 project-showcase-master.mp4 project-showcase-vertical.mp4

Only create variants that you can successfully render and validate.

10. Performance and Rendering Reliability

The final video must render consistently from start to finish.

Check for:

Missing images, fonts, icons, or audio.
Layout shifts between frames.
Incorrect scene transitions.
Unintended clipping.
Text that becomes illegible.
Animation elements that appear late or disappear early.
Flashing frames or unintended black screens.
Audio/video synchronization problems.
Excessive CPU or memory usage.
Browser-only effects that fail in the video renderer.
Unfinished asynchronous assets.

Preload required assets and use deterministic local data wherever possible.

If using WebGL or advanced effects, test the actual rendering environment early. Do not build the entire composition around an effect that cannot render reliably.

11. Verification and Quality Control

Do not consider the task finished just because the code compiles.

After implementation:

Run the application or Remotion preview.
Render the complete video to disk.
Extract representative frames from the beginning, middle, scene transitions, and end.
Inspect the frames for composition, typography, visual continuity, and rendering defects.
Listen to the final audio and verify sound synchronization.
Check the MP4 resolution, frame rate, duration, and audio stream.
Check the final few seconds to ensure the video and audio end cleanly.
Fix visible defects and render again if necessary.
Verify the exact final output path.
Provide a concise completion report.

If possible, create a contact sheet of representative frames so the entire visual sequence can be reviewed quickly.

Do not state that a render, file, or quality check succeeded unless you actually verified it.

12. Definition of Done

The project is complete only when:

The video tells a clear, coherent product story.
The opening hook is immediately engaging.
The real product or its accurate interface is prominently featured.
UI elements animate with refined timing and easing.
Transitions feel intentional and cohesive.
Graphics and typography remain crisp and readable.
Sound effects are deliberately placed and synchronized.
Music and effects are balanced without clipping.
The final video has no obvious rendering defects.
The finished MP4 exists at the verified output path.
The source implementation remains maintainable.
The final report includes the rendered file path, duration, resolution, and any limitations.
Final Instruction

Think like a creative director before writing animation code.

Make deliberate choices about composition, pacing, color, sound, and transitions. Favor a few exceptional visual moments over a large number of generic effects.

The goal is not to show as many animations as possible. The goal is to make the product feel desirable, polished, and memorable in 20–25 seconds.

Inspect the project, make the implementation, render the video, review it, fix problems, and deliver the finished result.