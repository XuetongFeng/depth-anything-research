# Model Selection Notes

Depth Anything is not one model for every situation. Choosing the right variant depends on output type, latency, resolution, and license.

## Relative Depth

Use Depth Anything V2 relative-depth models when:

- metric scale is not required;
- the goal is strong scene structure and relative ordering;
- robustness to in-the-wild images matters;
- speed matters more than diffusion-style sampling.

## Metric Depth

Use metric-depth variants when:

- downstream tasks need approximate physical scale;
- comparing with Depth Pro, Metric3D, or UniDepth;
- the evaluation protocol uses metric labels.

Important caveat: metric performance depends heavily on dataset, alignment, and camera assumptions.

## Prompted Depth

Use Prompt Depth Anything when:

- sparse LiDAR or low-resolution depth is available;
- high-resolution metric output is required;
- the task is 3D reconstruction or robotics perception.

## Video Depth

Use Video Depth Anything when:

- temporal consistency matters;
- frame-wise inference flickers;
- the input is a long video rather than independent images.

## Practical Checklist

- Check model license before deployment.
- Check GPU memory for chosen encoder.
- Decide whether relative, metric, prompted, or temporal depth is needed.
- Keep inference resolution and preprocessing consistent across comparisons.
- Do not compare metrics unless evaluation splits, crops, and alignment are identical.

