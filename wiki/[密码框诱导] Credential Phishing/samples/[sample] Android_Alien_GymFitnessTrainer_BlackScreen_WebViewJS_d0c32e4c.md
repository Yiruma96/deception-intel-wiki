---
title: "Android Alien 仿健身应用 Gym and Fitness Trainer（28 权限三高危组件 + 黑屏 + WebView JS 注入实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Android"
family: "Alien"
sha256: "d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec"
first_seen: "2021-12-15"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Sturnus借HTML覆盖层与无障碍窃取欧洲网银凭据及加密聊天.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d0c32e4c17de2950\d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.zip"
attack_surface: ["Android-Overlay-Credential-Phishing", "Android-WebView-JS-Injection", "Android-BlackScreen-Overlay"]
coercion_mechanisms: ["lifestyle-fitness-app-trojan-lure"]
evasion_techniques: ["screen-brightness-zero-stealth", "webview-js-interface-phishing", "dynamic-dex-loader", "leaked-aosp-testkey"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android Alien 仿健身应用 Gym and Fitness Trainer（28 权限三高危组件 + 黑屏 + WebView JS 注入实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec` |
| **原始交付文件名 / 归档** | `04.apk` |
| **归属家族 / 赛道** | `Alien` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-12-15`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,888,561` 字节 |
| **本地落盘路径（永久留存）** | [d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d0c32e4c17de2950/d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.apk) |
| **本地归档路径** | [d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.zip) |
| **父级事件档案** | [[[事件] Sturnus借HTML覆盖层与无障碍窃取欧洲网银凭据及加密聊天]] |

## 2. 核心发现摘要

银行木马 **`Alien`** 伪装生活健身应用 `Gym and Fitness Trainer` 的跨题材实样（`pkg=com.dream.caution`，28 权限，`a11y=1 + admin=1 + notif=1`）。区别于纯系统/浏览器伪装，本样本借日常健身课程外衣规避用户对金融敏感度的警觉，内部实测命中 `screen_brightness_zero`、`webview_js_interface` 与 `dynamic_dex_loader`，集成 OneSignal 推送并留存开发测试端点 `10[.]237[.]14[.]141:9085/pass/v2/register`。

## 3. 逆向与静态结构实证

- 生活类应用的极端权限越界：一款健身训练应用却申报 28 项权限并同时注册无障碍、设备管理与通知监听，结合 `screen_brightness_zero` 与 `webview_js_interface` 构成教科书级“场景-权限严重背离”。
- WebView 注入与测试痕迹：保留 `hxxp://10[.]237[.]14[.]141:9085/pass/v2/register`（与 Wave 38 `Hydra` 同为 `:9085` 端口风格）及 Xiaomi/OneSignal 推送保活组件。

## 4. 完整诱导与攻击链还原

以免费健身训练指南诱导侧载 -> 伪装需要辅助权限优化运动提醒骗取无障碍与通知监听 -> 后台触发 `WebView` JS 注入覆盖网银与社交账号登录页窃密。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Overlay-Credential-Phishing`, `Android-WebView-JS-Injection`, `Android-BlackScreen-Overlay`
- **诱导心理机制**：`lifestyle-fitness-app-trojan-lure`
- **对抗逃逸特征**：`screen-brightness-zero-stealth`, `webview-js-interface-phishing`, `dynamic-dex-loader`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 针对生活/工具类低敏诱饵却请求 `a11y + admin + notif` + `webview_js_interface` + `screen_brightness_zero` 直接标黑；`HSDR` 与 `page-tagger` 阻断非银行应用向银行界面叠加 `WebView` 密码框。
