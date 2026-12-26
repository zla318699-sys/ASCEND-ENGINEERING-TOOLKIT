# Motion and 3D opportunities — PROPOSED

No actual third-party motion/audio/3D behavior measured. Review [source records](APPLICATION_INDEX.md); principles from Rive, PhET, Labster, Spline, Rooms, visionOS only, no copying or asset import. No WebGL by default on low-memory device. CSS/SVG/Motion first, React Flow where topology semantics justify. Separate interface motion (110–240ms typical ADE tokens) from slow, controllable instructional playback.

| Event | Original 2D first | Optional 3D / condition | Semantics/test |
|---|---|---|---|
| Start/resume lesson | focus anchor + subtle state transition | none | exact prior step after reload, no scroll/focus jump |
| Correct/incorrect recall | small check or error text and icon, visible source | none | answer hidden until submit; event exactly once; feedback announced |
| Switching frame/STP | SVG arrows / React Flow edge highlight plus MAC table and port state | optional labelled network rack only if same state; no vendor models | root election and learning rules from authorized material; reset/pause/step/replay; keyboard text table equivalent |
| Processor | register/ALU step diagram, instruction lane | original component explode/isolate, lazy Three/R3F/Drei | canonical deterministic educational event, label selection and 2D equivalent |
| Computer Services | step-labelled schematic | own PC shape optional, never proprietary CAD | show only verified curriculum details; accessible inspection |
| Database | synthetic ERD and query trace | none | PGlite or mock only if justified, never live app DB |
| Visual Basic | code & predictable output/highlight | none | no arbitrary untrusted code; source-aligned examples |
| Windows & Reports | schematic file/flow or source-linked editor | none | no operating-system UI clone; text equivalent |
| Terrarium/progress | event-controlled original CSS/SVG still | optional one low-poly plant | no duplicate growth, no idle/offscreen animation or default automatic WebGL |
| Memory Palace | ordered concept list, nested breadcrumb | lazy original hotspot room after user chooses | common concept IDs; no 3D-only completion route, static fallback |

Avoid flashing, autoplay, involuntary parallax and idle loop. prefers-reduced-motion yields instantaneous/static state, but preserve equivalent educational controls. No unlicensed sound; no default audio. Use Lottie only asset-specific license plus measured bundle benefit; React Spring only if Motion cannot meet a validated physics requirement; no duplicate engines by default. Verify graphics disposed on route exit and no offscreen rendering. See [performance gates](ACCESSIBILITY_AND_PERFORMANCE.md).
