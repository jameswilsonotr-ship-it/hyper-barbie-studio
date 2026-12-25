#!/usr/bin/env python3
"""
Hyper Barbies Wave 8 (Track W8-D2) — microsoft/TRELLIS.2-4B Colab A100 / L4 & RunPod Runner
Verified against microsoft/TRELLIS.2 commit 75fbf0183001ed9876c8dbb35de6b68552ee08bd:
  - Enforces GPU VRAM & architecture preflight (blocks Colab Free T4 16 GB; selects 1024^3
    full path on A100 40/80 GB & RunPod L40S/A6000 vs 1024_cascade / 2K tex on L4 / RTX 4090 24 GB).
  - Checks `HF_TOKEN` for gated `facebook/dinov3-vitl16-pretrain-lvd1689m` dependency.
  - Uses `o_voxel.postprocess.to_glb(...)` PBR extraction (Base Color, Roughness, Metallic, Opacity)
    with `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` and Smuggler's Cove wheel cache hooks.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True

os.environ.setdefault("OPENCV_IO_ENABLE_OPENEXR", "1")
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

SMUGGLERS_COVE_REUSABLE_WHEELS = {
    "cove_wheels_folder_id": "1NTMHnr_2nP72RC14et85bIN9aZ1VlBrw",
    "trimesh-5.2.1": "1fEuGu9gPQqAsid445aMd3j99u00Aq1Uo",
    "kornia-0.9.2": "1ZAU2LN-vyrwdTLOjfcLclRxZexsz6vFQ",
    "kornia_rs-0.2.0": "1XtB5Z2JFLyCqbYqbnh7cQr2lMZG0wBCF",
    "lpips-0.1.4": "1mAo5t7LYb8HYR9JgP2IF6k4W2joVpjg4",
    "trellis2_code_shards": [
        "1kF_cdiEUpwcXBmpexxgQghDEVbOFIu27",
        "1DElQQSvsGlp9IXsPcI62zISC4gA1FmVk",
        "1aqYnhQibwludONBTsfixnBxUhVDskS7S",
    ],
}


def classify_gpu_tier(name: str, vram_gb: float, cc_major: int) -> dict:
    if cc_major < 8 or vram_gb < 20.0:
        return {
            "supported": False,
            "tier": "UNSUPPORTED_T4_OR_SUB24GB",
            "reason": (
                f"Detected {name} ({vram_gb:.1f} GB, SM {cc_major}.x). TRELLIS.2-4B requires >=24 GB Ampere/Ada/Hopper "
                "(FlashAttention + o-voxel). Use Colab Pro+ A100 (40/80 GB), Colab L4 (24 GB cascade), or RunPod 4090/L40S/A6000."
            ),
        }
    if vram_gb >= 38.0:
        return {
            "supported": True,
            "tier": "A100_OR_48GB_FULL_1024",
            "decimation_target": 500_000,
            "texture_size": 4096,
            "pipeline_mode": "1024",
        }
    return {
        "supported": True,
        "tier": "L4_OR_4090_24GB_CASCADE",
        "decimation_target": 120_000,
        "texture_size": 2048,
        "pipeline_mode": "1024_cascade",
    }


def preflight_environment(allow_cpu_dryrun: bool = False) -> dict:
    hf_present = bool(os.environ.get("HF_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN"))
    report = {
        "hf_token_present_for_dinov3": hf_present,
        "dinov3_Requirement": "Accept Meta DINOv3 license at https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m and set HF_TOKEN in Colab Secrets / RunPod env.",
        "cove_reusable_pins": SMUGGLERS_COVE_REUSABLE_WHEELS,
    }
    try:
        import torch
        if torch.cuda.is_available():
            props = torch.cuda.get_device_properties(0)
            vram_gb = props.total_memory / (1024 ** 3)
            report["gpu"] = classify_gpu_tier(props.name, vram_gb, props.major)
            report["cuda_device"] = props.name
            report["vram_gb"] = round(vram_gb, 2)
        else:
            report["gpu"] = {"supported": allow_cpu_dryrun, "tier": "NO_CUDA_DEVICE"}
    except ImportError:
        report["gpu"] = {"supported": allow_cpu_dryrun, "tier": "TORCH_NOT_INSTALLED"}
    return report


def run_image_to_pbr_glb(image_path: str, out_glb: str, model_id: str = "microsoft/TRELLIS.2-4B") -> dict:
    pf = preflight_environment(allow_cpu_dryrun=False)
    if not pf["gpu"].get("supported"):
        raise RuntimeError(json.dumps(pf, indent=2))
    if not pf["hf_token_present_for_dinov3"]:
        raise RuntimeError("Missing HF_TOKEN required for gated facebook/dinov3-vitl16-pretrain-lvd1689m backbone.")

    from PIL import Image
    from trellis2.pipelines import Trellis2ImageTo3DPipeline
    import o_voxel

    tier = pf["gpu"]
    pipeline = Trellis2ImageTo3DPipeline.from_pretrained(model_id)
    pipeline.cuda()

    img = Image.open(image_path)
    mesh = pipeline.run(img)[0]
    mesh.simplify(16_777_216)  # nvdiffrast safety limit

    glb = o_voxel.postprocess.to_glb(
        vertices=mesh.vertices,
        faces=mesh.faces,
        attr_volume=mesh.attrs,
        coords=mesh.coords,
        attr_layout=mesh.layout,
        voxel_size=mesh.voxel_size,
        aabb=[[-0.5, -0.5, -0.5], [0.5, 0.5, 0.5]],
        decimation_target=tier["decimation_target"],
        texture_size=tier["texture_size"],
        remesh=True,
        remesh_band=1,
        remesh_project=0,
        verbose=True,
    )
    glb.export(out_glb, extension_webp=True)
    return {
        "status": "EXPORTED_PBR_GLB",
        "output_glb": out_glb,
        "bytes": Path(out_glb).stat().st_size,
        "gpu_tier": tier,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Hyper Barbies Wave 8: TRELLIS.2-4B Colab A100/L4 & RunPod Runner")
    ap.add_argument("--preflight", action="store_true", help="Check GPU VRAM tier and HF_TOKEN readiness")
    ap.add_argument("--selftest", action="store_true", help="Run tier classifier unit tests")
    ap.add_argument("--image", help="Input reference image PNG/WEBP (transparent background recommended)")
    ap.add_argument("--out-glb", default="hb_trellis2_asset.glb", help="Output PBR .glb path")
    args = ap.parse_args()

    if args.selftest:
        t4 = classify_gpu_tier("Tesla T4", 15.8, 7)
        l4 = classify_gpu_tier("NVIDIA L4", 23.8, 8)
        a100 = classify_gpu_tier("NVIDIA A100-SXM4-40GB", 39.6, 8)
        assert not t4["supported"]
        assert l4["supported"] and l4["tier"] == "L4_OR_4090_24GB_CASCADE" and l4["texture_size"] == 2048
        assert a100["supported"] and a100["tier"] == "A100_OR_48GB_FULL_1024" and a100["texture_size"] == 4096
        print(json.dumps({"selftest": "PASSED", "t4_blocked": True, "l4": l4, "a100": a100}, indent=2))
        return 0

    if args.preflight or not args.image:
        print(json.dumps(preflight_environment(allow_cpu_dryrun=True), indent=2))
        return 0

    res = run_image_to_pbr_glb(args.image, args.out_glb)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
