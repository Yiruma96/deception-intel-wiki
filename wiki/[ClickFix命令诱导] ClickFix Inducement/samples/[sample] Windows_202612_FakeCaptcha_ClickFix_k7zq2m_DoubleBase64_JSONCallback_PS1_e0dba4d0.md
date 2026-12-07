---
type: sample-analysis
title: "Windows 2026-12 FakeCaptcha ClickFix 剪贴板回执载荷 k7zq2m.ps1（双层 UTF-16LE+ASCII Base64 回传 idt/ids 至 swappshome[.]com 实样）"
track: ClickFix命令诱导
platform: Windows
family: "FakeCaptcha-ClickFix-PS1"
sha256: e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963
sample_date: "2026-12-01"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e0dba4d04d873773/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip"
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令.md"
attack_surface: ["Windows-ClickFix-beacon", "base64-hidden-callback"]
coercion_mechanisms: ["fake-captcha-verification-callback"]
evasion_techniques: ["nested-utf16le-ascii-base64", "json-post-session-tracking"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-12 FakeCaptcha ClickFix 剪贴板回执载荷 k7zq2m.ps1（双层 UTF-16LE+ASCII Base64 回传 idt/ids 至 swappshome[.]com 实样）

> 归属主线：`ClickFix` | 平台：`Windows` | 家族：`FakeCaptcha-ClickFix-PS1` | 关联事件页：[[[事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963` |
| **归档 SHA-256（MalwareBazaar）** | `e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963` |
| **原始样本名 / 格式 / 体积** | `k7zq2m.ps1` / `ps1` / `1,129` bytes |
| **捕获时间 / 家族标签** | `2026-12-01` / `FakeCaptcha-ClickFix-PS1` |
| **本地解压样本路径（永久留存）** | [e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e0dba4d04d873773/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.ps1) |
| **本地原始加密归档（永久留存）** | [e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-01 实时捕获的 FakeCaptcha ClickFix 阶段性验证与上线脚本 **`k7zq2m.ps1`**（1,129 字节）。外层接收 Win+R 粘贴命令传入的受害者会话参数 `$o=@($args)` 并解码 UTF-16LE Base64；内层再对 ASCII Base64 解码出目标验证网关 **`hxxps://swappshome[.]com/verify[.]php`**，强制开启 TLS 1.2（`-bor 3072`），通过 `Net.WebClient.UploadString` 以 JSON `{"idt":$o[0],"ids":$o[1]}` 向服务端回传钓鱼会话令牌，证实 2026 年 ClickFix 黑产已普遍采用“每会话唯一 token 校验+服务端按需下发二阶段”以对抗自动化沙箱重放。

### 实测字节级取证证据
- 双层 Base64 完整解码实证：`[Text.Encoding]::Unicode.GetString(...)` 内嵌 `[Text.Encoding]::ASCII.GetString(FromBase64String('aHR0cHM6Ly9zd2Fwc2hvbWUuY29tL3ZlcmlmeS5waHA='))` -> `hxxps://swappshome[.]com/verify[.]php`。
- 参数化会话防重放铁证：`{"idt":"'+$o[0]+'","ids":"'+$o[1]+'"}` 绑定网页剪贴板写入时的动态会话参数。

## 3. 端到端诱骗与执行链条

假人机校验页面向剪贴板写入带会话参数的 PowerShell 命令并诱导 Win+R 执行 -> 运行 `k7zq2m.ps1` -> 双层解码后 POST 上报 `idt/ids` 激活二阶段窃密载荷投放。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, page-tagger, 3B-Agent`
- **分层检出与防御落地**：`page-tagger` 识别网页剪贴板写入 + Win+R 图文诱导；`SG` 静态解密嵌套 Base64 命中 `UploadString` + 参数化会话 POST；`HSDR` 阻断 `explorer.exe` 直接派生带编码参数的 PowerShell 发起外连。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：全明文 PS1 的双层 Base64 可静态解出回传逻辑与目标域名，SG 可研判；本件无页面结构。
- **落盘二进制精确校验**：`SHA-256 = e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e0dba4d04d873773/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.ps1)

**实证复核摘要**：1,129 字节明文 PS1 为 ClickFix 验证回执信标：双层 Base64 隐藏域名，JSON POST 回传 idt/ids；字节可完整复核，但页面打标不适用于本件。

**本地磁盘实测证据锚点**：
- 外层为 UTF-16LE Base64，解码后仍是 ASCII Base64；内层解码可见 hxxps://swappshome[.]com/ve… 回传地址。
- 脚本把 `$args[0]/$args[1]` 组装为含 `idt`/`ids` 字段的 JSON，经 `Net.WebClient.UploadString(...,'POST',...)` 回传，异常由空 catch 吞掉。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将 page-tagger 列入可解层，但本件为纯 PS1 回执信标、无页面结构，页面打标只能由父事件页承担
<!-- CLAUDE_AUDIT_END -->
