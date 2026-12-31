import cv2,json,sys,numpy as np,mediapipe as mp
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
o=V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='fl.task'),running_mode=V.RunningMode.VIDEO,min_face_detection_confidence=.3,min_tracking_confidence=.4)
d=V.FaceLandmarker.create_from_options(o); c=cv2.VideoCapture(sys.argv[1]); out=[];n=0
while True:
    ok,f=c.read()
    if not ok: break
    x0,y0,w,h=800,60,900,760; f=f[y0:y0+h,x0:x0+w]
    r=d.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB).copy()),int(n*1000/30))
    if r.face_landmarks:
        l=r.face_landmarks[0]; p=lambda i:(l[i].x*w+x0,l[i].y*h+y0,l[i].z*w); out.append([p(10),p(152),p(234),p(454),p(168),p(1)])
    else: out.append(None)
    n+=1
json.dump(out,open(sys.argv[2],'w')); print(n,sum(q is None for q in out))
