---
title: "macOS Inqtana / Niqtana（660KB 蓝牙 OBEX/RFCOMM 近场蠕虫与 Launchd 驻留实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "Inqtana (Niqtana)"
sha256: "83e4e13561e93ecbab350b0b8b2f3634f95185fb31876c1282521ba5747af92f"
archive_sha256: "10611f818e49c7b86c93a1902ec3f345f2744031ce59441e526de76f0a01995b"
first_seen: "2006-02-16"
source_pool: "local_objective_see"
parent_event: "[事件] Achilles漏洞利用受限ACL归档阻止Safari写入隔离属性诱导双击突破Gatekeeper与锁定模式案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\83e4e13561e93ecb\Inqtana_Niqtana__Inqtana.tar"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Inqtana (Niqtana).zip"
attack_surface: ["macOS-Bluetooth-Proximity-Propagation", "macOS-Launchd-Persistence"]
coercion_mechanisms: ["bluetooth-file-transfer-accept-lure", "fake-image-archive-disguise"]
evasion_techniques: ["java-bluetooth-rfcomm-stack", "launchd-persistence", "cross-device-obex-push"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# macOS Inqtana / Niqtana（660KB 蓝牙 OBEX/RFCOMM 近场蠕虫与 Launchd 驻留实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `83e4e13561e93ecbab350b0b8b2f3634f95185fb31876c1282521ba5747af92f` |
| **原始交付文件名 / 归档** | `Inqtana (Niqtana).zip` |
| **归属家族 / 赛道** | `Inqtana (Niqtana)` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2006-02-16`（来源：`local_objective_see`） |
| **实测样本大小** | `675,840` 字节 |
| **本地落盘路径（永久留存）** | [Inqtana_Niqtana__Inqtana.tar](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/83e4e13561e93ecb/Inqtana_Niqtana__Inqtana.tar) |
| **本地归档路径** | [Inqtana (Niqtana).zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/Inqtana%20%28Niqtana%29.zip) |
| **父级事件档案** | [[[事件] Achilles漏洞利用受限ACL归档阻止Safari写入隔离属性诱导双击突破Gatekeeper与锁定模式案]] |

## 2. 核心发现摘要

Objective-See 收录的历史标志性 macOS 蓝牙近场蠕虫 `Inqtana`（`Niqtana`，660 KB），通过内嵌 Java 蓝牙栈（`javax/bluetooth/LocalDevice`、`RemoteDevice`、`RFCommConnectionNotifierImpl.java`）主动扫描周边可见蓝牙设备，并利用蓝牙文件传输授权诱导受害者接收并运行副本，同时写入 `LaunchAgents` 持久化。

## 3. 逆向与静态结构实证

- 近场蓝牙传播栈：静态检出 `javax/bluetooth/LocalDevice`、`javax/bluetooth/RemoteDevice`、`javax/bluetooth/ServiceRecord`、`javax/microedition/io/Connector` 与 `RFCommConnectionNotifierImpl.java` 类元数据。
- 持久化机制：样本命中 `launchd` 驻留行为标签，在首次触发后维持跨重启后台扫描与广播。
- 近场社工价值：为评审委员会补齐除互联网下载外的**近场通信（Bluetooth/AirDrop）诱导接收授权**历史基线，与现代 AirDrop 社工投递形成代际呼应。

## 4. 完整诱导与攻击链还原

通过蓝牙 OBEX 推送伪装文件诱导邻近 Mac 用户点击接收并打开 -> 落地驻留 `launchd` -> 调用蓝牙发现接口持续扫描周边设备实施近场蠕虫扩散。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Bluetooth-Proximity-Propagation`, `macOS-Launchd-Persistence`
- **诱导心理机制**：`bluetooth-file-transfer-accept-lure`, `fake-image-archive-disguise`
- **对抗逃逸特征**：`java-bluetooth-rfcomm-stack`, `launchd-persistence`, `cross-device-obex-push`
- **分层落地判定**：`SG` 识别非常规工具调用底层蓝牙 `RFCOMM/OBEX` 批量推送与 `LaunchAgents` 写入组合；`HSDR` 对通过蓝牙/AirDrop 落地且携带隔离标记的未知可执行载荷施加严格拦截；`3B-Agent` 结合近场接收来源与后台自动扩散行为阻断。
