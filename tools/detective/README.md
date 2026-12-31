Intro detective look (A2 clip): the cartoon hat follows the head and the room goes dark and foggy until "I am Aiman".
Work in a scratch folder beside the project (bake.py reads `../proj3/`; change `P` to the project path):
1. `python track.py A2.mp4 a2.json` (mediapipe, `fl.task` = face_landmarker.task from Google's model storage)
2. `python hat.py` draws the three hat frames; `python bake.py 0 0 20,300,900` previews frames in bk.jpg
3. `python bake.py 0 2036 out.mp4`, then copy the audio of the original A2.mp4 and replace assets/footage/A2.mp4. Never run it on a clip that already has the hat.
