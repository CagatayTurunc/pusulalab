"""Masaüstü renkli nesne deneyi: kamera/video, HSV, geometri ve süre gösterimi."""
import argparse
from datetime import datetime
from pathlib import Path
import time
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def detect(frame, lower=(40, 80, 60), upper=(85, 255, 255), min_area=100):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, np.array(lower, np.uint8), np.array(upper, np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contours = [c for c in contours if cv2.contourArea(c) >= min_area]
    box = cv2.boundingRect(max(contours, key=cv2.contourArea)) if contours else None
    return box, mask


def lock_condition(box, width, height, ratio=0.06):
    if box is None:
        return False
    x, y, w, h = box
    cx, cy = x + w / 2, y + h / 2
    inside = .25 * width <= cx <= .75 * width and .10 * height <= cy <= .90 * height
    large = w / width >= ratio or h / height >= ratio
    return inside and large


class LockTimer:
    def __init__(self):
        self.start = None

    def update(self, active, now):
        if not active:
            self.start = None
            return 0.0
        if self.start is None:
            self.start = now
        return max(0.0, now - self.start)


def load_font(path=None):
    candidates = [path] if path else []
    candidates += ['/System/Library/Fonts/Supplemental/Arial.ttf',
                   '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
                   'C:/Windows/Fonts/arial.ttf']
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return ImageFont.truetype(candidate, 22)
    raise FileNotFoundError('Türkçe destekli bir TTF dosyasını --font ile belirtin.')


def annotate(frame, box, active, elapsed, font, stamp=None):
    h, w = frame.shape[:2]
    cv2.rectangle(frame, (round(.25*w), round(.10*h)),
                  (round(.75*w), round(.90*h)), (255, 210, 60), 2)
    if box is not None:
        x, y, bw, bh = box
        cv2.rectangle(frame, (x, y), (x+bw-1, y+bh-1), (0, 0, 255), 2)
    im = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(im)
    stamp = stamp or datetime.now().strftime('%H:%M:%S.%f')[:-3]
    clock_width = draw.textbbox((0, 0), stamp, font=font)[2]
    draw.rectangle((w-clock_width-24, 5, w-5, 38), fill='black')
    draw.text((w-clock_width-14, 8), stamp, fill='white', font=font)
    label = f'{"KİLİT VAR" if active else "KİLİT YOK"} | {elapsed:.3f} s'
    draw.rectangle((8, h-43, min(w-8, 390), h-6), fill='black')
    draw.text((15, h-40), label, fill='#70ff80' if active else 'white', font=font)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


def run(args):
    if not .05 <= args.ratio <= 1:
        raise ValueError('--ratio 0.05 ile 1 arasında olmalı.')
    cap = cv2.VideoCapture(int(args.source) if args.source.isdecimal() else args.source)
    if not cap.isOpened():
        raise RuntimeError('Kaynak açılamadı. Dosya yolunu veya kamera iznini kontrol edin.')
    font, timer = load_font(args.font), LockTimer()
    writer = None
    fps = cap.get(cv2.CAP_PROP_FPS)
    fps = fps if np.isfinite(fps) and fps > 0 else 30.0
    frame_count, active_count, max_lock = 0, 0, 0.0
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            started = time.monotonic()
            box, _ = detect(frame, tuple(args.lower), tuple(args.upper), args.min_area)
            active = lock_condition(box, frame.shape[1], frame.shape[0], args.ratio)
            # Dosyayı tekrar oynatmak da aynı sayaç sonucunu üretir; kamera gerçek süre kullanır.
            now = started if args.source.isdecimal() else frame_count / fps
            elapsed = timer.update(active, now)
            active_count += int(active)
            max_lock = max(max_lock, elapsed)
            out = annotate(frame, box, active, elapsed, font)
            if args.output:
                if writer is None:
                    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
                    writer = cv2.VideoWriter(args.output, cv2.VideoWriter_fourcc(*'MJPG'), fps,
                                             (frame.shape[1], frame.shape[0]))
                    if not writer.isOpened():
                        raise RuntimeError('Video yazıcısı açılamadı; .avi çıktı kullanın.')
                writer.write(out)
            frame_count += 1
            if not args.headless:
                cv2.imshow('Renkli nesne deneyi - Q ile cikis', out)
                wait = max(1, int(1000/fps - 1000*(time.monotonic()-started)))
                if cv2.waitKey(wait) & 0xff == ord('q'):
                    break
    finally:
        cap.release()
        if writer is not None:
            writer.release()
        cv2.destroyAllWindows()
    if frame_count == 0:
        raise RuntimeError('Kaynaktan hiç kare okunamadı.')
    print(f'Kare: {frame_count}; koşulu sağlayan: {active_count}; en uzun süre: {max_lock:.3f} s')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source', default='0', help='Kamera indeksi veya video yolu')
    p.add_argument('--output', help='İşaretli .avi dosyası')
    p.add_argument('--headless', action='store_true')
    p.add_argument('--font', help='Türkçe karakter destekli TTF yolu')
    p.add_argument('--ratio', type=float, default=.06)
    p.add_argument('--lower', type=int, nargs=3, default=[40, 80, 60], metavar=('H', 'S', 'V'))
    p.add_argument('--upper', type=int, nargs=3, default=[85, 255, 255], metavar=('H', 'S', 'V'))
    p.add_argument('--min-area', type=float, default=100)
    a = p.parse_args()
    if not (0 <= a.lower[0] <= a.upper[0] <= 179 and
            all(0 <= a.lower[i] <= a.upper[i] <= 255 for i in (1, 2)) and a.min_area >= 0):
        p.error('HSV sınırları veya min-area geçersiz.')
    run(a)
