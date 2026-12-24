# Comic 3D: solid characters and rooms, inked like a comic
Asked for by Divya, 24 Dec 2026. Our own code on Blender (free, `pip install bpy OpenEXR scipy pillow`).
- `kit.py`: forms, cloth, heads. Faces are drawn shapes wrapped on the head.
- `chair.py OUT 50|100`: the chair scene (22 s at half size, about 65 s at full, with another job running).
- `ink.py OUT`: three-tone paint, plum shadow, dots only in the soft shadow edge, ink lines by weight, window light.
Colour rule: a cloth never changes a character's skin tone or light.
Status: look test only. No movement tested. Next: a 3 second movement test (Ms. Hem drops a cloth, Tia blinks and looks up).
Known limits: cape is plain, fingers are close together, magazine covers have no faces, Rhea not designed.
Two outside skills were found (blender-2d-cartoon, toon-explainer) but not downloaded or read: access was refused.
