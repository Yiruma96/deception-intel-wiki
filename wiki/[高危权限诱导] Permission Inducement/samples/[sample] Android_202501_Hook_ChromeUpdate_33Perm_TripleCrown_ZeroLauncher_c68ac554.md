---
title: "Android 2025-01 Hook 银行木马 Chrome Update（33 权限三冠组件 + 零桌面图标 + 汤加 TO 随机词证书实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "Hook-Banker"
sha256: "c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df"
first_seen: "2025-01-09"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c68ac554dc7b0c8f\c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip"
parent_page: "[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
attack_surface: ["Android-Accessibility-Abuse", "Android-DeviceAdmin-Lock", "Android-Notification-Listener", "Android-VNC-RemoteControl"]
coercion_mechanisms: ["fake-chrome-update-installer-pretext", "hidden-zero-launcher-persistence"]
evasion_techniques: ["zero-launcher-activity-hiding", "fully-packed-zero-plaintext-dex", "tonga-to-random-dictionary-cert"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2025-01 Hook 银行木马 Chrome Update（33 权限三冠组件 + 零桌面图标 + 汤加 TO 随机词证书实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df` |
| **归档 SHA-256（MalwareBazaar）** | `c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df` |
| **原始文件名 / 类型** | `44.apk` / `apk`（`5,582,002` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `Hook-Banker` |
| **首次捕获日期 / 情报标签** | `2025-01-09` / `apk, hook` |
| **本地解包实样路径** | [c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c68ac554dc7b0c8f/c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c68ac554dc7b0c8f\c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.apk`) |
| **本地原始加密归档路径** | [c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c68ac554dc7b0c8fec61b7d5527a05e1ecb1c2eac904a460ae839c43c69c67df.zip`) |
| **挂载父页面** | [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |

## 2. 实样深度逆向摘要

2025-01-09 捕获的 **`Hook`（ERMAC 演进分支）`Chrome Update` 银行木马**（`pkg=com.sobleuiac.ptskggnze`，`targetSdk=28`，33 项权限）。样本兼具 **`a11y=1 + admin=1 + notif=1` 三冠组件**与 `launchers=0` 零图标隐身，其主 DEX 经强壳保护致静态原语扫描为空（`dex=[]`），证书则由自动化构建器生成汤加国家码随机英文拼接词 **`CN=tomentosethroughput, C=TO`**（与第 40 波法罗群岛 `CN=foolishsleeping` 属同一自动打包框架）。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.sobleuiac.ptskggnze` / `Chrome Update`（`targetSdk=28`, `minSdk=27`）
- **权限与关键组件**：总计 **33 项权限**；`Accessibility=1`、`DeviceAdmin=1`、`NotificationListener=1`、`VpnService=0`、`HCE_NFC=0`、`Launchers=0`
- **签名证书主体**：`Common Name: tomentosethroughput, Organizational Unit: TO, Organization: tomentosethroughput, Locality: tomentosethroughput, State/Province: tomentosethroughput, Country: TO`（SHA-256: `EF E9 50 03 B8 4C B2 ED F4 35 EE 80 8D E5 9B 69 CE D9 75 7A E4 67 45 B7 58 5E DE 5F CF AB 02 82`）
- 零明文 DEX 强壳对抗：Manifest 暴露 33 权限 + 三冠系统服务 + `launchers=0`，但 DEX 层无明文 API 特征，验证“Manifest 结构+证书异常”对加壳木马的不可替代价值。
- 自动双词字典证书：`CN=tomentosethroughput, O=tomentosethroughput, C=TO`（2025–2052）。

## 4. 真实诱导与攻击链还原

以浏览器安全更新 `Chrome Update` 诱骗安装 -> 零图标潜伏并通过加壳加载器解密 `Hook` 主体 -> 诱导开启无障碍与通知监听 -> 建立实时 VNC 会话并窃取银行与加密钱包凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `Chrome Update` 仿冒名 + `launchers=0` + 三冠组件 + 随机词国别自签即可在不脱壳前提下零误报判黑；`HSDR` 与 `page-tagger` 运行期拦截无障碍滥用。
