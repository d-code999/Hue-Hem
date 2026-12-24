# Comic 3D: solid characters and rooms, inked like a comic
Asked for by Divya, 24 Dec 2026. Our own code on Blender (free, `pip install bpy OpenEXR scipy pillow`).
- `kit.py`: forms, cloth, heads. Faces are drawn shapes wrapped on the head.
- `chair.py OUT 50|100`: the chair scene (22 s at half size, about 65 s at full, with another job running).
- `ink.py OUT`: three-tone paint, plum shadow, dots only in the soft shadow edge, ink lines by weight, window light.
Colour rule: a cloth never changes a character's skin tone or light.
- `room.py`: Ms. Hem's studio. `act.py`: movement (soft timing, blinks, lagging hair, falling cloth, hands, camera).
- `chair_move.py OUT 67 0 55 1`: Tia's movement test, 12 drawings a second.
- `indigo/study.py OUT 67 first last step`: indigo opening, 0 to 10.3 s. `indigo/finish.py`: captions and sound.
- Each frame folder is inked with `ink.py`; a `look.json` beside it sets that room's shadow and distance colours.
Status: look and Tia's script approved 24 Dec 2026. Movement waiting for Divya.
Known limits: cape is plain, fingers are close together, magazine covers have no faces, Rhea not designed.
Two outside skills were found (blender-2d-cartoon, toon-explainer) but not downloaded or read: access was refused.
