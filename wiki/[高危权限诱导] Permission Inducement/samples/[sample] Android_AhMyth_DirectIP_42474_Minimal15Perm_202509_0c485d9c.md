---
title: "Android 2025-09 AhMyth 原版远控（15 权限零无障碍 + 裸 IP 42474 端口直连 + 泄露 AOSP 签名实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "AhMyth"
sha256: "0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed"
first_seen: "2025-09-13"
source_pool: "live_malwarebazaar"
parent_event: "[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0c485d9cbf8aae82\0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.zip"
attack_surface: ["Android-OpenSource-RAT-Abuse", "Android-Spyware-Surveillance"]
coercion_mechanisms: ["direct-sideload-surveillance-rat"]
evasion_techniques: ["zero-manifest-a11y-declaration", "legacy-targetsdk-18-bypass", "leaked-aosp-testkey", "direct-ip-42474-c2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Android 2025-09 AhMyth 原版远控（15 权限零无障碍 + 裸 IP 42474 端口直连 + 泄露 AOSP 签名实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed` |
| **原始交付文件名 / 归档** | `Ahmyth.s.apk` |
| **归属家族 / 赛道** | `AhMyth` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2025-09-13`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `269,776` 字节 |
| **本地落盘路径（永久留存）** | [0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0c485d9cbf8aae82/0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.apk) |
| **本地归档路径** | [0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0c485d9cbf8aae82788b863512c750ea0b01a859ac4c7ae2461ed52482c02fed.zip) |
| **父级事件档案** | [[[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案]] |

## 2. 核心发现摘要

2025-09-13 捕获的 **`AhMyth`** 原版远控实样（`pkg=ahmyth.mine.king.ahmyth`，仅 15 权限、`targetSdk=18`、`a11y=0`，由泄露 AOSP 测试钥签发），静态明文暴露裸 IP 高端口 C2 **`hxxp://182[.]92[.]96[.]11:42474?model=`**（阿里云 IP 段）。与 `L3MON` 样本（`0c258de0`）共同证明即使在不启用无障碍服务的传统 15 权限监控木马中，通过低 `targetSdk` 与定向侧载依然能大面积窃取短信、通话记录、麦克风与定位。

## 3. 逆向与静态结构实证

- 明文 C2 与原始构建特征：直连 `hxxp://182[.]92[.]96[.]11:42474?model=`，包名保留 `ahmyth.mine.king.ahmyth`，`targetSdk=18` 以规避 Android 6+ 运行时权限弹窗。
- 泄露 AOSP 证书 `android@android.com`。

## 4. 完整诱导与攻击链还原

通过定向社工或物理接触侧载安装 `AhMyth` -> 借极低 `targetSdk=18` 一次性获取通讯录、短信、定位与录音权限 -> 建立 `182[.]92[.]96[.]11:42474` 长连接实施实时窃听与短信收割。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-OpenSource-RAT-Abuse`, `Android-Spyware-Surveillance`
- **诱导心理机制**：`direct-sideload-surveillance-rat`
- **对抗逃逸特征**：`zero-manifest-a11y-declaration`, `legacy-targetsdk-18-bypass`, `leaked-aosp-testkey`, `direct-ip-42474-c2`
- **分层落地判定**：`SG` 依据 `ahmyth.*` 开源远控指纹 + `targetSdk<=19` + 泄露 AOSP 证书 + 裸 IP 高端口 `?model=` 上线特征直接拦截；`HSDR` 阻断后台静默采集短信/录音外传裸 IP；`3B-Agent` 零误报定性。
