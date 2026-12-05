# ONE AI: EARTH — Open City Build 01

A browser-playable 3D city vertical slice, built as an original Three.js experience.

## Play
https://ravigurnani91-alt.github.io/double-check-site/one-ai/earth/

## Current playable systems
- Third-person on-foot movement with sprinting.
- Mouse-drag camera orbit and scroll zoom.
- Drivable red car with acceleration, reverse, steering and collision boundaries.
- Five moving traffic vehicles.
- Twenty independently wandering pedestrians with animated limbs.
- Procedural city blocks with varied buildings, shopfronts, windows, rooftop tanks/HVAC, street trees, benches, lamps, traffic lights, road markings and crossings.
- Bluebird Café delivery objective and interaction prompt.
- Day/night toggle, close/wide camera, minimap and mobile touch controls.
- Browser-only; no login, backend, API key or paid service.

## Controls
- W / A / S / D or arrow keys: move / drive.
- Shift: sprint on foot.
- E: enter/exit the red car; deliver parcel at the destination.
- Drag mouse: orbit camera.
- Mouse wheel: zoom.
- N: day/night.
- Mobile: on-screen directional and action buttons.

## Run and requirements
Open the deployed URL in a modern WebGL-capable browser with internet access. Three.js 0.170.0 is loaded from jsDelivr, so the first load requires access to that public CDN. No API key or paid service is used.

## Engineering status
This is a first browser-playable vertical slice, not an AAA production or a finished GTA-scale world. It uses procedural geometry and a compact simulation. It has not been tested on the user's exact PC or across a broad device matrix. The automated check validates HTML structure, required systems and JavaScript syntax; it is not a substitute for hands-on gameplay/performance testing.

## Next engineering milestones
1. Validate actual browser play and profile frame time on the target PC.
2. Improve asset quality with licensed, original character/vehicle/building models.
3. Add pedestrian interaction, schedules, navmesh-based movement and traffic rules.
4. Add interiors, region streaming, persistence and mission scripting.
5. Build a native desktop version only after target GPU/VRAM and engine benchmarks are known.

## Licence and third-party notice
ONE AI gameplay code and procedural content in this page are original project work. Three.js is an external open-source dependency loaded from jsDelivr; see https://github.com/mrdoob/three.js and its licence. No proprietary game assets or code are included.
