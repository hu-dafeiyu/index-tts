# IndexTTS 个人本地使用与旧显卡兼容说明

本分支面向个人桌面用户，默认只在本机开放 WebUI；不作为公网服务部署方案。

## 本地访问安全

- WebUI 默认监听 `127.0.0.1:7860`，浏览器打开 `http://127.0.0.1:7860`。
- 如需局域网访问，启动时显式指定 `--host 0.0.0.0`，并自行配置防火墙及访问控制。不要将无认证 WebUI 直接映射到公网。
- TensorRT / Triton 后端不是普通本地 WebUI 的必需组件；个人用户建议先使用 PyTorch WebUI。

## GPU 代际说明

GTX 1060 属于 NVIDIA Pascal，Compute Capability 6.1，不支持 BF16。RTX 20 系及更新架构通常有更好的低精度支持。显卡“能被 CUDA 识别”不代表当前 PyTorch wheel、IndexTTS 2.5 全流程和显存占用都兼容。

对于 Pascal / GTX 10 系旧显卡：
- 避免直接选用不包含 Pascal GPU 内核的 CUDA 12.8 / CUDA 13 PyTorch 构建。
- 可优先尝试 PyTorch 2.8 + CUDA 12.6 的兼容环境；后续 PyTorch 版本可能不再提供 Pascal 预编译支持，安装前请确认版本矩阵。
- 不要默认启用 FlashAttention、`torch.compile`、自定义 CUDA kernel 或 DeepSpeed；先用基础 PyTorch 路径确认模型可以运行。
- 6 GB GTX 1060 属于显存紧张档位。建议先使用较短文本、单条合成，关闭其他 GPU 程序；若仍 OOM，考虑更老版本/更轻模型方案或 CPU 推理。
- IndexTTS 2.5 在不支持 BF16 的 GPU 上可能退回 FP32，显存压力会显著增加。GPT-only FP16 等社区兼容补丁并非官方默认路径，需单独验证音质、稳定性与显存。

## 推荐个人使用方式

1. 安装显卡驱动，先运行 `uv run tools/gpu_check.py` 检查 GPU 和 CUDA。
2. 安装依赖时先使用基础 WebUI extras，不要一次安装所有可选加速包。
3. 启动 `uv run webui.py`，默认只开放本机。
4. 先以短句测试；确认稳定后再逐步增加文本长度。
5. 如有显存不足，优先降低单次文本长度、避免并发，而不是立即安装额外加速组件。

## 当前兼容范围声明

此说明提供个人使用的安全默认值与旧显卡安装注意事项，不代表 GTX 1060 6 GB 已完成 IndexTTS 2.5 全流程实机验证。旧 GPU 的具体可用性取决于 PyTorch / CUDA wheel、驱动、模型版本和可用显存。

## Windows 一键启动（已安装环境）

双击仓库根目录之外的 `tools/start_local_windows.bat`（从仓库根目录运行也可）。脚本会检查项目虚拟环境、尝试显示 `nvidia-smi` GPU 信息，然后以 `127.0.0.1` 启动 WebUI。它不自动安装 CUDA/PyTorch，也不会偷偷升级依赖，避免破坏现有可用环境。

首次安装建议先运行：

```powershell
uv sync --extra webui
```

注意：当前上游 `pyproject.toml` 固定 PyTorch 2.8 系列并使用 CUDA 12.8 索引。GTX 1060 的 Pascal 支持可能受具体 wheel 构建影响；如果安装后提示 `no kernel image is available`、`unsupported gpu architecture` 或 CUDA 初始化失败，不能仅靠启动脚本解决，需要换用明确包含 Pascal 支持的 PyTorch/CUDA 组合。请先查看 PyTorch 官方历史版本安装矩阵，避免盲目安装最新 CUDA wheel。

本分支目前添加了安全的 localhost 默认值和诊断/说明脚本；尚未把模型内部所有 BF16 运算重写成 GTX 1060 的 FP16 路径，也尚未在 GTX 1060 实机上验证，因此不宣称已实现 1060 全模型兼容。
