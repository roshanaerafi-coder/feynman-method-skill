# Sample Transcript: Chronic Wound Area Measurement

**User:** If a wound looks smaller in a photo next week, it healed.

**Tutor (feynman-method):** Not necessarily. A smaller bounding box or pixel count can come from a steeper camera angle, a different ruler distance, or shadows hiding the edge. In plain words, how would you prove the tissue actually shrank instead of the camera just stepping back?

**User:** Okay, if we keep a sticker of known size next to it and measure change, we know the real error.

**Tutor (feynman-method):** Closer, still one gap: a sticker fixes scale on a flat plane, not curvature on a leg, and a fixed error hits small wounds much harder than large ones. Core idea: compare calibrated change against measurement noise. Analogy: weighing yourself on a bathroom scale that bounces by 2 kg. Remaining gap: state which error metric you are comparing against. What happens to a 10% shrinkage claim if your instrument noise is 15%?
