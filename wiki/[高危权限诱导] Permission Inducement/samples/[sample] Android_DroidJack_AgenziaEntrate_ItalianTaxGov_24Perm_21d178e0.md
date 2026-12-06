---
title: "Android DroidJack 仿意大利税务局 AgenziaEntrate（net.droidjack.server + 24 权限 SDK 17 实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "DroidJack (SandroRAT)"
sha256: "21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337"
first_seen: "2023-03-27"
source_pool: "live_malwarebazaar"
parent_event: "[事件] DroidJack远控木马捆绑首发期Pokémon GO侧载安装包借跨区抢先体验诱导授予全权控制案.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\21d178e0688af591\21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip"
attack_surface: ["Android-Commercial-RAT-Abuse", "Android-TaxGov-Impersonation"]
coercion_mechanisms: ["italian-tax-revenue-agency-impersonation"]
evasion_techniques: ["legacy-targetsdk-17-static-permissions", "zero-manifest-a11y-declaration", "reused-thirdparty-dev-cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Android DroidJack 仿意大利税务局 AgenziaEntrate（net.droidjack.server + 24 权限 SDK 17 实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337` |
| **原始交付文件名 / 归档** | `infofs.apk` |
| **归属家族 / 赛道** | `DroidJack (SandroRAT)` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2023-03-27`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `260,479` 字节 |
| **本地落盘路径（永久留存）** | [21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/21d178e0688af591/21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.apk) |
| **本地归档路径** | [21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/21d178e0688af591964ae00b71263d2e086706017ebc98d7488d57771144d337.zip) |
| **父级事件档案** | [[[事件] DroidJack远控木马捆绑首发期Pokémon GO侧载安装包借跨区抢先体验诱导授予全权控制案]] |

## 2. 核心发现摘要

商业化 Android 远控套件 **`DroidJack`（SandroRAT）** 冒充意大利国家税务局 **`AgenziaEntrate`** 的定向政务诱饵实样（直接保留家族包名 `net.droidjack.server`，24 项权限，`targetSdk=17`，`a11y=0`）。样本借极低 `targetSdk=17` 在安装期一次性索取短信、通话录音、相机、GPS 与通讯录全套隐私监控权限，却由印尼开发者测试证书（`lorenz@londatiga.net, Bandung, ID`）签发，毫无官方税务局身份可言。

## 3. 逆向与静态结构实证

- 商业 RAT 家族指纹与政务冒充：保留 `net.droidjack.server` 原始包名却将桌面名设为意大利权威税务机构 `AgenziaEntrate`，形成极其鲜明的身份背离。
- 24 权限低 SDK 静默收割：`targetSdk=17` 绕过现代运行时动态权限弹窗，无需无障碍即可持续监听通话、短信与位置。

## 4. 完整诱导与攻击链还原

以意大利税务局退税/欠税通知短信诱导安装 `AgenziaEntrate.apk` -> 安装即静态获授 24 项敏感隐私权限 -> 连接 DroidJack 控制端远程读取短信验证码、录音并实时定位。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-Commercial-RAT-Abuse`, `Android-TaxGov-Impersonation`
- **诱导心理机制**：`italian-tax-revenue-agency-impersonation`
- **对抗逃逸特征**：`legacy-targetsdk-17-static-permissions`, `zero-manifest-a11y-declaration`, `reused-thirdparty-dev-cert`
- **分层落地判定**：`SG` 针对 `net.droidjack.*` 已知商业 RAT 命名空间 + 冒充政府税务名 `AgenziaEntrate` + `targetSdk<=19` 零误报秒级判黑；`HSDR` 阻断后台隐蔽录音与短信外传。
