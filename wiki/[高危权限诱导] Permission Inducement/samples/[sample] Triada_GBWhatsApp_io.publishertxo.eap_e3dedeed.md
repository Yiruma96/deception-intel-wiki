---
title: "[sample] Triada (io.publishertxo.eap / e3dedeed) 2026-02 仿GBWhatsApp盗版修改客户端+VPN流量劫持与macOS Chrome 143 UA伪装逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Triada"
platform: Android
sha256: e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76
package: "io.publishertxo.eap"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Crypto Clipper剪贴板劫持木马借GitVenom与Triada替换钱包地址.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e3dedeedfa33296d\\e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.zip"
sample_on_disk: true
attack_surface: ["clipboard_access", "trojanized_messenger_mod"]
coercion_mechanisms: ["pirated_gbwhatsapp_lure"]
evasion_techniques: ["zero_a11y_minimal_permissions", "custom_native_payload_libs"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Crypto Clipper剪贴板劫持木马借GitVenom与Triada替换钱包地址.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Triada (`io.publishertxo.eap` / `e3dedeed`) 2026-02 仿 `GBWhatsApp` 盗版修改客户端 + VPN 流量劫持与 Chrome 143 UA 伪装逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Triada (2026-02-05)** → [Crypto Clipper 与 Triada 劫持案](../[事件]%20Crypto%20Clipper剪贴板劫持木马借GitVenom与Triada替换钱包地址.md) |
| 完整 SHA-256 | `e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76` |
| 包名 / SDK / 大小 | `io.publishertxo.eap` / `minSdk=24 → targetSdk=33` / `10,230,836` 字节 |
| 桌面伪装名 / 签名 | **`GBWhatsApp`**（高频盗版 WhatsApp 修改版诱饵）｜ 证书：`CN=AndroidDebug, O=Android, C=US` |
| 权限与 DEX 能力 | 仅 11 项极简权限（零无障碍/零设备管理/零短信），DEX 命中 **`vpn_service_prepare`**；资源表自定义桌面伪装 UA：`Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 ... Chrome/143.0.0.0 Safari/537.36` |
| 本地落盘样本路径 | [e3dedeed...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e3dedeedfa33296d/e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e3dedeedfa33296d\e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.apk`) |
| 本地加密归档包 | [e3dedeed...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.zip)（密码 `infected`） |

## 2. 2026 年非官方 IM 改包诱饵 + A8 `VpnService` 流量劫持边界剖析

1. **利用第三方修改版 `GBWhatsApp` 刚需诱导安装**：以增强版 WhatsApp 为诱饵绕开官方商店，仅申请 11 项常规权限以规避权限审计。
2. **诱导开启 `VpnService`（A8 代理权限）+ 桌面浏览器 UA 伪装**：通过 `VpnService.prepare()` 弹出系统“网络连接请求”建立本地代理隧道劫持流量/广告欺诈，并以最新 `Chrome/143.0.0.0` macOS 桌面端 UA 伪装后端 WebView 请求，规避广告/风控接口对移动端的校验。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR（可检出 ✅；诚实交代边界 ⚠️）**：此类 10 MB 极简权限改包样本无显式无障碍引导话术，主要靠 **SG** 识别“调试证书 `AndroidDebug` 冒名 `GBWhatsApp` + 非正规包名 `io.publishertxo.eap` + `VpnService.prepare()`”，叠加 **HSDR** 对非正规 VPN 应用触发系统 VPN 授权弹窗的行为进行二次风险预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测无假密码框或诱骗登录 UI，仅命中 login/signin/webview 字符串，SG 判定证据不足。
- **落盘二进制精确校验**：`SHA-256 = e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e3dedeedfa33296d/e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.apk)

**实证复核摘要**：仿 GBWhatsApp 的修改客户端 APK，静态实测无壳、零无障碍且具剪贴板读取权限，形态更接近剪贴板劫持木马而非权限诱导；VPN 劫持与 UA 伪装未获字节级印证，运行时行为受静态边界限制。

**本地磁盘实测证据锚点**：
- 实测单 classes.dex 共 1,704,352 字节、无 packer 命中，manifest 声明 GET_CLIPS（剪贴板读取）与 BIND_JOB_SERVICE 后台任务权限
- a11y_and_perm_hits 为空数组、无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService 声明，属零无障碍样本；另含 res/C4.js 与 libifzhkb.so 等非标准资产与原生库

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题声称 VPN 流量劫持，但实测 manifest_permissions 无 BIND_VPN_SERVICE，VPN 能力未获字节级印证
- MD 将 SG 列入 solvable_layers，但实测无假密码框/诱骗 UI 文案，SG 可解性证据不足
<!-- CLAUDE_AUDIT_END -->
