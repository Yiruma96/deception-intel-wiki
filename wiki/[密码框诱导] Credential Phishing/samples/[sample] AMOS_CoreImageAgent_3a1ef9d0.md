---
title: "[sample] AMOS (CoreImageAgent-1.4.137 / 3a1ef9d0) 2026-12-06 6.7MB通用胖二进制Mach-O仿冒Apple系统守护进程与Ad-Hoc签名逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "AMOS"
platform: "macOS"
sha256: "3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb"
package: "CoreImageAgent-1.4.137"
parent_event: "../[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3a1ef9d0cc9efbec\\3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\3a1ef9d0cc9efbec67f9c9d31318bc7208b0ce98c2ae067896587e9ae3d504eb.zip"
sample_on_disk: true
attack_surface: ["macos_fake_password_dialog", "macos_keychain_theft", "macos_browser_wallet_theft"]
coercion_mechanisms: ["spoofed_apple_coreimage_identifier", "fake_system_password_prompt_chain"]
evasion_techniques: ["macho_universal_fat_arm64_x86_64", "adhoc_codesign_spoofed_system_id", "full_string_obfuscation_base64_blobs"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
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
