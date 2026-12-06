---
title: "Android Hydra 仿 Chrome 银行覆盖木马（AOSP+NP 双重签名 + 5 入口别名 + 混入合规定位 SDK 伪装实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Android"
family: "Hydra"
sha256: "9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd"
first_seen: "2024-02-04"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9cf1ad53db4a31e4\9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd.zip"
attack_surface: ["Android-Overlay-Credential-Phishing", "Android-Accessibility-Abuse", "Android-Notification-Listener"]
coercion_mechanisms: ["fake-chrome-security-update-lure", "multi-alias-icon-camouflage"]
evasion_techniques: ["dual-cert-aosp-plus-nanjing-np", "5-launcher-aliases", "commercial-sdk-padding-umeng-amap", "dynamic-dex-loader"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android Hydra 仿 Chrome 银行覆盖木马（AOSP+NP 双重签名 + 5 入口别名 + 混入合规定位 SDK 伪装实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd` |
| **原始交付文件名 / 归档** | `chrome.apk` |
| **归属家族 / 赛道** | `Hydra` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2024-02-04`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,166,220` 字节 |
| **本地落盘路径（永久留存）** | [9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9cf1ad53db4a31e4/9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd.apk) |
| **本地归档路径** | [9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9cf1ad53db4a31e4be0cfba7bf15f1e414cdf12327063a419be6cdea4700adfd.zip) |
| **父级事件档案** | [[[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据]] |

## 2. 核心发现摘要

欧洲主流银行覆盖木马 `Hydra` 实样（`pkg=com.lzqpbjlnr.lmrmmdyei`，仿 `Chrome`，28 项权限，`a11y=1 + admin=1 + notif=1`，5 个 Launcher 别名）。本样本展示了一种极具迷惑性的静态降噪手法：在恶意代码内刻意混入大量正规商业 SDK 字符串（友盟 `developer.umeng.com`、高德定位 `lbs.amap.com`），同时由**泄露 AOSP 密钥 + 南京 `CN=np`** 双重签名，DEX 命中 `dynamic_dex_loader` 与 `keyguard_pin_check` 并在内网调试段遗留 `10[.]38[.]162[.]35:9085` 测试端口痕迹。

## 3. 逆向与静态结构实证

- 正规商业 SDK 噪音填充：DEX URL 列表混入 `developer[.]umeng[.]com` 与 `lbs[.]amap[.]com` 官方文档链接，同时隐藏真实 `dynamic_dex_loader` 二阶段银行注入模块，干扰仅凭 SDK 白名单降权的传统静态引擎。
- 双重黑产证书与 5 入口换标：同时携带 `android@android.com`（AOSP 测试钥）与 `CN=np, L=南京`（NP Manager）双证书，声明 5 个 Launcher 活动与无障碍/设备管理/通知监听三件套。
- 锁屏与覆盖层能力：命中 `keyguard_pin_check` 以在锁屏界面或银行 App 前台唤醒时触发凭证窃取覆盖层。

## 4. 完整诱导与攻击链还原

以浏览器/安全插件更新诱导侧载 -> 借 5 别名图标伪装与三高危权限站稳脚跟 -> 动态加载银行覆盖层 DEX 窃取网银登录密码、PIN 码及短信/通知 OTP。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Overlay-Credential-Phishing`, `Android-Accessibility-Abuse`, `Android-Notification-Listener`
- **诱导心理机制**：`fake-chrome-security-update-lure`, `multi-alias-icon-camouflage`
- **对抗逃逸特征**：`dual-cert-aosp-plus-nanjing-np`, `5-launcher-aliases`, `commercial-sdk-padding-umeng-amap`, `dynamic-dex-loader`
- **分层落地判定**：`SG` 显式忽略商业统计/地图 SDK 白名单加分，紧盯“仿 `Chrome` + AOSP/NP 双证书 + `a11y+admin+notif` + `dynamic_dex_loader`”核心骨架；`HSDR` 与 `page-tagger` 协同拦截运行期银行覆盖层弹窗与锁屏 PIN 窃取。
