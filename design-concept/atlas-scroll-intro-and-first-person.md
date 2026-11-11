# Atlas: scroll into the world

Updated direction, 10 November 2026. This supersedes the third-person rover camera in the earlier expedition concept. The interaction study is a concept preview, not an implemented production landing page.

## The complete experience

**Scroll to discover Atlas → the compass opens into its tools → the pieces become a world map → select a destination → descend into first-person exploration.**

The public landing page introduces the product with an exploded-view scroll sequence. The optional first-login tour reuses the resulting world. A visitor can understand the product without completing the tour, and a returning student can reach the dashboard directly.

## A compass as the signature object

Use an original Atlas compass with a glass lens, a champagne-metal bezel, a luminous core, thin paper-like layers, and an engraved route plate. It represents guidance and fits the existing “The MYP, charted” positioning.

As the visitor scrolls, the object rotates, opens and separates into layers. The camera then frames one layer at a time. Short readable copy appears beside the object. The product's actual feature names remain visible so the visual metaphor helps people find the tools later.

The proposed motion is continuous and reversible: scrolling backward brings the layers together again. It is not a timed introduction the visitor has to wait through.

## Landing-page storyboard

| Scroll segment | Object and camera motion | Product explanation |
|---|---|---|
| Arrival | Complete compass, one clean view and a subtle initial rotation. | **The MYP, charted.** An immediate plain-language description of Atlas and a visible account CTA. |
| Opening | Glass lens lifts, bezel rotates, internal layers separate along a shared axis. | A short introduction to the connected toolset. |
| Practice | Camera approaches the question layer; its surface resolves into a question and worked steps. | **Find where the marks are.** Question bank and worked solutions. |
| Memory | A thin layer fans into cards; one turns to reveal its reverse. | **Make it stick.** Flashcards and review. |
| Pip | Camera approaches the luminous core; a short explanation unfolds in steps. | **Understand the why.** AI assistance. |
| Feedback | Paper-like plates separate and a sample annotation comes into focus. | **See your next improvement.** Coursework feedback. |
| Planning | An engraved path lights up and draws a route between the other layers. | **Plot your course.** Study planning. |
| World reveal | Parts move outward into landmark positions; camera rises to reveal the map. | **Step into your learning world.** Explore the tools or create an account. |

Scroll percentages and overall length should be tuned during a real landing-page build. Keep the primary account CTA reachable throughout. Standard feature explanations, pricing and other useful content still need a readable layout after the signature sequence.

## Map to first person

1. Show a readable overhead/isometric world map with named destinations.
2. A visitor selects a landmark using a pointer, touch or keyboard.
3. The camera descends toward that district and settles at eye level. Reduced-motion mode uses a direct view change.
4. Let the visitor drag to look and move using keyboard or touch controls. An optional guided route can move the camera for them.
5. Pip introduces one sample interaction at the location. The real tool remains clearly identified.
6. A visible **World map** control and Escape return to the overview. The normal dashboard remains reachable in the production design.

The camera should have a stable horizon and restrained acceleration. Avoid forced head bob, sudden spins or required pointer lock. First-person viewing can work on foot or from a rover cockpit; the current study demonstrates an eye-level camera without requiring a vehicle model.

## What the current preview demonstrates

- A reversible exploded compass study controlled by wheel input over the object or a labelled progress slider.
- Tool-by-tool captions and an eventual map reveal.
- Clickable map landmarks and keyboard-accessible destination controls.
- First-person perspective, a camera descent, drag-to-look, forward/backward movement, strafing and turning.
- Map return, example tool interactions and reduced-motion handling.

The preview uses simplified original geometry and illustrative activities. It is not final art, production feature integration, or a measured mobile-performance result. The inline preview uses a bounded progress control instead of recreating a long pinned landing page inside the conversation.

## How Higgsfield helps

Prioritise a consistent set of reference images: the assembled compass, a fully separated view, close-ups of each layer, the final map and eye-level district scenes. These provide a shared art direction for both the landing intro and the explorable world.

Generate atmospheric clips or a continuous assembled-to-exploded camera move if the available models support the references and required composition. Inspect part consistency and camera continuity before committing to a sequence. A generated video cannot guarantee identical component geometry at every frame.

For precise component selection, reversible camera motion, and the transition into a freely explorable world, a live 3D scene offers the most control. An alternative is a rendered image sequence for the landing intro, with a carefully matched handoff to the live world. Using video requires testing seeking behaviour; attaching an ordinary clip to scroll does not by itself guarantee smooth reverse playback.

## Production implementation notes

[GSAP ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/) documents `scrub` for tying timeline progress to scrolling and `pin` for holding a section during a sequence. A future build can use one timeline for the compass layers, camera, captions and final map arrangement. These are implementation recommendations, not changes already made to Atlas.

Keep readable copy, buttons and feature links in regular HTML. The first-person world should load separately and only when requested. Preserve the existing account flow, pricing and role-aware dashboard destinations. Coordinate the new first-login experience with Pip's existing tour.

Use a static assembled compass and feature sections for reduced-motion or lightweight mode. Test camera motion, keyboard focus, loading and usability on actual phones before setting final asset and frame-rate budgets.

## Generation prompt foundation

> Original Atlas navigation compass, premium miniature precision instrument, deep forest-green ceramic case, warm champagne metal bezel, clear optical glass lens, engraved cartographic route plate, thin paper-like internal layers, luminous glass core, original compass needle, consistent mechanical assembly, studio product lighting, calm premium educational brand, no watch strap, no text, no logos, no interface.

For an exploded-view reference:

> Use the supplied approved compass design. Separate the bezel, glass lens, luminous core, card layer, paper layer and route plate along one vertical axis. Preserve the exact silhouette, materials and part count. Three-quarter product view, clear spacing between parts, soft directional lighting, clean background, no extra mechanisms, no text.

For a motion test:

> Begin on the fully assembled approved compass. Slowly lift the lens and bezel, then separate the internal layers along their shared axis. Move the camera closer to the luminous core, keeping the component shapes and arrangement consistent. One continuous controlled shot, no cuts, no additional parts or text. End on the separated assembly.

These prompts describe creative targets. Verify the selected model's supported reference inputs and inspect the result rather than assuming exact geometry, loopability or interactive 3D output.
