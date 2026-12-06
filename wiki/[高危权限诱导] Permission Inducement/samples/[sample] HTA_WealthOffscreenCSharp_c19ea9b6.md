---
title: "[sample] HTA_WealthOffscreenCSharp_c19ea9b6（2026-12-05 同源wealth.hta屏外隐身多态体与混淆kernel32 CreateProcess载荷）"
category: 高危权限诱导
platform: Windows/HTA
family: HTA-OffscreenPolyglot
sha256: c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc
first_seen: 2026-12-05
parent_event: "[[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c19ea9b64c4c6040\c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.hta"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.zip"
attack_surface: ["windows_hta_offscreen_polyglot"]
coercion_mechanisms: ["wealth_finance_document_lure"]
evasion_techniques: ["hta_batch_exit_b_polyglot", "arithmetic_window_resize_moveto_offscreen", "unicode_cipher_csharp_createprocess"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, Windows/HTA, 高危权限诱导, HTA-OffscreenPolyglot]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] HTA_WealthOffscreenCSharp_c19ea9b6（2026-12-05 同源wealth.hta屏外隐身多态体与混淆kernel32 CreateProcess载荷）

> **一句话核心结论**：2026-12-05 捕获的 464 KB 同源构建器 HTA `wealth.hta`，同样以算术恒等式将窗口缩零并移至 `(-32000,-32000)`，内藏经字符位移加密的 C# `DllImport("kernel32.dll") CreateProcess` 内存加载载荷（同期变体 `0770df32caae` 更在位移态可见 `CreateProcess` 结构）。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc` |
| 威胁家族 / 平台 / 日期 | **HTA-OffscreenPolyglot** / Windows/HTA / `2026-12-05` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 劫持邮件会话发送HTML走私页展示解压密码诱导运行恶意镜像木马]] |
| 原始文件名 / 体积 | `wealth.hta` / `463,889` 字节 |
| 静态结构与脚本特征 | `hta_app` |
| 页面标题 | `yTJFGJ` |
| 本地样本实体路径 | [c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c19ea9b64c4c6040/c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c19ea9b64c4c6040\c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.hta`) |
| 本地加密归档包（密码 `infected`） | [c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高频商业化 HTA 加密壳实证**：连续 4 天（2026-12-02 至 12-05）在野捕获 5 份完全同构的 `EXIT /b + 算术 resizeTo/moveTo + String["fromC"+"harCode"]` HTA 样本，证明该 HTA 打包器处于当前高活跃爆发期。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`windows_hta_offscreen_polyglot`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`wealth_finance_document_lure`
- **对抗规避手法（`evasion_techniques`）**：`hta_batch_exit_b_polyglot`, `arithmetic_window_resize_moveto_offscreen`, `unicode_cipher_csharp_createprocess`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
