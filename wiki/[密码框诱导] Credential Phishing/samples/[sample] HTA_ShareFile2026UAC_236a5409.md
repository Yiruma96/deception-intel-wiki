---
title: "[sample] HTA_ShareFile2026UAC_236a5409（2026-11 高仿ShareFile 2026.4安全文档门户HTA：进度条同步UAC_TIMEOUT_MS诱导点确安装MSI）"
category: 密码框诱导
platform: Windows/HTA
family: HTA-ShareFileUAC
sha256: 236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece
first_seen: 2026-11-28
parent_event: "[[[事件] 冒充税务与商业机构发送ShareFile加密财务文件通知诱导员工在克隆邮箱登录页泄密案]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\236a5409a4b4d5a8\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip"
attack_surface: ["windows_hta_fake_portal_ui", "windows_uac_elevation_coercion"]
coercion_mechanisms: ["fake_sharefile_2026_4_progress_portal", "synchronized_uac_timeout_msi_prompt"]
evasion_techniques: ["hta_native_mshta_chrome_window", "configurable_msi_url_and_uac_timeout_kit"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, Windows/HTA, 密码框诱导, HTA-ShareFileUAC]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] HTA_ShareFile2026UAC_236a5409（2026-11 高仿ShareFile 2026.4安全文档门户HTA：进度条同步UAC_TIMEOUT_MS诱导点确安装MSI）

> **一句话核心结论**：2026-11-28 捕获的 46 KB 商业化高仿 Windows HTA 套件 `Documents_en028.hta`，绘制逼真的 **`ShareFile Secure Document Portal · 2026.4`** 加密文档加载进度条，源码留有 `// CHANGE THIS URL MANUALLY` 与 `var MSI_URL, PREP_MS, UAC_TIMEOUT_MS` 精确卡点配合系统 UAC 提权弹窗诱导点击“是”安装恶意 MSI。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece` |
| 威胁家族 / 平台 / 日期 | **HTA-ShareFileUAC** / Windows/HTA / `2026-11-28` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 冒充税务与商业机构发送ShareFile加密财务文件通知诱导员工在克隆邮箱登录页泄密案]] |
| 原始文件名 / 体积 | `Documents_en028.hta` / `46,004` 字节 |
| 静态结构与脚本特征 | `hta_app, win_script_exec, form_or_xhr` |
| 页面标题 | `ShareFile Document Retrieval` |
| 本地样本实体路径 | [236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/236a5409a4b4d5a8/236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\236a5409a4b4d5a8\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.hta`) |
| 本地加密归档包（密码 `infected`） | [236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\236a5409a4b4d5a8cb2a4994cc673a2b3462e27388b4681c16b0277137b3fece.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **UI 进度条与 UAC 提权弹窗精准时序协同**：页面展示 `"Please wait while we retrieve your documents — Connecting to secure ShareFile servers... 0%"` 营造正常企业网盘解密感，后台依据 `PREP_MS` 与 `UAC_TIMEOUT_MS` 精确在进度条推进途中弹出 `msiexec` 提权框，诱导受害者把系统 UAC 误认为文档解密授权。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`windows_hta_fake_portal_ui`, `windows_uac_elevation_coercion`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_sharefile_2026_4_progress_portal`, `synchronized_uac_timeout_msi_prompt`
- **对抗规避手法（`evasion_techniques`）**：`hta_native_mshta_chrome_window`, `configurable_msi_url_and_uac_timeout_kit`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`, `SG`
