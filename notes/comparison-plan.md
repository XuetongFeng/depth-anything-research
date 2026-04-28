# Comparison Plan

This repository should become a focused study of Depth Anything V2 and its relationship to other monocular depth and spatial intelligence models.

## Models to Compare

| Model | Role |
| --- | --- |
| Depth Pro | Sharp zero-shot metric depth and focal length prediction |
| Metric3D | Zero-shot metric depth and surface normals |
| UniDepth | Universal metric depth and camera-aware prediction |
| Marigold | Diffusion-prior zero-shot depth |
| GeoWizard | Diffusion-prior depth and normal estimation |
| VGGT | Scene-level geometry foundation model |

## Comparison Axes

- Fine detail and boundary sharpness.
- Relative depth ordering.
- Metric scale accuracy.
- In-the-wild robustness.
- Video temporal consistency.
- Speed and VRAM.
- Model/license constraints.

## Test Buckets

- Indoor rooms.
- Outdoor streets and parks.
- Social-media or web images with unknown cameras.
- Fine structures: railings, plants, wires, furniture legs.
- Videos with camera motion.

## Expected Outcome

Depth Anything V2 is likely a strong default for robust relative depth. Depth Pro, Metric3D, and UniDepth are stronger candidates when metric scale is central. Video Depth Anything should be evaluated separately because temporal consistency is a different target than single-image quality.

