---
title: "[sample] Anatsa (com.kazdahlus.wnzomrdkv / 90c41e52) 2024-01 假PDF AI插件+华为HMS配置诱饵与双匿名无障碍动态加载逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Anatsa"
platform: "Android"
sha256: "90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21"
package: "com.kazdahlus.wnzomrdkv"
parent_event: "../[事件] Anatsa 2025北美波次假PDF阅读器Scheduled Maintenance维护遮罩自动转账.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\90c41e52f5ac57b8\\90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21.zip"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_sms_hijack", "android_banking_overlay"]
coercion_mechanisms: ["fake_pdf_ai_addon_lure", "blank_a11y_service_and_launcher_name"]
evasion_techniques: ["huawei_hms_and_mgmi_decoy_assets", "aosp_public_test_key_signing", "dynamic_dex_loader"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
