"""Sentetik videoda tespit ve uygun durumun ayrı koşullar olduğunu doğrula.

Repo kökünden: python -m gorev2.verify_demo
Kamera açmaz; make_demo.py ile üretilen sabit 300 karelik girdiyi kullanır.
"""
import argparse
import json
from pathlib import Path
import cv2
from .color_demo import detect, lock_condition, LockTimer


def verify(source, output):
    capture = cv2.VideoCapture(str(source))
    if not capture.isOpened():
        raise RuntimeError('Video açılamadı; önce python gorev2/make_demo.py çalıştırın.')
    fps = capture.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        capture.release()
        raise RuntimeError('Video FPS değeri pozitif olmalı.')
    states, boxes, durations = [], [], []
    timer = LockTimer()
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            box, _ = detect(frame)
            active = lock_condition(box, frame.shape[1], frame.shape[0])
            durations.append(timer.update(active, len(states) / fps))
            states.append(active)
            boxes.append(box is not None)
    finally:
        capture.release()
    if len(states) != 300 or abs(fps - 30) > .01:
        raise RuntimeError('Bu kontrol make_demo.py çıktısı olan 300 kare / 30 FPS video içindir.')
    cases = []
    for name, start, stop, expected_boxes, expected_active in [
        ('outside', 0, 60, 60, 0),
        ('inside', 60, 150, 90, 90),
        ('missing', 150, 180, 0, 0),
        ('small', 180, 240, 60, 0),
        ('inside_again', 240, 300, 60, 60),
    ]:
        observed_boxes = sum(boxes[start:stop])
        observed_active = sum(states[start:stop])
        cases.append({
            'case': name, 'frames': [start, stop-1],
            'expected_detected': expected_boxes, 'observed_detected': observed_boxes,
            'expected_active': expected_active, 'observed_active': observed_active,
            'passed': (observed_boxes, observed_active) == (expected_boxes, expected_active),
        })
    reset_ok = durations[150] == 0 and durations[240] == 0
    passed = reset_ok and all(case['passed'] for case in cases)
    record = {
        'source_kind': 'synthetic', 'camera_opened': False,
        'source': str(source), 'frames': len(states), 'fps': fps,
        'cases': cases, 'timer_reset_passed': reset_ok, 'passed': passed,
    }
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(record, indent=2), encoding='utf-8')
    for case in cases:
        print(f"{case['case']}: tespit {case['observed_detected']}, "
              f"uygun durum {case['observed_active']}; "
              f"{'GEÇTİ' if case['passed'] else 'BAŞARISIZ'}")
    print('Sayaç sıfırlama:', 'GEÇTİ' if reset_ok else 'BAŞARISIZ')
    if not passed:
        raise RuntimeError('En az bir kabul kontrolü başarısız; JSON kaydını inceleyin.')
    return record


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', default='data/color_demo.avi')
    parser.add_argument('--output', default='results/gorev2/acceptance.json')
    args = parser.parse_args()
    verify(args.source, args.output)
