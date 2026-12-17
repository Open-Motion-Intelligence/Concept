#!/usr/bin/env python3
"""Standalone synthetic event alignment and portable bundle demonstration."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import shutil

HERE = Path(__file__).resolve().parent
FILES = ('shots.csv', 'imu.csv', 'anchors.csv')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rows(path, columns):
    with path.open(newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(columns):
            raise ValueError(f'Unexpected header: {path.name}')
        rows = list(reader)
    if not rows or any(None in r or any(v is None or v == '' for v in r.values()) for r in rows):
        raise ValueError(f'Invalid rows: {path.name}')
    return rows


def num(x):
    n = float(x)
    if not math.isfinite(n):
        raise ValueError('Non-finite measurement')
    return n


def fit_clock(anchors):
    if len(anchors) < 2:
        raise ValueError('At least two independent anchors required')
    xs, ys = zip(*anchors)
    if any(b <= a for a, b in zip(xs, xs[1:])) or any(b <= a for a, b in zip(ys, ys[1:])):
        raise ValueError('Anchors must be strictly increasing in both clocks')
    xm, ym = sum(xs)/len(xs), sum(ys)/len(ys)
    scale = sum((x-xm)*(y-ym) for x,y in anchors)/sum((x-xm)**2 for x in xs)
    offset = ym-scale*xm
    residual = max(abs(scale*x+offset-y) for x,y in anchors)
    if not all(math.isfinite(x) for x in (scale, offset, residual)) or scale <= 0 or residual > .01:
        raise ValueError('Clock fit outside synthetic acceptance bound')
    return scale, offset, residual


def compute(inputs):
    anchors = [(num(r['device_s']),num(r['reference_s'])) for r in read_rows(inputs/'anchors.csv', ('device_s','reference_s'))]
    scale, offset, residual = fit_clock(anchors)
    shots = read_rows(inputs/'shots.csv', ('shot_id','reference_s','ball_speed_m_s'))
    imu = read_rows(inputs/'imu.csv', ('event_id','device_s','angular_speed_rad_s'))
    for records, key in [(shots,'shot_id'),(imu,'event_id')]:
        if len({r[key] for r in records}) != len(records):
            raise ValueError('Duplicate event identity')
    converted=[]
    for r in imu:
        t = num(r['device_s'])
        if not anchors[0][0] <= t <= anchors[-1][0]:
            raise ValueError('Extrapolation outside anchor interval')
        converted.append((r, scale*t+offset))
    results=[]; used=set()
    for shot in shots:
        t=num(shot['reference_s'])
        if not anchors[0][1] <= t <= anchors[-1][1]:
            raise ValueError('Shot outside anchor interval')
        candidates=[(r, rt) for r,rt in converted if abs(rt-t) <= .05]
        if len(candidates) != 1:
            raise ValueError('Missing or ambiguous event match')
        r,rt=candidates[0]
        if r['event_id'] in used:
            raise ValueError('Event reused across shots')
        used.add(r['event_id'])
        results.append({'shot_id':shot['shot_id'],'motion_event_id':r['event_id'],
                        'motion_native_s':num(r['device_s']),'motion_reference_s':round(rt,9),
                        'match_delta_s':round(rt-t,9),'ball_speed_m_s':num(shot['ball_speed_m_s']),
                        'angular_speed_rad_s':num(r['angular_speed_rad_s'])})
    return {'scale':scale,'offset_s':offset,'max_anchor_residual_s':residual,
            'anchor_count':len(anchors),'association_tolerance_s':.05,
            'uncertainty':'Not established; synthetic anchors only. Residual is not physical accuracy.'}, results


def create_bundle(inputs, out):
    mapping, matches = compute(inputs)
    out.mkdir(parents=True, exist_ok=False)
    originals=[]
    for name in FILES:
        dest=out/'originals'/name
        dest.parent.mkdir(exist_ok=True)
        shutil.copyfile(inputs/name, dest)
        originals.append({'path':f'originals/{name}','sha256':digest(dest),'status':'simulated'})
    result={'method':'synthetic-event-association/0.1','input_digests':{x['path']:x['sha256'] for x in originals},
            'status':'derived','units':{'motion_native_s':'s','motion_reference_s':'s','match_delta_s':'s',
            'ball_speed_m_s':'m/s','angular_speed_rad_s':'rad/s'},'matches':matches}
    result_path = out / 'result.json'
    result_path.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n',
                           encoding='utf-8', newline='\n')
    manifest={'profile':'omi.example-session/0.1','session_id':'synthetic-golf-001','visibility':'private-by-default (illustrative metadata only)',
              'originals':originals,'clock_mapping':mapping,'result':{'path':'result.json','sha256':digest(result_path)}}
    (out / 'manifest.json').write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n',
                                       encoding='utf-8', newline='\n')
    return manifest


def verify_bundle(out):
    manifest=json.loads((out/'manifest.json').read_text())
    expected={f'originals/{name}' for name in FILES}
    records=manifest['originals']
    if manifest['profile']!='omi.example-session/0.1' or len(records)!=len(expected) or {r['path'] for r in records}!=expected or manifest['result']['path']!='result.json':
        raise ValueError('Unexpected bundle profile or paths')
    for item in records+[manifest['result']]:
        path=out/item['path']
        if path.is_symlink() or not path.is_file() or digest(path)!=item['sha256']:
            raise ValueError('Digest mismatch: '+item['path'])
    result=json.loads((out/'result.json').read_text())
    if result['input_digests']!={r['path']:r['sha256'] for r in records}:
        raise ValueError('Result provenance mismatch')
    return manifest


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--inputs',type=Path,default=HERE/'fixtures')
    p.add_argument('--out',type=Path,required=True,help='New directory; existing directories are not overwritten')
    args=p.parse_args()
    create_bundle(args.inputs,args.out)
    verify_bundle(args.out)
    print('Synthetic bundle written and digests verified:',args.out)
