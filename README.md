# Depth Anything Research

This repository is my research-oriented copy of **Depth Anything V2**, extended for monocular depth estimation and spatial intelligence study.

Upstream:

- Project page: [depth-anything-v2.github.io](https://depth-anything-v2.github.io/)
- Paper: [Depth Anything V2](https://arxiv.org/abs/2406.09414)
- Official repository: [DepthAnything/Depth-Anything-V2](https://github.com/DepthAnything/Depth-Anything-V2)
- Upstream snapshot used here: `DepthAnything/Depth-Anything-V2` commit `a561b84`

## What I Added

The original repository provides the Depth Anything V2 implementation, model configs, image/video inference scripts, metric-depth extension, demo app, and DA-2K benchmark documentation. On top of that, I added:

- `docs/official-baseline.md`: concise summary of what belongs to upstream.
- `notes/depth-anything-family.md`: my map of Depth Anything V1, V2, Prompt Depth Anything, and Video Depth Anything.
- `notes/model-selection.md`: practical notes on choosing relative, metric, prompted, or video depth variants.
- `notes/comparison-plan.md`: comparison plan against Depth Pro, Metric3D, UniDepth, Marigold, GeoWizard, and VGGT.
- `configs/eval_manifest.example.json`: evaluation manifest for image/video experiments.
- `scripts/validate_manifest.py`: metadata validator for the manifest.
- `UPSTREAM_README.md`: original upstream README preserved for reference.

## Why This Project

Depth Anything is one of the central modern monocular depth model families. It is important because it treats depth estimation as a scalable foundation-model problem rather than a dataset-specific predictor.

My focus in this copy is to study:

- robust relative depth in open-world images;
- the V1 to V2 shift in fine details, robustness, and efficiency;
- the metric-depth extension and where it differs from Depth Pro, Metric3D, and UniDepth;
- the family expansion into Prompt Depth Anything and Video Depth Anything;
- how depth foundation models can support spatial intelligence, scene understanding, AR, robotics, and 3D reconstruction.

## Repository Structure

```text
.
├── depth_anything_v2/             # Upstream model code
├── metric_depth/                  # Upstream metric-depth extension
├── assets/                        # Upstream examples and figures
├── configs/                       # My evaluation manifest template
├── docs/                          # My baseline documentation
├── notes/                         # My research notes
├── scripts/                       # My validation utilities
├── UPSTREAM_README.md             # Original upstream README
├── run.py                         # Upstream image inference
├── run_video.py                   # Upstream video inference
└── app.py                         # Upstream Gradio demo
```

## Getting Started

The upstream setup is preserved:

```bash
pip install -r requirements.txt
```

Download a checkpoint from the upstream model table and put it under `checkpoints/`.

Image inference:

```bash
python run.py \
  --encoder vitl \
  --img-path assets/examples \
  --outdir depth_vis
```

Video inference:

```bash
python run_video.py \
  --encoder vitl \
  --video-path assets/examples_video \
  --outdir video_depth_vis
```

For complete official instructions, see [UPSTREAM_README.md](UPSTREAM_README.md).

## Validate My Evaluation Manifest

```bash
python3 scripts/validate_manifest.py
```

Expected output:

```text
Validated 3 evaluation entries.
```

## Current Status

- Upstream Depth Anything V2 code copied: done
- Upstream README preserved: done
- Depth Anything family map: done
- Model-selection notes: done
- Evaluation manifest: done
- Metadata validation: done
- Local model execution: planned
- Side-by-side comparison with Depth Pro: planned
- Qualitative gallery: planned

## License and Attribution

The upstream code license is preserved in [LICENSE](LICENSE). Note that upstream model weights have separate license terms: the Small model is Apache-2.0, while Base/Large/Giant are CC-BY-NC-4.0 according to the official README.

This is an independent research copy and is not affiliated with the Depth Anything authors, HKU, or TikTok.

