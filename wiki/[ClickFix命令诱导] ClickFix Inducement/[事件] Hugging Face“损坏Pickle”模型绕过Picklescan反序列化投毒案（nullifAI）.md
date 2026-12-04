---
title: "[事件] Hugging Face“损坏Pickle”模型绕过Picklescan反序列化投毒案（nullifAI）"
category: "ClickFix命令诱导"
hop: "Hop 30B"
active_period: "2025-02"
region: "全球 AI 开发者与训练宿主机"
target_os: "Linux / Windows / macOS（PyTorch）"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 30B"
---

# [事件] Hugging Face“损坏Pickle”模型绕过Picklescan反序列化投毒案（nullifAI）

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2025-02 ｜ **主要波及地区**：全球 AI 开发者与训练宿主机 ｜ **目标端侧**：Linux / Windows / macOS（PyTorch） ｜ **关联组织/家族**：nullifAI 模型供应链投毒手法

## 一、事件核心摘要

ReversingLabs（2025-02）披露针对 Hugging Face 的 `nullifAI` 攻击手法：攻击者向 `7z` 压缩格式的 PyTorch Pickle 模型流末尾故意写入异常字节制造“损坏 Pickle”，成功绕过平台内置 Picklescan 安全告警，而开发者加载时反序列化先执行前置恶意 Python 反向 Shell 后才报错。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 构造“损坏 Pickle”绕过扫描：在模型文件尾部植入异常字节令 Picklescan 解析失败跳过告警。
- 2. 上传 Hugging Face 伪装权重：以正常开源 AI 模型形态托管供开发者拉取。
- 3. 加载反序列化先触发载荷：开发者本地调用加载模型时，反序列化初期即执行前置恶意 Python 代码。
- 4. 建立跨平台反向 Shell：静默控制 AI 开发机或 GPU 训练服务器窃取模型与云密钥。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 手法命名：`nullifAI`；载体：`7z` 压缩格式 PyTorch Pickle 权重文件。

## 四、一手权威报告逐字原话

> The broken and malicious models RL discovered highlight another shortcoming in the Picklescan tool: an inability to properly scan broken Pickle files.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控 Python 模型加载进程（`torch.load`）触发非预期外连反弹 Shell，推动端侧强制 `safetensors` 白名单。

## 六、一手权威信源

- [Malicious ML models discovered on Hugging Face platform - ReversingLabs (2025-02)](https://www.reversinglabs.com/blog/rl-identifies-malware-ml-model-hosted-on-hugging-face)
