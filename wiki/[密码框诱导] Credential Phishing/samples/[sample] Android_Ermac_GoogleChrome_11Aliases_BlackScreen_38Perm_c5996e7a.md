---
title: "Android Ermac 仿 Google Chrome 银行覆盖木马（38 权限 + 11 桌面入口别名 + 屏幕亮度归零黑屏掩护实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Android"
family: "Ermac"
sha256: "c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622"
first_seen: "2023-01-21"
source_pool: "live_malwarebazaar"
parent_event: "[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c5996e7a701f1154\c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip"
attack_surface: ["Android-Overlay-Credential-Phishing", "Android-Multi-Alias-Icon-Morphing", "Android-BlackScreen-Overlay"]
coercion_mechanisms: ["fake-google-chrome-update-lure", "accessibility-service-description-persuasion"]
evasion_techniques: ["11-launcher-activity-aliases", "screen-brightness-zero-stealth", "dynamic-dex-loader", "leaked-aosp-testkey"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android Ermac 仿 Google Chrome 银行覆盖木马（38 权限 + 11 桌面入口别名 + 屏幕亮度归零黑屏掩护实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622` |
| **原始交付文件名 / 归档** | `c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk` |
| **归属家族 / 赛道** | `Ermac` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2023-01-21`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `3,448,133` 字节 |
| **本地落盘路径（永久留存）** | [c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c5996e7a701f1154/c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.apk) |
| **本地归档路径** | [c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622.zip) |
| **父级事件档案** | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 核心发现摘要

覆盖全球数百款银行与加密钱包的租用制木马 **`Ermac`** 实样（`pkg=com.lojibiwawajinu.guna`，仿 `Google Chrome`，38 权限，`targetSdk=28`，`a11y=1 + admin=1 + notif=1`）。样本在 Manifest 注册 **11 个 `CATEGORY_LAUNCHER` 活动别名**以随时切换图标身份，DEX 命中 **`screen_brightness_zero`**（黑屏静默窃密）与 `dynamic_dex_loader`，ARSC 保留专门编写的 `text_accessibility_service_description` 说服文案诱导开启无障碍。

## 3. 逆向与静态结构实证

- 11 入口动态换标 + 38 权限全开：以 `Google Chrome` 切入后可切换为 11 种伪装图标逃避用户手动卸载，同时掌握无障碍、设备管理与通知监听全套金融劫持权限。
- 黑屏静默与动态加载：命中 `screen_brightness_zero` 与 `dynamic_dex_loader`，后台可将屏幕调至全黑执行敏感转账或钱包助记词窃取。
- 泄露 AOSP 证书 + 无意义随机包名 `com.lojibiwawajinu.guna`。

## 4. 完整诱导与攻击链还原

以伪造 Chrome 浏览器更新诱骗侧载 -> 借无障碍服务说明文案诱导授权 -> 动态加载 Ermac 银行/钱包覆盖模板池 -> 劫持网银与加密钱包登录密码并借黑屏操作完成后台盗转。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Overlay-Credential-Phishing`, `Android-Multi-Alias-Icon-Morphing`, `Android-BlackScreen-Overlay`
- **诱导心理机制**：`fake-google-chrome-update-lure`, `accessibility-service-description-persuasion`
- **对抗逃逸特征**：`11-launcher-activity-aliases`, `screen-brightness-zero-stealth`, `dynamic-dex-loader`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 针对冒充 `Google Chrome` + 11 个 Launcher 别名 + 38 权限三组件 + 泄露 AOSP 证书直接判黑；`HSDR` 阻断 `screen_brightness_zero` 与银行前台覆盖弹窗；`page-tagger` 识别高仿银行/钱包 HTML 覆盖层。
