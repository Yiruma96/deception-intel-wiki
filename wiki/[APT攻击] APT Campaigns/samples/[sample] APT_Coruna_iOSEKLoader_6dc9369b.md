---
title: "[sample] APT_Coruna_iOSEKLoader_6dc9369b（2026-11 Coruna iOS漏洞套件二阶段LDY_CONFIG加载器——诚实UI检测范围边界）"
category: APT攻击
platform: Web/iOS
family: Coruna-iOSEK
sha256: 6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9
first_seen: 2026-11-26
parent_event: "[[[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6dc9369b976cae0d\6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9.zip"
attack_surface: ["ios_webkit_exploit_kit_loader"]
coercion_mechanisms: ["zero_ui_iframe_drive_by_exploit"]
evasion_techniques: ["ldy_config_global_exfil_domain_routing", "zero_visible_dom_content"]
solvable_layers: ["Out-of-Scope-UI-Boundary"]
tags: [实测在野样本, 个案逆向剖析, Web/iOS, APT攻击, Coruna-iOSEK]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] APT_Coruna_iOSEKLoader_6dc9369b（2026-11 Coruna iOS漏洞套件二阶段LDY_CONFIG加载器——诚实UI检测范围边界）

> **一句话核心结论**：与中文引流页 `d3c3542a` 同日配对捕获的二阶段 `coruna_ios_ek_loader_OJR2253N.html`（19.9 KB），零可见 UI 文本，通过 `window.LDY_CONFIG.c2.exfilDomain` 配置静默完成 iOS 漏洞利用与回传——作为端侧 UI 诱骗检测的**诚实范围外边界样本**登记，前端仅能在上游 `d3c3542a` 强切 Safari 引流页截断。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9` |
| 威胁家族 / 平台 / 日期 | **Coruna-iOSEK** / Web/iOS / `2026-11-26` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] 2026在野iOS18.5-18.6.2 WebKit水坑多阶段JS载荷链与iPad桌面模式指纹门控案]] |
| 原始文件名 / 体积 | `coruna_ios_ek_loader_OJR2253N.html` / `19,935` 字节 |
| 静态结构与脚本特征 | `form_or_xhr, redirect` |
| 页面标题 | `` |
| 本地样本实体路径 | [6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6dc9369b976cae0d/6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6dc9369b976cae0d\6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9.html`) |
| 本地加密归档包（密码 `infected`） | [6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6dc9369b976cae0d9f8ffb157086188dd18b12b078f8a67d077897b30cd461a9.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **诚实边界标定**：本阶段载荷无任何用户交互弹窗或诱导界面，属于浏览器内存漏洞利用链（需由 OS 补丁与上游水坑引流页识别拦截），在评审委员会覆盖率统计中如实标注为 UI 诱骗检测范围边界。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | 范围外（内存漏洞链） |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | 范围外（内存漏洞链） |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 仅限上游引流页（本阶段无 UI） |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`ios_webkit_exploit_kit_loader`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`zero_ui_iframe_drive_by_exploit`
- **对抗规避手法（`evasion_techniques`）**：`ldy_config_global_exfil_domain_routing`, `zero_visible_dom_content`
- **可解决分层（`solvable_layers`）**：`Out-of-Scope-UI-Boundary`
