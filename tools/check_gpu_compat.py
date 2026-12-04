#!/usr/bin/env python3
"""Diagnose whether the installed PyTorch CUDA build includes the local GPU architecture."""
import sys

try:
    import torch
except Exception as exc:
    print(f"[ERROR] Cannot import PyTorch: {exc}")
    print("Install the project environment first, then run: uv run python tools/check_gpu_compat.py")
    sys.exit(2)

print(f"PyTorch: {torch.__version__}")
print(f"PyTorch CUDA runtime: {torch.version.cuda}")
print(f"CUDA available: {torch.cuda.is_available()}")

if not torch.cuda.is_available():
    print("[WARN] PyTorch cannot access CUDA. Check NVIDIA driver and the installed torch wheel.")
    sys.exit(1)

arch_list = torch.cuda.get_arch_list()
print(f"Compiled CUDA architectures: {', '.join(arch_list) or '(none reported)'}")

for i in range(torch.cuda.device_count()):
    props = torch.cuda.get_device_properties(i)
    major, minor = props.major, props.minor
    sm = f"sm_{major}{minor}"
    vram = props.total_memory / (1024 ** 3)
    print(f"GPU {i}: {props.name}")
    print(f"  Compute capability: {major}.{minor} ({sm})")
    print(f"  VRAM: {vram:.2f} GiB")
    if sm not in arch_list:
        print("  [WARNING] This PyTorch build does not list this GPU architecture.")
        print("  CUDA inference may fail with 'no kernel image is available'.")
        if major == 6 and minor == 1:
            print("  GTX 1060 / Pascal users: try a PyTorch 2.8 CUDA 12.6 (cu126) wheel,")
            print("  which retains Pascal support; the 2.8 cu128 official wheels dropped it.")
    else:
        print("  [OK] Architecture is listed in this PyTorch build.")

print("\nThis is an architecture-level check only; it does not guarantee that every")
print("IndexTTS model operation fits in VRAM or works correctly on this GPU.")
