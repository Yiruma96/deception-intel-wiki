---
title: "[sample] AMOS (CoreImageAgent-1.4.137 / 3a1ef9d0) 2026-12-06 6.7MB通用胖二进制Mach-O仿冒Apple系统守护进程与Ad-Hoc签名逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "AMOS"
platform: macOS
sha256: 3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb
package: "CoreImageAgent-1.4.137"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\3a1ef9d0cc9efbec\\\\3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.zip"
sample_on_disk: true
attack_surface: ["macOS-fat-Mach-O-infostealer", "obfuscated-strings"]
coercion_mechanisms: ["fake-system-password-prompt"]
evasion_techniques: ["full-string-base64-obfuscation", "adhoc-codesign-spoof"]
solvable_layers: ["3B-Agent"]
track: 密码框诱导
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] AMOS (`CoreImageAgent-1.4.137` / `3a1ef9d0`) 2026-12-06 6.7 MB 通用胖二进制 Mach-O 仿冒 Apple 系统守护进程逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **Atomic macOS Stealer / AMOS (2026-12-06 当日捕获)** → [AMOS 2025–2026 持久化与分发演进案](../[事件]%20Atomic%20macOS%20Stealer%20AMOS%202025演进新增持久化后门与ClickFix分发.md) |
| 完整 SHA-256 | `3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb` |
| 二进制架构与体积 | **Mach-O Universal Fat（2 架构：`arm64` + `x86_64`）** / `6,710,672` 字节 |
| 代码签名与伪装标识 | CodeDirectory `version=0x20400, flags=0x2`（**纯 Ad-Hoc 本地自签，无 Apple Developer ID 证书**），但伪造系统感标识 **`CoreImageAgent-1.4.137`** |
| 动态链接库与静态特征 | 仅链接 `dyld`, `libSystem.B.dylib`, `libc++.1.dylib`（含 `@loader_path/../Modules`）；明文字符串全量密文/Base64 块混淆以对抗 YARA 关键词扫描 |
| 本地落盘样本路径 | [3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3a1ef9d0cc9efbec/3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3a1ef9d0cc9efbec\3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.macho`) |
| 本地加密归档包 | [3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.zip)（密码 `infected`） |

## 2. 2026-12 最新 AMOS 静态对抗演进特征

1. **仿冒苹果系统图形服务名 + 6.7 MB 双架构膨胀与全字符串密文化**：本样本在 CodeDirectory 中伪造类似 macOS 原生守护进程名 `CoreImageAgent-1.4.137`，但实际 `flags=0x2` 暴露其为纯 Ad-Hoc 签名，且内部全部 `osascript`/密码弹窗提示与浏览器路径均被高熵 Base64/加密块取代，令纯静态关键词检索（`display dialog` / `dscl` / `Keychain`）全部归零。
2. **运行时界面诱骗必然暴露宿主错配**：无论静态层如何加密膨胀，只要其在运行期解密并拉起假系统密码弹窗索要登录口令，窗口真实归属进程（Ad-Hoc 签名非系统进程或派生出的 `osascript`）与弹窗宣称的系统认证身份即刻产生不可伪造的宿主错配。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG（Ad-Hoc 冒名系统守护进程 + 高熵字符串块）+ HSDR + page-tagger + 3B-Agent（四层可穿透 ✅）**：直接论证面向鸿蒙 PC / macOS 的**“窗口真实宿主身份校验（对抗系统认证伪造）+ 高敏口令校验行为联动”**为何能无视 2026 年最新全密文 Mach-O 混淆。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 不含 SG：printable_ratio 0.001 且字符串抽样全为随机 Base64 样串，静态不可解，MD 标注 SG 属越界。
- **落盘二进制精确校验**：`SHA-256 = 3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//3a1ef9d0cc9efbec//3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.macho)

**实证复核摘要**：样本为 6.7 MB 全串混淆的 fat Mach-O，按静态边界只能做行为层观测；AMOS 假密码弹窗定性来自家族与 MD 语境，无法由现有字节复核，MD 的 SG/page-tagger 可解层标注需改写。

**本地磁盘实测证据锚点**：
- 6,710,672 字节 fat Mach-O（magic `cafebabe`，2 个架构切片），printable_ratio 0.001、binary_string_count 16,281，所列 interesting_strings 全为随机 Base64 样串。
- sha256 与 MD 一致（3a1ef9d0…504eb），仅能确认通用胖二进制形态与全串混淆特征，未见明文 URL、路径或 UI 文案。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的字符串抽样全为随机 Base64 样串，MD 所称假系统密码弹窗与仿冒 CoreImageAgent 无法由字节复核
- MD 将 SG、page-tagger 列入 solvable_layers，但本件为不透明非网页二进制，静态不可解，应降为行为观测
- MD 缺 source_pool 与标准 parent_page 字段（E8 标记）
<!-- CLAUDE_AUDIT_END -->
