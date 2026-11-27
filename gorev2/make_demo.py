"""Sentetik test videosu; gerçek kamera deneyi olarak sunulmamalıdır."""
from pathlib import Path
import cv2
import numpy as np


def main():
    path = Path('data/color_demo.avi')
    path.parent.mkdir(exist_ok=True)
    out = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*'MJPG'), 30, (960, 540))
    if not out.isOpened():
        raise RuntimeError('MJPG video yazıcısı açılamadı.')
    for i in range(300):
        frame = np.full((540, 960, 3), 35, np.uint8)
        # 0-2 s dışarıda; 2-5 s içeride; 5-6 s kayıp; 6-8 s küçük; 8-10 s içeride.
        if i < 60:
            cv2.circle(frame, (130, 270), 35, (0, 255, 0), -1)
        elif i < 150 or i >= 240:
            cv2.circle(frame, (480, 270), 35, (0, 255, 0), -1)
        elif 180 <= i < 240:
            cv2.circle(frame, (480, 270), 8, (0, 255, 0), -1)
        cv2.putText(frame, 'SENTETIK TEST / SYNTHETIC', (15, 35), cv2.FONT_HERSHEY_SIMPLEX, .6, (220,220,220), 1)
        out.write(frame)
    out.release()
    print(path)


if __name__ == '__main__':
    main()
