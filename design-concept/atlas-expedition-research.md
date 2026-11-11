# Atlas Expedition: animation references and playable onboarding concept

Research date: 10 November 2026. This is a concept and production brief, not an implemented feature.

**Direction update:** the latest concept uses an exploded compass for the landing introduction, followed by a clickable map and first-person exploration. See [the updated storyboard](atlas-scroll-intro-and-first-person.md). The third-person rover suggestions below remain historical options; the reference shelf and asset ideas are still useful.

## Recommendation

Build **Pip's Atlas Expedition**: a small, drivable digital world that teaches the student how to use Atlas. Borrow the discovery and tactile feedback of Astro's Playroom, and the vehicle-based navigation of Bruno Simon. Give Atlas its own identity: a tiny expedition rover, Pip the owl, compass motifs, forest-green ceramic landscapes, champagne roads and glass architecture.

The key interaction: arrive at a location → watch the place react → try a useful action → understand where the tool lives in the real interface. Every scene should answer “what does this help me do?”

Offer this after account setup on the student's first successful login. Suggested choices: **Take a quick drive**, **Explore freely**, **Go to dashboard**. Keep an always-visible exit, save tour progress, and offer replay from Help. The guided introduction should cover five important tools in approximately 2–3 minutes; the wider map can introduce all the remaining tools. These are design targets to validate, not measured results.

## What I could verify about Atlas

The live URL could not be inspected successfully with the available browser/fetch tools. Product-specific recommendations instead use the local project source, including `components/shared/pip-tour.tsx`, `components/shared/mascot.tsx`, student route files, `package.json`, and `ATLAS-MARKETING-VIDEO-BRIEF.md`. Route existence is not proof that a feature has live content or a working production integration.

Atlas already includes Pip, a landing/signup/onboarding tour, a first-dashboard finale, a map/compass brand, theme changes, a glowing streak background, and a performance mode described in its brief. The proposed world should coordinate with the existing tour so two introductions do not run together.

## Closest experience references

Descriptions of existing projects below are supported by the linked sites or their creators' case studies. The proposed Atlas adaptations are my design suggestions. Some pages require JavaScript; text retrieval is not a full visual or interaction audit.

| Reference | What to study | Atlas adaptation |
|---|---|---|
| [Bruno Simon, current portfolio](https://bruno-simon.com/) | A real drivable website with vehicle controls and a 3D world. | Main reference for navigation, approaching destinations and exploration. |
| [Bruno Simon, 2019 portfolio](https://2019.bruno-simon.com/) | Earlier car-world reference. | Useful starting point for a more compact first version. |
| [Current source and Blender files](https://github.com/brunosimon/folio-2025) | Creator-published implementation; Bruno links it from his site. | Study camera, controls and scene organisation. Create original Atlas art. |
| [2019 source](https://github.com/brunosimon/folio-2019) | A smaller historical implementation, MIT license displayed in repository. | Compare the scope of a simpler driving experience. |
| [Astro's Playroom](https://www.playstation.com/en-us/games/astros-playroom/) | PlayStation describes four worlds that showcase console/controller features. | Make each district demonstrate a tool through a small activity. |
| [Choo Choo World](https://choochooworld.com/) and [Lusion case study](https://lusion.co/projects/choo_choo_world/) | Playable miniature train construction; camera guide and day/night settings. | Tactile toy-world art, inviting scale, and a possible guided-route alternative to free driving. |
| [Google Interland](https://beinternetawesome.withgoogle.com/en_us/interland) | Distinct learning worlds, short games and completion feedback. | Each district teaches one clear behaviour; retain Atlas's older-student visual tone. |
| [Museum of Annoying Experiences — creator case study](https://www.phantom.land/projects/the-museum-of-annoying-experiences) | Interactive museum exhibits turn abstract service problems into activities. | Turn Atlas tools into exhibits you can use, with Pip as the museum guide. |
| [Chartogne-Taillet — creator case study](https://immersive-g.com/projects/chartogne-taillet-1) | Hand-drawn maps, watercolor effects and animated vineyard exploration. | An alternative “living atlas” art direction: paper islands and cartographic routes. |
| [Aten7 — creator case study](https://immersive-g.com/projects/aten7/) | A fictional digital archive with AI character EVA, changing seasons and procedural imagery. | AI Observatory and an environment that visibly responds to Pip. |
| [Lusion](https://lusion.co/) | Studio work combining motion, 3D and interactive storytelling. | Cinematic direction for the arrival sequence and landing-page feature reveals. |
| [Lusion Labs](https://labs.lusion.co/) | Experimental visual research; JavaScript-driven presentation. | Optional shader and transition inspiration; assess each experiment individually. |

**Availability note:** `coastalworld.com` redirected to Coastal Community Bank's ordinary banking site when checked. Treat Coastal World as a historical reference requiring a creator case study or recording, rather than promising the old live experience. An attempted Kubota Future Cube path returned 404, so it is not included as a dependable sample link.

## The world: make functionality into geography

| District | Existing Atlas tools to introduce | Visitor activity | Environmental response |
|---|---|---|---|
| **Atlas Plaza** | Today dashboard, subjects, profile | Pick the next place to visit. | The compass turns; the route illuminates; Pip takes off. |
| **Question Quarry** | Question bank, topical questions, past papers | Choose a sample topic, answer one short question, reveal the worked mark scheme. | A crystal separates into steps corresponding to the method. |
| **Memory Gardens** | Spaced-repetition flashcards | Flip a card, then choose a review rating. | The card becomes a leaf; a path loops back to show that review returns later. |
| **Pip's Observatory** | AI assistant and answer feedback | Ask for a hint using a prepared, clearly labelled demo question. | A constellation draws the first step of an explanation. |
| **Coursework Foundry** | Coursework checker, exemplars, Personal Project | Use a supplied sample draft and inspect one feedback item. | A paper sculpture resolves into clear layers; the sample appears beside the feedback. |
| **Routeworks** | Study plan, diagnostic results and progress | Choose available study time and add a sample task. | A route changes and a waypoint lights up. |
| **Exam Circuit** | Practice tests and mock exams | Open a clearly labelled short practice preview. | The starting gantry wakes up; a sample timer appears. |
| **Cinema & Library** | Video solutions, lessons, books | Open a short clip or one lesson preview. | A screen unfolds from a book-shaped building. |
| **Community Dock** | Classroom and consultancy | See where a class code or help request belongs. | A bridge opens toward a classroom island. |

Use the exact criterion names of the selected subject in the coursework district; do not apply one subject's A–D names to every subject. Use sample content where uploads or consequential actions would otherwise be required. Do not start a real timed exam, submit coursework, change the student's plan, or spend AI quota just because the car crosses a trigger.

The first guided drive visits Question Quarry, Memory Gardens, Pip's Observatory, Coursework Foundry and Routeworks. Other tools remain signposted and discoverable. Teacher and institution tools should get role-specific routes later.

## First-login storyboard

1. **Invitation.** Show the three choices after successful login/setup. Returning users go directly to their normal destination unless they choose replay.
2. **Arrival, about 5–8 seconds.** The Atlas mark opens into a compass-shaped portal; the camera enters; Pip meets a parked rover. The scene is skippable.
3. **First movement, about 10 seconds.** A short road teaches movement. Offer WASD/arrows, tap-to-travel and an automatic guided drive. Avoid requiring driving skill to learn the product.
4. **Five stops, about 15–25 seconds each.** One short Pip line and one sample activity. Pause car input while an activity panel has focus. Provide Next and Skip stop.
5. **Departure.** A route connects to the student's dashboard. Offer a small cosmetic souvenir if appropriate; do not confuse tour completion with academic progress.
6. **Replay.** Keep the world available as an optional way to rediscover features.

Atmosphere: miniature expedition park inside a digital compass. Matte ceramic terrain, glass domes, copper/champagne tracks, botanical machinery, tiny books and moving paper. Let each district have a different silhouette while sharing materials. The rover could resemble a compact compass case with an owl-perch antenna. Pip should retain the existing Atlas owl identity.

## Animation and interaction menu

These are original Atlas concepts, grouped by where they help. **Video** means suitable for Higgsfield-generated footage; **live** means browser-controlled behaviour; **hybrid** combines them.

| Idea | Best location | Method |
|---|---|---|
| Logo opens into a miniature universe | Arrival / landing hero | Hybrid |
| Fly through a compass into Atlas | Arrival | Video followed by matched live camera |
| Whole-world aerial reveal | Hero / replay trailer | Video |
| Tiny rover drives to a selected tool | Tour | Live |
| Pip flies ahead and lands at a stop | Tour | Live animation |
| Illuminated roads lead to the next task | Tour / dashboard | Live |
| A waypoint opens into the actual tool panel | Tour | Live |
| A landmark unfolds when approached | Tour | Live |
| Books become roads and bridges | Library district / transition | Hybrid |
| Flashcards orbit like a small solar system | Flashcard feature preview | Hybrid |
| A card flips into a growing leaf | Memory Gardens | Live |
| Floating equations assemble into a sculpture | Maths/science preview | Video, with readable equations in HTML |
| A paper draft becomes a layered architectural model | Coursework preview | Video |
| A specimen page lights up at a feedback location | Coursework checker | Live |
| A route redraws when study time changes | Study planner | Live |
| Stars connect as Pip explains a concept | AI district | Hybrid |
| An observatory eye follows the rover | AI district | Live |
| A miniature cinema emerges from a book | Video solutions | Hybrid |
| A starting gantry introduces a practice preview | Exam district | Live |
| A progress ribbon becomes a road | Landing to dashboard handoff | Hybrid |
| Day/night shift across the world | Theme preview / optional ambience | Hybrid |
| Particle portal between districts | Tour transitions | Hybrid |
| Paper leaves or fireflies react to the rover | Tour background | Live |
| Tiny flags, steam and waterfalls | District ambience | Live or baked video on decorative surfaces |
| A constellation appears behind the login card | Login | Video or shader |
| Glowing topographic terrain under the hero | Landing | Shader |
| A glass orb refracts the background | Question orb / AI preview | Shader |
| A liquid ripple expands from a theme selection | Appearance settings | Live |
| Feature cards tilt toward the pointer | Landing cards | Live |
| A radial tool selector opens like a compass | Tour menu | Live |
| A stack of cards fans into the chosen deck | Flashcard picker | Live |
| A trophy or compass souvenir rotates | Tour completion | Live or video |
| Streak milestones trigger a brief environment bloom | Dashboard | Live |
| A line traces a study journey between milestones | Progress page | Live SVG |
| A portal expands into a feature section on scroll | Landing | Live |
| Short masked scene previews play on feature hover/tap | Landing | Hybrid |
| Text reveals in small staggered groups | Landing headlines | Live |
| Buttons gently pull toward the pointer | A few primary actions | Live |
| Tool icons react to hover/focus | Navigation | Live SVG/Rive |
| Empty states feature Pip investigating a tiny landscape | Empty states | Live SVG/Rive or short decorative clip |

## Concrete demo and resource shelf

These are sample/demo libraries and implementation references, not claims that everything is free. Check the license and access requirements of an individual asset before reuse.

| Resource | Specific sample or effect to inspect | Potential Atlas placement |
|---|---|---|
| [React Bits backgrounds](https://reactbits.dev/c/backgrounds) | Topography; Light Tunnel; Aurora; Liquid Ether; Floating Lines; Particles. | Map terrain, arrival, login, portal, atmosphere, hover feedback. |
| [React Bits text](https://reactbits.dev/c/text-animations) | Browse text entrance and interaction samples. | Landing headings, short district names. |
| [React Bits components](https://reactbits.dev/c/components) | Browse interactive layout/card samples. | Feature cards and navigation experiments. |
| [GSAP card stack demo](https://demos.gsap.com/demo/card-stack/) | Animated stacking/reordering. | Deck and exemplar previews. |
| [GSAP dock demo](https://demos.gsap.com/demo/macos-dock-effect/) | Pointer-proximity scaling. | A compact tour tool dock. |
| [GSAP demo hub](https://demos.gsap.com/) | Magnetic Button, Cursor Trail, Cursor-Tracking Image Preview, scrubbed gallery. | CTA, restrained hero accents, feature previews. |
| [GSAP MotionPath demos](https://demos.gsap.com/plugin/motionpath/) | Motion along paths. | Pip flights and guided rover travel. |
| [GSAP DrawSVG demos](https://demos.gsap.com/plugin/drawsvg/) | Line drawing examples. | Study routes and constellations. |
| [Motion examples](https://motion.dev/examples) | Layout transitions, card stacks and gesture patterns. | Tool panel entry, card interactions, responsive transitions. |
| [Motion particle orb](https://motion.dev/examples/react-particle-orb) | Interactive WebGL orb; page marks it as Motion+. | Evolving question orb / AI core. |
| [Codrops Creative Hub](https://tympanus.net/codrops/hub/) | Filter game, 3D, scroll, particles, portal-like transitions and fluid effects. | Individual experimental effects; search result readable, direct fetch returned 403. |
| [Osmo](https://www.osmo.supply/) | 3D Cards Tornado, Radial Cards Slider, Shutter Scroll Transition, Product Hotspot Modal. | Orbital tool menus and feature introductions; membership resources. |
| [Three.js examples](https://threejs.org/examples/) | Rendering, animation and interaction experiments. | Core world feasibility and effects. |
| [Spline](https://spline.design/) | Browser-authored interactive 3D scenes. | Art-direction prototype or a contained interactive landmark. |
| [Rive Marketplace](https://rive.app/marketplace/) | Interactive vector characters and interface animation. | A responsive Pip and icon states. |
| [LottieFiles featured](https://lottiefiles.com/featured-free-animations) | Short illustrated interface animations. | Empty states, completion and onboarding illustrations. |
| [Awwwards 3D gallery](https://www.awwwards.com/websites/3d/) | Full 3D experience references. | Wider visual research. |
| [Awwwards WebGL gallery](https://www.awwwards.com/websites/webgl/) | Shader and immersive-site references. | Wider motion research. |
| [The FWA](https://thefwa.com/) | Experimental digital projects and archive. | Further world-building and game references. |

## What to make with the three Higgsfield days

Use the limited window to build an original, reusable **asset collection**. A rendered video cannot supply a freely drivable world, collision geometry or real tool interaction. Those require live scene objects and application code. A hybrid can place videos on decorative screens and use them for introductions, transitions and website previews while geometry handles driving.

[Higgsfield's current camera-controls gallery](https://higgsfield.ai/camera-controls) lists Aerial Pullback, Car Chasing, Crane Over The Head, Dolly In, FPV Drone, Static, Through Object In and other moves. Suitable choices below are creative suggestions, not verified features of your particular free offer. Check your available models, resolution, duration, watermark and download rights inside that offer before spending time on batches.

### Day 1 — establish a consistent world

- One master aerial world image and one ground-level arrival image.
- A front/side/rear reference sheet for the original Atlas rover.
- A reference sheet for Pip adapted from the existing mascot.
- One establishing still per main district; prioritise five districts before expanding.
- Match camera height, lens feel, materials and palette. Keep actual labels outside generated images so they remain readable and editable.

### Day 2 — generate useful moving assets

- One short portal arrival and one aerial reveal.
- Five short district atmosphere clips from the approved stills.
- One short Pip greeting clip for cinematic use; responsive in-world Pip will need a separate live model/rig or vector implementation.
- One completion moment with a compass souvenir or blooming route.
- If time and quota allow: several backgrounds with a locked camera for potential loops. Request matching beginning/end composition, then inspect and edit the join; generated loops are not guaranteed seamless.

### Day 3 — variations and exports

- Regenerate inconsistent landmarks or the rover before adding more effects.
- Make a few useful portrait crops, with the subject inside a safe central area.
- Export originals, still posters and clean reference images; store prompts and model/settings alongside them.
- Make lightweight website encodes separately. Keep full-quality masters; videos do not become lightweight merely because their duration is short.
- Reuse this visual set in the landing hero, feature-card previews, login atmosphere, tour intro and promotional trailer.

### Prompt foundation

> Original miniature digital expedition world inside a compass, premium stylised 3D art, forest-green ceramic islands, warm champagne metal pathways, translucent glass observatories, sculpted paper foliage, soft indirect light, tactile rounded forms, compact original compass-shaped rover, inviting and slightly surreal, clear landmark silhouettes, calm composition, no text, no logos, no interface, consistent with the supplied approved world reference.

**World reveal:**

> Begin close to the parked rover beside a small compass platform. Slowly pull up and back to reveal five connected islands and their winding illuminated roads. Maintain landmark shapes and vehicle proportions, gentle atmospheric motion, no scene cuts, no added text.

**Memory Gardens atmosphere:**

> Locked camera on a miniature garden of paper cards and ceramic trees. A few blank cards rotate gently, paper leaves move in a soft breeze, warm lights pulse faintly beneath a glass footbridge. Keep the scene layout unchanged and the beginning and ending composition similar for editing into a loop. No camera movement, no readable text.

**Portal arrival:**

> A champagne compass ring opens above a forest-green glass landscape. The camera moves slowly through the ring and settles behind the parked original Atlas rover. Soft light travels along the road toward a glass observatory. Preserve the supplied vehicle and landscape design, one continuous shot, no text.

Use approved still references where your selected model supports them. These prompts are starting points; they do not guarantee geometry consistency, looping, transparent video or production-ready 3D assets.

## Practical build direction

The local app uses Next.js 14 and React 18, with Framer Motion already installed. A contained client-rendered tour route can be loaded separately from the normal dashboard. React Three Fiber is a React renderer for Three.js; its official docs pair **Fiber 8 with React 18**. The Rapier wrapper docs similarly pair **Rapier wrapper 1 with Fiber 8 / React 18**. Do not install the latest major blindly. [Fiber introduction](https://r3f.docs.pmnd.rs/getting-started/introduction), [Rapier wrapper documentation](https://pmndrs.github.io/react-three-rapier/).

Start with a kinematic rover and simple road boundaries; use full vehicle physics only if the driving experience needs it. Suggested first build: one compact circuit, five tool stops, original simple models, Pip guidance, a guided drive and a direct dashboard exit. No multiplayer or large open world is needed for onboarding.

Use regular accessible HTML for names, instructions, tool demos and controls over the canvas. Provide tap-to-travel, keyboard operation, captions, reduced-motion transitions, and a lightweight map option. Keep the original dashboard immediately reachable. Restore input focus when closing a stop panel.

Load scene assets only when the user enters the expedition. Reduce decorative effects on weaker devices, pause inactive scenes and avoid rendering continuously after motion stops where practical. [Fiber's performance guide](https://r3f.docs.pmnd.rs/advanced/scaling-performance) explains on-demand rendering and device constraints. Asset size and frame-rate budgets need device testing; there is no measured performance claim yet.

Track whether students actually discover and use tools: invitation acceptance, tour exit, stop completion and subsequent tool use. The success criterion is useful discovery, not how long students are kept in the tour.

## Priority order

1. **Signature experience:** compact drivable tour with five functional stops.
2. **Reusable visual package:** one coherent world, two cinematic sequences, five district clips and posters.
3. **Product polish:** card flip, route drawing, panel transitions, responsive Pip, short completion feedback.
4. **Optional spectacle:** theme-changing world, ambient particles, landmark transformations and deeper exploration.

A complete polished game is a separate development project from the three-day media-production window. Spend the free generation access securing assets; build and test the interaction around them afterward.
