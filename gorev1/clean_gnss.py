"""Çevrimdışı GNSS temizleme deneyi; gerçek konum yalnız değerlendirmede kullanılır."""
import argparse
import csv
import json
from pathlib import Path
import numpy as np


def clean(t, xy, max_speed=30.0):
    t, xy = np.asarray(t, float), np.asarray(xy, float)
    if t.ndim != 1 or len(t) < 2 or xy.shape != (len(t), 2):
        raise ValueError('En az iki satır ve Nx2 konum gerekli.')
    if not np.all(np.isfinite(t)) or np.any(np.diff(t) <= 0):
        raise ValueError('Zaman sonlu, benzersiz ve kesin artan olmalı.')
    if not np.isfinite(max_speed) or max_speed <= 0:
        raise ValueError('Hız eşiği pozitif ve sonlu olmalı.')
    valid = np.isfinite(xy).all(axis=1)
    status = np.where(valid, 'accepted', 'missing').astype(object)
    accepted = np.zeros(len(t), dtype=bool)
    last = None
    for i in range(len(t)):
        if not valid[i]:
            continue
        # Son ham satır değil, son KABUL EDİLEN ölçüm referans alınır.
        if last is not None:
            speed = np.linalg.norm(xy[i] - xy[last]) / (t[i] - t[last])
            if speed > max_speed:
                status[i] = 'jump'
                continue
        accepted[i] = True
        last = i
    if accepted.sum() < 2:
        raise ValueError('İnterpolasyon için iki geçerli nokta bulunamadı.')
    out = np.column_stack([
        np.interp(t, t[accepted], xy[accepted, axis], left=np.nan, right=np.nan)
        for axis in (0, 1)
    ])
    # Uçta veri yoksa iki taraflı interpolasyon yapılamaz; sessizce ekstrapole etme.
    return out, status


def run(source, output, max_speed=30.0):
    rows = np.genfromtxt(source, delimiter=',', names=True)
    required = {'time_s', 'true_x_m', 'true_y_m', 'gnss_x_m', 'gnss_y_m'}
    if not required.issubset(rows.dtype.names or ()):
        raise ValueError('CSV sütunları ödev şemasıyla uyuşmuyor.')
    rows = np.atleast_1d(rows)
    t = rows['time_s']
    raw = np.column_stack([rows['gnss_x_m'], rows['gnss_y_m']])
    truth = np.column_stack([rows['true_x_m'], rows['true_y_m']])
    fixed, status = clean(t, raw, max_speed)
    truth_ok = np.isfinite(truth).all(axis=1)
    raw_ok = np.isfinite(raw).all(axis=1) & truth_ok
    fixed_ok = np.isfinite(fixed).all(axis=1) & truth_ok
    common = raw_ok & fixed_ok
    error_raw = np.linalg.norm(raw - truth, axis=1)
    error_fixed = np.linalg.norm(fixed - truth, axis=1)
    mean = lambda values, mask: float(values[mask].mean()) if mask.any() else None
    metrics = {
        'rows': len(t), 'missing': int(np.sum(status == 'missing')),
        'jumps': int(np.sum(status == 'jump')), 'accepted': int(np.sum(status == 'accepted')),
        'max_speed_m_s': max_speed,
        'jump_times_s': t[status == 'jump'].tolist(),
        'raw_mean_error_m': mean(error_raw, raw_ok), 'raw_evaluated_rows': int(raw_ok.sum()),
        'clean_mean_error_m': mean(error_fixed, fixed_ok), 'clean_evaluated_rows': int(fixed_ok.sum()),
        'common_raw_mean_error_m': mean(error_raw, common),
        'common_clean_mean_error_m': mean(error_fixed, common),
        'common_evaluated_rows': int(common.sum()),
        'unfilled_rows': int(np.sum(~np.isfinite(fixed).all(axis=1)))
    }
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    with (output / 'cleaned.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['time_s', 'gnss_x_m', 'gnss_y_m', 'clean_x_m', 'clean_y_m', 'status'])
        writer.writerows([t[i], *raw[i], *fixed[i], status[i]] for i in range(len(t)))
    (output / 'metrics.json').write_text(json.dumps(metrics, indent=2, allow_nan=False))
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.plot(*truth.T, color='black', lw=2, label='Gerçek rota')
    ax.plot(*raw.T, '.--', color='tomato', alpha=.6, label='Ham GNSS')
    ax.plot(*fixed.T, color='royalblue', lw=1.5, label='Temiz rota')
    ax.set(xlabel='X (m)', ylabel='Y (m)', title='GNSS temizleme: hız eşiği ve doğrusal interpolasyon')
    ax.axis('equal')
    ax.grid(alpha=.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output / 'route.png', dpi=170)
    plt.close(fig)
    print(json.dumps(metrics, indent=2, ensure_ascii=False))
    return metrics


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', default='data/temel_gorev1_gnss_verisi.csv')
    parser.add_argument('--output', default='results/gorev1')
    parser.add_argument('--max-speed', type=float, default=30.0, help='m/s; tasarım parametresi')
    args = parser.parse_args()
    run(args.input, args.output, args.max_speed)
