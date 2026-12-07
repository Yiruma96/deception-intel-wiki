---
title: "[sample] Banshee (Chrome_6.53 / f3309b78) 2026-12-03 仿冒Chrome Ad-Hoc双架构极简Mach-O全密文窃密器逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Banshee"
platform: macOS
sha256: f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff
package: "Chrome_6.53"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\f3309b78a408a62d\\\\f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip"
sample_on_disk: true
attack_surface: ["macos_macho_stealer", "opaque_credential_theft"]
coercion_mechanisms: ["no_verified_ui_lure"]
evasion_techniques: ["universal_fat_macho", "full_string_encryption"]
solvable_layers: ["HSDR"]
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Banshee (`Chrome_6.53` / `f3309b78`) 2026-12-03 仿冒 Chrome Ad-Hoc 双架构极简 Mach-O 全密文窃密器逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **Banshee Stealer (2026-12-03 首发)** → [Banshee 复用 XProtect 算法规避检测案](../[事件]%20Banshee%20macOS窃密器复用Apple%20XProtect加密算法规避检测.md) |
| 完整 SHA-256 | `f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff` |
| 伪装文件名与架构 | `Chrome_6.53` / **Mach-O Universal Fat (2 架构)** / `235,504` 字节 |
| 代码签名与静态特征 | 纯 Ad-Hoc 签名（`flags=0x2`，Identifier 伪造为 **`Chrome-55554944d75614fff18d3265bee868443f9285e3`**）；仅链接 `dyld`/`libSystem.B`/`libc++.1`，明文敏感字符串零暴露 |
| 本地落盘样本路径 | [f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f3309b78a408a62d/f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f3309b78a408a62d\f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho`) |
| 本地加密归档包 | [f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.zip)（密码 `infected`） |

## 2. 2026 年底精简双架构全密文浏览器伪装特征

样本将体积压缩至仅 235 KB 的通用双架构 C++ 二进制，把 CodeDirectory 标识伪装为 `Chrome-55554944...`（正版 Google Chrome 必由 `Developer ID Application: Google LLC` 签发且绝不会以 Ad-Hoc 形态发布），所有弹窗话术与目标浏览器路径均在内存按需解密，典型代表 2026 年主流 macOS 窃密器“极简静态面 + 运行时动态解密弹窗”范式。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（四层可稳检 ✅）**：SG 可秒级识别“非 Google 官方签名的 Ad-Hoc `Chrome-*` 二进制”；运行时由窗口归属与密码框语义校验双保险拦断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 二进制全密文、无可读 UI 文本，GT 无法证实假密码弹窗，不含可判定的 SG 证据
- **落盘二进制精确校验**：`SHA-256 = f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//f3309b78a408a62d//f3309b78a408a62dd01ad23e2d8401c1117f335bb7e61e7442aeaf2c7b72a0ff.macho)

**实证复核摘要**：该样本为全密文 Mach-O 二进制，静态仅能确认外层格式与极低可打印率，属不透明边界；按严苛口径无法证实 MD 所述假密码弹窗，应归入无 UI 的后台静默窃密/投递类别。

**本地磁盘实测证据锚点**：
- magic=cafebabe 表明为通用双架构 Mach-O，大小 235,504 字节；printable_ratio=0.001、binary_string_count=347 但无可读行为串
- GT 中 urls、ui_pwd_hits 均为空，has_pwd_input=false，无密码输入或登录界面痕迹

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 macos_fake_password_dialog 与 fake_system_password_prompt_chain，但 GT 的 ui_pwd_hits 与 urls 均为空且 has_pwd_input=false，无任何 UI 证据
- printable_ratio=0.001、interesting_strings 为空，MD 中全部行为描述无法做字节级验证
<!-- CLAUDE_AUDIT_END -->
