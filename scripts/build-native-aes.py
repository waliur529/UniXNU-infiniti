#!/usr/bin/env python3
"""Compile drivers/NativeAES/NativeAES.cpp into build/native-aes/NativeAES.o."""
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
recipe = root / 'build/xnu/ios-obj/DEVELOPMENT_ARM64_BCM2837/iokit/DEVELOPMENT/IOPlatformExpert.cpo.json'
record = json.loads(recipe.read_text().strip().rstrip(','))

aes_dir = root / 'drivers/NativeAES'
out = root / 'build/native-aes'
out.mkdir(parents=True, exist_ok=True)
obj = out / 'NativeAES.o'

args = iter(record['arguments'])
cmd = []
for v in args:
    if v == record['file']:
        cmd.append(str(aes_dir / 'NativeAES.cpp'))
    elif v == '-o':
        next(args)
        cmd.extend(['-o', str(obj)])
    elif v in ('-MF', '-MJ', '-MT', '-MQ'):
        next(args)
    elif v not in ('-MD', '-MMD', '-MP'):
        cmd.append(v)

cmd.extend(['-I', str(aes_dir), '-Wno-error'])
subprocess.run(cmd, cwd=record['directory'], check=True)
print(obj)
