---
title: "Android 2025-12 BankBot 仿 Chrome（11 个伪装桌面入口别名 + 33 权限三高危组件 + NP 加壳实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Android"
family: "BankBot"
sha256: "e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca"
first_seen: "2025-12-19"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e4acebbaf1008ad2\e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca.zip"
attack_surface: ["Android-Overlay-Credential-Phishing", "Android-Multi-Alias-Icon-Morphing", "Android-Accessibility-Abuse"]
coercion_mechanisms: ["fake-chrome-browser-lure", "dynamic-launcher-icon-switching"]
evasion_techniques: ["11-launcher-activity-aliases", "nanjing-cn-np-packer-cert", "encrypted-stub-dex-zero-static-hits"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android 2025-12 BankBot 仿 Chrome（11 个伪装桌面入口别名 + 33 权限三高危组件 + NP 加壳实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca` |
| **原始交付文件名 / 归档** | `Chrome.apk` |
| **归属家族 / 赛道** | `BankBot` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2025-12-19`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,256,192` 字节 |
| **本地落盘路径（永久留存）** | [e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e4acebbaf1008ad2/e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca.apk) |
| **本地归档路径** | [e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e4acebbaf1008ad281cd36a9b49d7b549db310267df7ddd69e4aa82b967eb4ca.zip) |
| **父级事件档案** | [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |

## 2. 核心发现摘要

2025-12-19 捕获的重度加壳 `BankBot` 银行凭证覆盖木马（`pkg=p58nnnk6.g1yzgjjs.owr0gy`，仿 `Chrome`，`targetSdk=28`，33 项权限）。与 `Coper` 的“零图标隐身”走向另一极端，该样本在 Manifest 中一次性声明 **11 个 `CATEGORY_LAUNCHER` 入口别名**，用于在运行期动态切换为银行、系统设置或通信应用图标掩护持久驻留，同时集成无障碍、设备管理与通知监听三重权限。

## 3. 逆向与静态结构实证

- 11 入口动态换标架构：`launcher_activities=11`（典型 `activity-alias` 动态启用/禁用机制），配合 `a11y=1 + admin=1 + notif=1` 实施网银登录覆盖层劫持与 SMS/推送验证码盗取。
- 全量壳保护与 NP 证书：主 DEX 静态 `dex_hits=0`、ARSC 资源被抽空，签名证书为 `CN=np, L=南京, ST=江苏, C=中国`，印证即便主 DEX 被 NP Manager 完整加密，Manifest 的 11 个 Launcher 别名与 33 项三高危权限组合仍构成极强静态特征。
- 目标降级策略：刻意将 `targetSdk` 锁在 `28`（Android 9）以放宽后台弹窗（`SYSTEM_ALERT_WINDOW` 覆盖层）与隐式存储访问限制。

## 4. 完整诱导与攻击链还原

以伪装 Chrome 更新诱导侧载 -> 激活无障碍与通知监听 -> 按预设策略切换 11 个桌面图标别名防清理 -> 在检测到受害者打开银行 App 时弹出高仿 WebView/HTML 登录覆盖层窃取账户密码与 2FA 验证码。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Overlay-Credential-Phishing`, `Android-Multi-Alias-Icon-Morphing`, `Android-Accessibility-Abuse`
- **诱导心理机制**：`fake-chrome-browser-lure`, `dynamic-launcher-icon-switching`
- **对抗逃逸特征**：`11-launcher-activity-aliases`, `nanjing-cn-np-packer-cert`, `encrypted-stub-dex-zero-static-hits`
- **分层落地判定**：`SG` 针对 `targetSdk<=29` + 非谷歌包名仿 `Chrome` + `launchers>=5` + `a11y+admin+notif` + `CN=np` 证书直接判黑（免疫 DEX 加壳）；`HSDR` 在后台进程触发顶部悬浮覆盖层劫持银行窗口焦点时拦截；`page-tagger` 识别银行品牌登录覆盖页面；`3B-Agent` 跨层判定凭证窃取。
