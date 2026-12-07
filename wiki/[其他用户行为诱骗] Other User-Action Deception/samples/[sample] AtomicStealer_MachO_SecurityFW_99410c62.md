---
title: "[sample] AtomicStealer (99410c62) 2026-10 链接Security与CoreGraphics框架的1.23MB双架构Ad-Hoc窃密Mach-O逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "AtomicStealer"
platform: macOS
sha256: 99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e
package: "845136acb46d43332706772525e0addc00c97533"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\99410c62ffbaf607\\\\99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.zip"
sample_on_disk: true
attack_surface: ["macos_stealer_binary", "security_framework_keychain"]
coercion_mechanisms: ["silent_credential_harvest"]
evasion_techniques: ["macho_fat_universal", "base64_encrypted_string_table"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] AtomicStealer (`99410c62`) 2026-10 链接 `Security` 与 `CoreGraphics` 框架的 1.23 MB 双架构 Ad-Hoc 窃密 Mach-O 逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **AtomicStealer (2026-10-09)** → [AMOS 搜索广告与死循环假系统密码框案](../[事件]%20Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md) |
| 完整 SHA-256 | `99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e` |
| 二进制架构与体积 | **Mach-O Universal Fat (2 架构)** / `1,232,160` 字节 ｜ Ad-Hoc 签名（`flags=0x2`），Identifier 为 40 位随机哈希 `845136acb46d43332706772525e0addc00c97533` |
| 显式链接系统框架 | `Security.framework`, `CoreGraphics.framework`, `CoreServices.framework`, `CoreFoundation.framework`, `libc++.1.dylib`（含 `@rpath/../PrivateFrameworks`） |
| 本地落盘样本路径 | [99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/99410c62ffbaf607/99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\99410c62ffbaf607\99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho`) |
| 本地加密归档包 | [99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.zip)（密码 `infected`） |

## 2. 原生框架直连特征与字符串全量密文化剖析

与仅链接 `libc++`、纯靠外部 `osascript` 的轻量变体（如 `Banshee f3309b78`、`Odyssey 873bbc32`）不同，本 2026-10 AtomicStealer 变体在 Mach-O Load Command 中直接动态链接 **`Security.framework`**（钥匙串与认证接口）、**`CoreGraphics.framework`**（屏幕截图/图形界面感知）与 **`CoreServices.framework`**，说明其已具备不完全依赖命令行子进程的进程内原生凭据/屏幕采集能力，同时通过密集加密字符串块彻底隐藏静态 IOC。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（可稳检 ✅）**：SG 捕获“Ad-Hoc 哈希命名可执行文件 + 直连 `Security`/`CoreGraphics` 敏感框架 + 高密度密文字符串表”；运行时层结合窗口宿主认证校验与 `login.keychain-db`/浏览器凭据读取行为阻断即可完整覆盖。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 未实测到任何明文诱骗 UI 文案或假密码弹窗证据，字符串表为高熵加密且 urls 为空，SG 静态层不可取证，故不标 SG。
- **落盘二进制精确校验**：`SHA-256 = 99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//99410c62ffbaf607//99410c62ffbaf607a62c2badf53d84ae450cb187f3b211fb8b89dd640c687a4e.macho)

**实证复核摘要**：样本为 macOS AtomicStealer 系 FAT Mach-O，引用 Security[.]framework 并携带加密字符串表，行为面符合静默凭据窃取器；但二进制高度不透明，未实测到假密码弹窗等 UI 诱骗证据，按严苛口径重分类为 silent_infostealer_dropper。静态边界：opaque_binary_behavior_only，结论仅基于元数据与行为面推断。

**本地磁盘实测证据锚点**：
- Mach-O 通用二进制（magic cafebabe 双架构），大小 1,232,160 字节，printable_ratio 仅 0.001；8340 条字符串多为高熵 base64 串，仅见 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 等明文框架路径。
- 实测 urls 为空、has_pwd_input=false，ui_pwd_hits 仅 'cvv'，无任何可验证的假密码弹窗界面或 C2 地址。

**自查纠偏记录（较旧版报告修正项）**：
- MD 自述‘死循环系统密码框’并标注 macos_fake_password_dialog，但 ground_truth has_pwd_input=false、ui_pwd_hits 仅命中 'cvv'，无 UI 密码框实测证据，不满足 [密码框诱导] 严苛拆分口径。
- MD 声称 SG 与 page-tagger 可解；样本为 FAT Mach-O、printable_ratio=0.001、字符串表高熵加密且 urls 为空，SG 与 page-tagger 均无法取证。
<!-- CLAUDE_AUDIT_END -->
