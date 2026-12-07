#!/usr/bin/env python3
"""Compile NativeLegacyDisplay.cpp using XNU's recorded IOKit flags."""
import json
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
target = sys.argv[1] if len(sys.argv) > 1 else ''
if target != 'NativeLegacyDisplay':
    raise SystemExit(f'Unsupported driver target: {target}')

headers = list((root / 'build').glob('*/OriginalLegacyFramebufferABI.h'))
if not headers:
    raise SystemExit('OriginalLegacyFramebufferABI.h not found under build/')
out = headers[0].parent

recipe = root / 'build/xnu/ios-obj/DEVELOPMENT_ARM64_BCM2837/iokit/DEVELOPMENT/IOPlatformExpert.cpo.json'
record = json.loads(recipe.read_text().strip().rstrip(','))

driver_dir = root / 'drivers/NativeMobileDisplay'
obj = out / 'NativeLegacyDisplay.o'

args = iter(record['arguments'])
cmd = []
for v in args:
    if v == record['file']:
        cmd.append(str(driver_dir / 'NativeLegacyDisplay.cpp'))
    elif v == '-o':
        next(args)
        cmd.extend(['-o', str(obj)])
    elif v in ('-MF', '-MJ', '-MT', '-MQ'):
        next(args)
    elif v not in ('-MD', '-MMD', '-MP'):
        cmd.append(v)

cmd.extend(['-I', str(out), '-I', str(driver_dir), '-Wno-error'])
subprocess.run(cmd, cwd=record['directory'], check=True)
print(obj)
