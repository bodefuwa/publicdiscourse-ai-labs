# Lab 07: Multimodal Generation Agent

A content studio for generating images, diagrams, thumbnails, and storyboards for
OpenShift Almanac, Lasvue, and Pollit. No diffusion training from scratch: hosted
image/video APIs for production, open-source local models for experimentation, plus
a prompt/versioning/evaluation system and an asset library with metadata.

## Asset metadata

```json
{
  "project": "openshift-almanac",
  "asset_type": "hero-banner",
  "prompt": "...",
  "model": "image-model-name",
  "style": "vintage technical field guide",
  "approved": false,
  "used_on": []
}
```
