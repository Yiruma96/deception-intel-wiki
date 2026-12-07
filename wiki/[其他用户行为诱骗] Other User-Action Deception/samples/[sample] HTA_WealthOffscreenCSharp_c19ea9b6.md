---
title: "[sample] HTA_WealthOffscreenCSharp_c19ea9b6（2026-12-05 同源wealth.hta屏外隐身多态体与混淆kernel32 CreateProcess载荷）"
category: 高危权限诱导
platform: Windows
family: HTA-OffscreenPolyglot
sha256: c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc
first_seen: 2026-12-05
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c19ea9b64c4c6040\\c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.zip"
attack_surface: ["windows_hta", "encrypted_payload_loader"]
coercion_mechanisms: ["no_infile_lure_hidden_run"]
evasion_techniques: ["window_offscreen_hide", "obfuscated_binary_payload"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Windows/HTA, 高危权限诱导, HTA-OffscreenPolyglot]
created: 2026-12-07
updated: 2026-12-07
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 同样是 0×0 屏外窗口 + display:none，无任何可视 UI；wealth.hta 财务诱饵仅见 MD，SG 文本层在本文件内不成立。
- **落盘二进制精确校验**：`SHA-256 = c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c19ea9b64c4c6040/c19ea9b64c4c6040043210e2df05533889494d4f9c0987f9c3ffc881d03e05dc.hta)

**实证复核摘要**：463,889 字节 HTA 与 ce28f64b 共享同一构建模板：恒等算术缩窗移屏、display:none、fromCharCode 十进制串动态 eval 并实例化 ActiveXObject，文件主体为不透明载荷。MD 所述 C# kernel32 CreateProcess 载荷与 wealth 诱饵均未获字节层支持，需动态/解密后另行复核。

**本地磁盘实测证据锚点**：
- 实测 window.resizeTo((-3534+3534),(2417-2417))=0×0 与 window.moveTo((-36091+4091),(-33832+1832))=(-32000,-32000)，配合 display:none 隐身
- String["fromC"+"harCode"] 三位十进制串解码为 document.title 赋值与 new ActiveXObject，变量风格与运算结构与 ce28f64b 同模板；文件主体（尾部）为不透明载荷

**自查纠偏记录（较旧版报告修正项）**：
- MD 称载荷是经字符位移加密的 C# DllImport("kernel32.dll") CreateProcess 内存加载，但 ground_truth 尾部为不透明二进制，未见 CreateProcess/kernel32 明文或位移态结构
- MD 以同源变体 0770df32caae 的可见性作为旁证，但该变体不在本样本 ground_truth 内，不能支撑本样本结论
- wealth.hta 文件名与财富理财诱饵在 ground_truth 中无对应，文件名层诱导不可复核
<!-- CLAUDE_AUDIT_END -->
