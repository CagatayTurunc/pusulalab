"""Aynı girdide üç hız eşiğini çalıştır ve ortak satırlarda karşılaştır.

Repo kökünden: python -m gorev1.compare_thresholds --output results/my-comparison
"""
import argparse
import contextlib
import hashlib
import importlib.metadata
import io
import json
import platform
from pathlib import Path

import numpy as np

from .clean_gnss import clean, run


def compare(source, output, actor='unspecified'):
    source, output = Path(source), Path(output)
    output.mkdir(parents=True, exist_ok=True)
    data = np.atleast_1d(np.genfromtxt(source, delimiter=',', names=True))
    raw = np.column_stack([data['gnss_x_m'], data['gnss_y_m']])
    truth = np.column_stack([data['true_x_m'], data['true_y_m']])
    thresholds = (15.0, 20.0, 30.0)
    records, routes = [], []
    for threshold in thresholds:
        folder = output / f'speed-{int(threshold)}'
        log = io.StringIO()
        with contextlib.redirect_stdout(log):
            metrics = run(source, folder, threshold)
        (folder / 'terminal.txt').write_text(log.getvalue(), encoding='utf-8')
        route, _ = clean(data['time_s'], raw, threshold)
        routes.append(route)
        records.append(metrics)
    # Her üç çıktı VE ham veride mevcut, gerçek konumu bilinen tek ortak küme.
    shared = np.isfinite(truth).all(axis=1) & np.isfinite(raw).all(axis=1)
    for route in routes:
        shared &= np.isfinite(route).all(axis=1)
    mean_error = lambda route: (
        float(np.linalg.norm(route[shared] - truth[shared], axis=1).mean())
        if shared.any() else None
    )
    for record, route in zip(records, routes):
        record['shared_all_clean_mean_error_m'] = mean_error(route)
    summary = {
        'actor': actor,
        'source': source.as_posix(),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'python': platform.python_version(),
        'packages': {p: importlib.metadata.version(p) for p in ('numpy', 'matplotlib')},
        'shared_all_rows': int(shared.sum()),
        'shared_all_times_s': data['time_s'][shared].tolist(),
        'shared_all_raw_mean_error_m': mean_error(raw),
        'runs': records,
    }
    (output / 'comparison.json').write_text(
        json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8'
    )
    print('Eşik | Sıçrama | Dolu çıktı | Tüm sonlu çıktı hatası | Ortak küme hatası')
    for record in records:
        full = record['clean_mean_error_m']
        common = record['shared_all_clean_mean_error_m']
        full_text = f'{full:.4f}' if full is not None else 'yok'
        common_text = f'{common:.4f}' if common is not None else 'yok'
        print(f"{record['max_speed_m_s']:g} m/s | {record['jumps']} | "
              f"{record['clean_evaluated_rows']}/{record['rows']} | "
              f'{full_text} m | {common_text} m')
    print(f'Ortak küme: {shared.sum()} satır; ayrıntı: {output / "comparison.json"}')
    return summary


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', default='data/temel_gorev1_gnss_verisi.csv')
    parser.add_argument('--output', required=True)
    parser.add_argument('--actor', default='unspecified', help='Koşumu yapan kişi/araç; kişisel deney iddiası üretmez')
    args = parser.parse_args()
    compare(args.input, args.output, args.actor)
