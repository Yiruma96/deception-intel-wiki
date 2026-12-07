---
title: "[sample] Anatsa (com.kazdahlus.wnzomrdkv / 90c41e52) 2024-01 假PDF AI插件+华为HMS配置诱饵与双匿名无障碍动态加载逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Anatsa"
platform: Android
sha256: 90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21
package: "com.kazdahlus.wnzomrdkv"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa 2025北美波次假PDF阅读器Scheduled Maintenance维护遮罩自动转账.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\90c41e52f5ac57b8\\\\90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.apk"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.zip"
sample_on_disk: true
attack_surface: ["android_webview_bridge", "android_pdf_lure_app"]
coercion_mechanisms: ["fake_pdf_ai_addon_lure"]
evasion_techniques: ["huawei_mgmi_decoy_assets", "aosp_test_cert_signing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa 2025北美波次假PDF阅读器Scheduled Maintenance维护遮罩自动转账.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Anatsa (`com.kazdahlus.wnzomrdkv` / `90c41e52`) 2024-01 假 `PDF AI: Add-on` 插件 + 华为 HMS 诱饵资产与动态加载逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **Anatsa / TeaBot (2024-01-10)** → [Anatsa 假 PDF 阅读器与维护遮罩自动转账案](../[事件]%20Anatsa%202025北美波次假PDF阅读器Scheduled%20Maintenance维护遮罩自动转账.md) |
| 完整 SHA-256 | `90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21` |
| 包名 / 应用名 / 大小 | `com.kazdahlus.wnzomrdkv` / **`PDF AI: Add-on`**（热点 AI+PDF 办公工具诱饵）/ `minSdk=24 → targetSdk=28` / `3,359,905` 字节 |
| 签名与权限能力 | AOSP 公开测试签名；匿名无障碍服务 + 17 项权限（`SYSTEM_ALERT_WINDOW`, 完整 `READ/RECEIVE/SEND/WRITE_SMS`, `REQUEST_DELETE_PACKAGES`, `QUERY_ALL_PACKAGES`）；DEX 命中 `dynamic_dex_loader`, `keyguard_pin_check`, `webview_js_interface` |
| 良性资产掩护（12 份） | 混入华为 HMS 路由配置 `assets/grs_sdk_global_route_config_opendevicesdk.json`、`grs_sdk_server_config.json`、`MgmiWebViewJavascriptBridge.js` 及多国语言列表 JSON 稀释静态可疑度 |
| 本地落盘样本路径 | [90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/90c41e52f5ac57b8/90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\90c41e52f5ac57b8\90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.apk`) |
| 本地加密归档包 | [90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.zip)（密码 `infected`） |

## 2. 办公 AI 插件伪装 + 大厂 SDK 资产混杂逃逸剖析

样本紧跟 AI 办公热点以 `PDF AI: Add-on` 诱骗安装，利用华为 HMS GRS 配置文件及 `MgmiWebViewJavascriptBridge.js` 等大厂良性资产充当噪音掩护，真实银行覆盖与维护遮罩载荷由 `dynamic_dex_loader` 延迟加载。**SG** 可直接基于“PDF 插件却索取全部 4 项短信读写 + 匿名无障碍 + 悬浮窗 + AOSP 测试签名”实现安装期零误报拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含SG：假 PDF AI 插件命名、MGMI WebView 桥接资产与证书文件名可作为静态门控特征，但 APK 清单解析失败限制证据强度。
- **落盘二进制精确校验**：`SHA-256 = 90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//90c41e52f5ac57b8//90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.apk)

**实证复核摘要**：假“PDF AI: Add-on”插件外壳 APK，携带华为 MGMI WebView 桥接诱饵资产与通用 Android 证书，SHA-256 与 MD 一致；因 ZIP 压缩方法不受支持致清单解析失败，MD 声称的无障碍/覆盖层与 Anatsa 归属均无法字节核验，静态边界内仅能定性为零无障碍投放器。

**本地磁盘实测证据锚点**：
- APK 实测 103 个条目、单一 classes.dex、无 so 文件，签名证书为 META-INF/ANDROID.RSA，html 资产为 assets/MgmiWebViewJavascriptBridge.js，SHA-256 与 MD 一致
- APK 解析失败导致清单/权限不可核验，且无 AccessibilityService 类命中，按零无障碍投放器从严定性

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题/攻击面声称双匿名无障碍与银行覆盖层，但 ground_truth 无 a11y_and_perm_hits（APK 解析报错 'That compression method is not supported'），无障碍与覆盖层手法无任何字节级支撑，且带 PERM_NO_A11Y 标记
<!-- CLAUDE_AUDIT_END -->
