---
title: "[sample] Odyssey_ChromeMasterpass_074062fd（2026-10 Odyssey Universal Fat明文暴露chrome_masterpass与telegram符号）"
category: 密码框诱导
platform: macOS
family: Odyssey
sha256: 074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b
first_seen: 2026-10-19
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\074062fdc2db8eb3\\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip"
attack_surface: ["macos_macho_native_binary", "chrome_credential_targeting"]
coercion_mechanisms: ["fake_chrome_binary_masquerade"]
evasion_techniques: ["universal_fat_binary", "opaque_high_entropy_payload"]
solvable_layers: ["HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Odyssey]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Odyssey_ChromeMasterpass_074062fd（2026-10 Odyssey Universal Fat明文暴露chrome_masterpass与telegram符号）

> **一句话核心结论**：2026-10-19 捕获的 Odyssey 窃密器（408 KB Universal Fat，伪装文件名 `chrome`，Ad-Hoc `commandbuild-5555...`），在二进制符号表中罕见明文保留 C++ 函数名 `chrome_masterpass` 与 `telegram`，直接实证其窃取 Chrome 主密钥与 Telegram 会话的内部模块结构。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b` |
| 威胁家族 / 平台 | **Odyssey** / macOS |
| 捕获日期（MalwareBazaar） | `2026-10-19` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 原始样本名 / 体积 | `chrome` / `408,368` 字节 |
| 文件类型 / 签名状态 | `Mach-O Universal Fat` / `adhoc=True`, `id=commandbuild-55554944915f0f69d4b1307c9084938e887bed04` |
| 本地样本实体路径 | [074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/074062fdc2db8eb3/074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\074062fdc2db8eb3\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho`) |
| 本地加密归档包（密码 `infected`） | [074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **未裁剪 C++ 符号直接定罪**：Mach-O Universal Fat 符号表清晰露出 `7chrome_masterpassRKNSt3__112basic_string...`（Chrome 钥匙串主密码解密模块）与 `telegramRKNSt3__112basic_string...`（Telegram 会话抓取模块），并调用 `_popen`/`_system`。
- **伪装浏览器进程名**：可执行体命名为 `chrome` 但仅为 Ad-Hoc 临时签名（`commandbuild-55554944915f...`，无 Google LLC 证书），与真实 Google Chrome 形成绝对冲突。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非 Google 签名的 `chrome` 二进制静态暴露 `chrome_masterpass` + `telegram` + `_popen`/`_system` 符号 | **直接命中** |
| `HSDR` | 监测伪 `chrome` 进程执行 `osascript` 密码框与访问 Chrome Safe Storage 钥匙串项 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_binary_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_binary`, `adhoc_commandbuild_codesign`, `runtime_popen_system_exec`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — ground_truth 中 urls=[]、ui_pwd_hits=[]、has_pwd_input=false 且 printable_ratio 仅 0.001，无任何 SG 判定依据，禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/074062fdc2db8eb3/074062fdc2db8eb38ff0b58a3e17bdcde4c004922e35938a71da8a57b9a9b71b.macho)

**实证复核摘要**：该样本实测为 408 KB 的 macOS Universal Fat 原生二进制，哈希与记录吻合，可打印率仅 0.001 且无 URL/UI 密码框静态命中，属不透明二进制行为边界。虽归入[密码框诱导]，但静态字节未提供任何假密码弹窗或网页登录框证据，按严苛口径应改判 silent_infostealer_dropper 子轨；其运行时 UI 与窃密行为在本静态边界内无法确证。

**本地磁盘实测证据锚点**：
- 实测 Mach-O Universal Fat（magic cafebabe），408,368 字节，SHA-256 074062fd…9a9b71b 与 MD 记录一致
- printable_ratio=0.001、urls 与 ui_pwd_hits 均为空、has_pwd_input=false，静态检查止于不透明二进制边界

**自查纠偏记录（较旧版报告修正项）**：
- 归入[密码框诱导]，但实测 urls=[]、ui_pwd_hits=[]、has_pwd_input=false，无任何 UI 密码框/网页登录框静态证据
- MD 标题宣称符号表明文保留 chrome_masterpass 与 telegram，但 ground_truth.interesting_strings 仅含 1 条截断的 C++ 修饰符号，断言未被实测复现
<!-- CLAUDE_AUDIT_END -->
