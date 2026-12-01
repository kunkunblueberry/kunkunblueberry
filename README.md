<!--
  kunkunblueberry/kunkunblueberry — profile README
  Entry point only — details live in the repos and PRs.
-->

<p align="center">
  <b>AI Systems / LLM Inference · vLLM / vLLM-Omni · C++ / CUDA / Python</b><br>
  <sub>From CUDA kernels and a hand-built runtime up to vLLM upstream — source first, minimal scope, verified changes.</sub>
</p>

<p align="center">
  <img src="./assets/dog.gif" alt="a small line-art dog" width="185">
</p>

<p align="center">
  <img src="./assets/highlights.svg" alt="1,250+ contributions per year, 80+ PRs across repos, building loopinfer, vLLM · Omni · Mooncake" width="760">
</p>

<p align="center">
  <img src="./assets/stack.svg" alt="Tech stack: C++20, CUDA, Python, PyTorch, Triton, FlashInfer, vLLM, NCCL / NVLink" width="720">
</p>

<img src="./assets/divider.svg" alt="" width="100%">

### Selected Work

- **[loopinfer](https://github.com/kunkunblueberry/loop)** — native C++/CUDA inference runtime for looped neural networks: byte-level paged KV, prefix cache, CUDA Graph capture, Marlin SM80 W4A16, async self-speculation, and 4×A100 distributed MoE (`NCCL / NVLink IPC`)
- **Multimodal & Diffusion Serving** — cross-stage prefix-cache lifecycle, duplex session cold-start budgeting, diffusion session replica placement, and step-history retention in `vLLM-Omni`
- **Inference Kernels & Memory** — Dory BF16 / CUDA windowed Triton paths and PD serving in `vllm-rlt`; KV Store restore lifecycle state machine in `Mooncake`

### Open Source

- **[vllm-project/vllm-omni](https://github.com/vllm-project/vllm-omni)** — cross-stage prefix-cache lifecycle, duplex session & cold-start budgeting, diffusion session placement & step-history retention, Hy-Nomas on-device chunk quantization, TTS / benchmark / tool-delegation fixes, and ongoing work on diffusion step dispatch & world-model serving
- **[InferMatrixLab/vllm-rlt](https://github.com/InferMatrixLab/vllm-rlt)** — Nanbeige4.2 PD serving integration, scoped batch-selection protection, and Dory BF16 baseline & CUDA windowed Triton path
- **[kvcache-ai/Mooncake](https://github.com/kvcache-ai/Mooncake)** — Store restore lifecycle state machine and worker admission
- **[verl-project/verl-omni](https://github.com/verl-project/verl-omni)** — honor-or-reject rollout expert parallelism and DiffusionOPSD on-policy self-distillation
- **[ThinkFlowLab/OpenDirector](https://github.com/ThinkFlowLab/OpenDirector)** — video-generation pipeline state consistency, media export performance, browser test matrix, and UTF-8 contract hardening

<img src="./assets/divider.svg" alt="" width="100%">

### Contribution Graph

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kunkunblueberry/kunkunblueberry/output/github-contribution-grid-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kunkunblueberry/kunkunblueberry/output/github-contribution-grid-snake.svg">
  <img alt="a snake eating my contribution graph" src="https://raw.githubusercontent.com/kunkunblueberry/kunkunblueberry/output/github-contribution-grid-snake.svg" width="100%">
</picture>

<!-- 3D 图左下角原本的语言饼图按仓库主语言统计、会严重失真，因此由
     .github/strip-lang-pie.py 替换为从雷达图实时数值生成的 Activity Breakdown 卡片，
     同时去掉底部的 0 ★ 0 ⑂ 计数。
     改图名（contrib-3d-v2.svg）用于绕过 raw.githubusercontent / camo 的路径缓存。 -->
<img alt="3D isometric contribution graph with activity breakdown" src="https://raw.githubusercontent.com/kunkunblueberry/kunkunblueberry/profile-3d/contrib-3d-v2.svg" width="100%">

<p align="center">
  <img src="./assets/lang-mix.svg" alt="Language breakdown: C++ 64.9%, CUDA 21.2%, Java 6.7%, Python 4.7%, C / Build / Other 2.5%" width="680">
</p>

<img src="./assets/divider.svg" alt="" width="100%">

### Elsewhere

| | |
| :-- | :-- |
| **GitHub** | **[@kunkunblueberry](https://github.com/kunkunblueberry)** |
| **Email** | **[kunkunblueberry@gmail.com](mailto:kunkunblueberry@gmail.com)** |
| **Views** | ![Profile views](https://komarev.com/ghpvc/?username=kunkunblueberry&color=4E8A6B&style=flat-square&label=profile+views) |

<img src="./assets/footer.svg" alt="" width="100%">
