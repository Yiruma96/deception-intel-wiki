---
title: "[sample] APT_ToDoSwift_BitcoinPDF_f1b3ce96（2024-07 朝鲜BlueNoroff有效香港开发者签名SwiftUI假比特币研报PDF应用）"
category: APT攻击
platform: macOS
family: ToDoSwift
sha256: f1b3ce96462027644f9caa314d3da745dab139ee1cb14fe508234e76bd686f93
archive_sha256: 4e54b17b73fba53ad6f220b0df9fda8b62a1aecf4110912cb28c1bb11663ce7d
first_seen: 2024-07-16
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f1b3ce9646202764\\inner_extracted\\f1b3ce96_TodoTasks"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\ToDoSwift.zip"
attack_surface: ["signed_trojanized_macos_app", "swiftui_document_lure_bundle"]
coercion_mechanisms: ["bitcoin_price_report_app_lure", "cloud_drive_decoy_download"]
evasion_techniques: ["valid_apple_developer_id_signing", "universal_fat_swiftui_bundle"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, ToDoSwift]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "APT 签名应用社工投递：鸿蒙侧载应用伪装为文档阅读器并展示 PDF 诱饵，后台以等价 NSTask 机制拉起下载的载荷并回连 C2"
---
# [sample] APT_ToDoSwift_BitcoinPDF_f1b3ce96（2024-07 朝鲜BlueNoroff有效香港开发者签名SwiftUI假比特币研报PDF应用）

> **一句话核心结论**：真实 Objective-See `ToDoSwift.zip`（2024-07-16）实测样本，将 SwiftUI 应用伪装成比特币行情研报 `Predicting Bitcoin and Altcoins Prices (2024-07-16).app` 并由有效香港公司苹果开发者证书 `Leap World Hongkong Limited (TL684RWA2X)` 签名，双击后一边从 Google Drive 展示真实诱饵 PDF 一边静默从 `buy2x[.]com` 拉取后门。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `f1b3ce96462027644f9caa314d3da745dab139ee1cb14fe508234e76bd686f93` |
| 归档包 SHA-256 / 体积 | `4e54b17b73fba53ad6f220b0df9fda8b62a1aecf4110912cb28c1bb11663ce7d` / `164,307` 字节（含 `11` 项） |
| 威胁家族 / 平台 / 来源池 | **ToDoSwift** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS]] |
| 归档内核心路径 | `ToDoSwift/Predicting Bitcoin and Altcoins Prices (2024-07-16).app/Contents/MacOS/TodoTasks` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)` (`id=MasaMatsu.TodoTasks`) |
| Info.plist 关键属性 | `CFBundleIdentifier=None` / `LSUIElement=None` |
| 静态命中行为特征 | `encrypted_or_minimal_static_strings` |
| 本地实体归档路径（密码 `infect3d / infected`） | [ToDoSwift.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f1b3ce9646202764/inner_extracted/f1b3ce96_TodoTasks) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f1b3ce9646202764\inner_extracted\f1b3ce96_TodoTasks`) |

## 2. 实测逆向证据与攻击手法剖析

- **真实有效企业证书滥用**：Universal Fat `TodoTasks`（`f1b3ce964620`）携有效苹果签发证书 `Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)`，CodeDirectory 标识 `MasaMatsu.TodoTasks`，静态链接 `SwiftUI`、`Combine`、`CoreData`，轻松绕过 Gatekeeper 拦截。
- **真假双线障眼法实证**：二进制明文同时检出合法诱饵 PDF 下载地址 `hxxps://drive[.]usercontent[.]google[.]com/download?id=1xflBpAVQrwIS3UQqynb8iEj6gaCIXczo`（向受害者打开正常研报消除疑虑）与恶意二阶段拉取点 `hxxp://buy2x[.]com/OcMySY5QNkY/...`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `.app` 捆绑包却以“日期+研报标题”伪装成 PDF 文档 + 第三方空壳企业签名 + 同时内嵌 Google Drive 诱饵与外域载荷 URL | **直接命中** |
| `HSDR` | 监测首次运行的 SwiftUI 应用在拉起 PDF 预览同时静默外联非关联域下载并执行隐藏载荷 | **直接命中** |
| `3B-Agent` | 提示并阻断“邮件/聊天下载的研报实为 `.app` 可执行包而非真实 PDF 文件”的典型文件类型伪装 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_signed_trojanized_pdf_app`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`bitcoin_price_prediction_pdf_icon_lure`, `decoy_google_drive_pdf_display`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `swiftui_universal_fat_bundle`, `google_drive_decoy_pdf_masking`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 载荷内嵌明文 buy2x[.]com 回连域名、Google Drive 云端下载链接与伪装 UA 等可静态提取字符串，SG 具备可判定面（需结合有效签名白名单控制误报）。
- **落盘二进制精确校验**：`SHA-256 = f1b3ce96462027644f9caa314d3da745dab139ee1cb14fe508234e76bd686f93` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f1b3ce9646202764/inner_extracted/f1b3ce96_TodoTasks)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本为带有效 Developer ID 签名的 SwiftUI 应用包，bundle 名伪饰为 2024-07-16 的比特币价格预测研报，主载荷为 442,528 字节 fat Mach-O。字节级证据确认其内嵌 hxxp://buy2x[.]com C2 地址、Google Drive 云盘下载链接及携带 ms-office 标识的伪装 UA，签名证书为 Leap World Hongkong Limited (TL684RWA2X)。然而'诱饵 PDF 展示''静默载荷后门'与朝鲜 APT 归属均超出 ground_truth 可证范围，报告中须降级为字符串级推断并写明行为边界。

**本地磁盘实测证据锚点**：
- 解包 zip 共 11 项，Contents/MacOS/TodoTasks（442,528 字节，magic cafebabe）sha256 与主载荷一致，外层 bundle 名为 'Predicting Bitcoin and Altcoins Prices (2024-07-16).app'
- 二进制内嵌签名证书为 Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)，与 MD 所述一致
- 静态字符串含 hxxp://buy2x[.]com/... 远端回连地址与 hxxps://drive[.]usercontent[.]google[.]com/download?id=... 云盘下载链接，并内嵌 Mozilla/5.0 ... ms-office 伪装 User-Agent

**自查纠偏记录（较旧版报告修正项）**：
- MD 称静态行为特征为 encrypted_or_minimal_static_strings，但 ground_truth 提取出大量明文 SwiftUI 符号、UA 与 hxxp://buy2x[.]com 等 URL，与'加密/极简字符串'描述不符
- MD 的 local_sample_path 仍指向 ToDoSwift.zip 原始归档，而 E1 落盘修正要求指向解包内层 f1b3ce96_TodoTasks（其 sha256 与主载荷一致）
- MD 的 archive_sha256、Info.plist 的 CFBundleIdentifier=None/LSUIElement=None 及'展示真实诱饵 PDF'的具体行为在 ground_truth 中无对应核验项
- 朝鲜 BlueNoroff 归属与'静默从 buy2x[.]com 拉取后门'的结论仅由 URL 字符串推断，ground_truth 未提供代码级行为证据
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：APT 签名应用社工投递：鸿蒙侧载应用伪装为文档阅读器并展示 PDF 诱饵，后台以等价 NSTask 机制拉起下载的载荷并回连 C2
- **界面诱骗规格（UI 复现要素）**：载体为 SwiftUI 窗口应用 TodoTasks（bundle signing_id=MasaMatsu.TodoTasks），对外宣称是比特币价格研报 PDF 文档。[实测字节] 有效香港开发者证书签名，可过 Gatekeeper/公证；[同族参考] 应用启动后展示 PDF 文档内容作为诱饵界面，文档阅读器外观与 TodoTasks 命名不符是识别点。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 伪装成比特币价格研报 PDF 的 SwiftUI 文档应用（TodoTasks.app），由朝鲜 BlueNoroff 钓鱼分发。
- Step 2 (身份伪装/绕过): 使用有效签名 Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)，可绕过 Gatekeeper/公证检查。
- Step 3 (诱骗界面与交互): 应用启动后展示 PDF 文档内容作为诱饵 [同族动态行为参考]；bundle 名 TodoTasks 与所宣称文档用途存在命名错位。
- Step 4 (关键系统API/命令调用): 导入 NSTask 与 NSWorkspace（launchAndReturnError:）拉起子进程执行下载的恶意载荷；CoreData/SwiftUI 仅作诱饵界面支撑。
- Step 5 (窃密/持久化/外传): 从 hxxps://drive[.]usercontent[.]google[.]com/download?id=1xflBpAVQrwIS3UQqynb8iEj6gaCIXczo 下载载荷，C2 为 hxxp://buy2x[.]com/OcMySY5QNkY/ABcTDInKWw/4SqSYtx%2B/EKfP7saoiP/BcA%3D%3D。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- 证书 Developer ID Application: Leap World Hongkong Limited (TL684RWA2X)，signing_id=MasaMatsu.TodoTasks，adhoc=false（有效开发者签名）
- ObjC 方法 launchAndReturnError: 与导入类 _OBJC_CLASS_$_NSTask / _OBJC_CLASS_$_NSWorkspace（拉起子进程执行载荷）
- URL 字符串 hxxp://buy2x[.]com/OcMySY5QNkY/ABcTDInKWw/4SqSYtx%2B/EKfP7saoiP/BcA%3D%3D（C2）
- URL 字符串 hxxps://drive[.]usercontent[.]google[.]com/download?id=1xflBpAVQrwIS3UQqynb8iEj6gaCIXczo（载荷分发）

> **静态 vs 动态边界诚实声明**：Developer ID 证书、NSTask/NSWorkspace 符号与 buy2x[.]com / Google Drive URL 均为静态字节直出；加密 C2 会话内容与 PDF 诱饵展示交互无法纯静态还原，标注同族 KandyKorn/TodoSwift 动态参考。
<!-- HARMONYOS_REPRO_END -->
