---
title: "[sample] BTMobRat (01dfc974) 2026-12 畸形Manifest对抗解析+息屏零亮度隐蔽控屏与三份加密HTML诱导页逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "BTMobRat"
platform: "Android"
sha256: "01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477"
package: "malformed_empty_axml"
parent_event: "../[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\01dfc9747ca1a149\01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.zip"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_media_projection", "android_virtual_display", "android_vpn_service", "android_credential_phishing"]
coercion_mechanisms: ["encrypted_html_vpn_update_lures", "screen_brightness_zero_stealth_operation", "keyguard_pin_harvesting"]
evasion_techniques: ["malformed_axml_parser_evasion", "encrypted_html_assets", "virtual_display_hidden_vnc"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] BTMobRat (`01dfc974`) 2026-12 畸形 Manifest 对抗解析 + 息屏零亮度隐蔽控屏与三份加密 HTML 诱导页逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **BTMobRat (2026-12-02 首发)** → [BTMobRat 等实测 Unicode 品牌混淆样本](../[事件]%20BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md) |
| 完整 SHA-256 | `01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477` |
| 大小 / 静态异常 | `19,447,101` 字节 ｜ **畸形二进制 Manifest**：Androguard 解析返回 `package=""`、`app_name=""`、`permissions=0`，但成功枚举出无障碍服务与 11 项高危 DEX 行为！ |
| 签名证书 | 伪造商业组织证书：`CN=Jurgen, OU=Enterprise GP Holdings, O=Practi-Plan Mapping, L=Vernon, ST=Virgin Islands, C=YE` |
| 无障碍服务类名 | `sequencer.facilitator.watchdog.hzqnkbigpabbimldayt`（`label=@7F0F0000`，`meta=@7F120000`） |
| DEX 高危能力（11 项） | `a11y_dispatch_gesture`, `a11y_find_by_id`, `a11y_find_by_text`, `a11y_global_action`, `a11y_window_content`, `keyguard_pin_check`, `mediaprojection_capture`, **`screen_brightness_zero`**, `virtual_display`, `vpn_service_prepare`, `webview_js_interface` |
| 加密 HTML 诱导资产 | `assets/vpn_required.html` (`2,014` B)、`assets/up_require.html` (`4,727` B)、`assets/launcher.html` (`6,884` B) — 全部高熵密文封装 |
| 本地落盘样本路径 | [01dfc974...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/01dfc9747ca1a149/01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\01dfc9747ca1a149\01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.apk`) |
| 本地加密归档包 | [01dfc974...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/01dfc9747ca1a1494f0cdb05eae06c0dbca62d516d9f16171424065454169477.zip)（密码 `infected`） |

## 2. 2026 最新畸形 Manifest 对抗 + 加密三联 HTML 诱导与零亮度隐蔽窃密

1. **二进制 AXML 畸形篡改对抗静态扫描**：与常规 APK 不同，本样本在二进制 `AndroidManifest.xml` 中注入结构畸变，导致标准解析器读取 `package`、`app_name` 与 `uses-permission` 全为空，从而绕过依赖 Manifest 权限计数与包名黑名单的传统检测引擎。
2. **三份加密 HTML 诱导资产 + `BaseName=NewUpdate` 伪装**：资源表仅暴露 `BaseName=NewUpdate`，而 `assets/` 中内置 3 份经对称加密的 WebView 引导页：`vpn_required.html`（假 VPN 必开诱导）、`up_require.html`（假更新必装诱导）与 `launcher.html`（入口外壳），运行期解密送入带 `JavascriptInterface` 的 WebView 引导开启无障碍与 VPN 服务。
3. **零亮度屏幕遮蔽 + 虚拟屏幕 + 锁屏 PIN 窃取**：DEX 同时集成 `screen_brightness_zero`（将屏幕亮度压至 0 伪造黑屏息屏态）、`mediaprojection_capture`、`virtual_display`（隐藏虚拟显示屏后台操作网银）与 `keyguard_pin_check` + 全套无障碍手势注入，实现“息屏态静默转账与凭据收割”。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG（畸形 AXML 告警）+ HSDR + page-tagger + 3B-Agent（四层可穿透 ✅）**：静态层对“二进制 AXML 畸形/包名解析异常却含 `AccessibilityService` 与 11 项 DEX 高危 API + 加密 `.html` 资产”直接触发高危异常告警；运行期当加密 HTML 解密渲染至 WebView 并调用 `screen_brightness_zero` / `vpn_service_prepare` / 跳无障碍设置时，端侧 `page-tagger` 与 `HSDR` 无需关心外层加密即可精准拦截。
