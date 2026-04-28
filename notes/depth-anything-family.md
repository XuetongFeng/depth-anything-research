# Depth Anything Family

Depth Anything has become a model family rather than a single paper. I track it as a foundation-model line for monocular depth estimation.

## Family Map

| Model | Venue / Status | Main Use |
| --- | --- | --- |
| Depth Anything | CVPR 2024 | Robust monocular depth with large-scale labeled and unlabeled training |
| Depth Anything V2 | NeurIPS 2024 | Stronger details, robustness, and efficiency |
| Prompt Depth Anything | CVPR 2025 | 4K metric depth guided by low-resolution LiDAR prompts |
| Video Depth Anything | CVPR 2025 Highlight | Consistent depth estimation for long videos |

## Research Themes

- Scaling unlabeled data for robust depth priors.
- Teacher-student pseudo labeling.
- Practical model-size tradeoffs.
- Moving from single-image relative depth to metric and video settings.
- Deployment through Transformers, Core ML, ONNX, TensorRT, and web runtimes.

## Why It Matters for Spatial Intelligence

Depth Anything is a useful foundation for spatial intelligence because it gives dense scene structure from ordinary images. Even when the output is relative depth, it provides a strong geometric prior for downstream tasks such as:

- scene understanding;
- 3D reconstruction;
- AR occlusion;
- robotic perception;
- depth-conditioned generation;
- visual grounding and spatial reasoning.

