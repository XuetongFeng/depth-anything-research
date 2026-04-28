# Official Depth Anything V2 Baseline

This note summarizes the official Depth Anything V2 project so my additions are easy to distinguish from upstream work.

## Upstream

- Official repository: <https://github.com/DepthAnything/Depth-Anything-V2>
- Project page: <https://depth-anything-v2.github.io/>
- Paper: <https://arxiv.org/abs/2406.09414>

## Official Capabilities

The official project provides:

- Depth Anything V2 model implementation.
- Pretrained model configuration for small, base, large, and giant variants.
- Image inference script.
- Video inference script.
- Gradio demo.
- Metric-depth training and inference extension.
- DA-2K benchmark documentation.
- Community deployment references for Transformers, Core ML, ONNX, TensorRT, ComfyUI, and Android.

## Important Upstream Notes

- V2 improves over V1 in fine-grained details and robustness.
- V2 uses intermediate DINOv2 features instead of the last four layers used in V1.
- Upstream model weights have different license terms by model scale.
- This repository copies the official source code snapshot for study and extension.
- This repository does not redistribute pretrained weights; download them through the upstream links and follow the upstream license terms.

## My Additions in This Repository

- Research positioning for spatial intelligence.
- Depth Anything family map.
- Model-selection notes.
- Comparison plan against other SOTA depth and geometry models.
- Evaluation metadata format.
- Manifest validation script.
- Preserved upstream README as `UPSTREAM_README.md`.

