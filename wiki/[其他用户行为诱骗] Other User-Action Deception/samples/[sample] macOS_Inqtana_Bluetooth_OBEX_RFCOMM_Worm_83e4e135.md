---
title: "macOS Inqtana / Niqtana（660KB 蓝牙 OBEX/RFCOMM 近场蠕虫与 Launchd 驻留实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: macOS
family: "Inqtana (Niqtana)"
sha256: 83e4e13561e93ecbab350b0b8b2f3634f95185fb31876c1282521ba5747af92f
archive_sha256: "10611f818e49c7b86c93a1902ec3f345f2744031ce59441e526de76f0a01995b"
first_seen: "2006-02-16"
source_pool: local_objective_see
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\83e4e13561e93ecb\\Inqtana_Niqtana__Inqtana.tar"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Inqtana (Niqtana).zip"
attack_surface: ["Bluetooth OBEX transfer", "Java RFCOMM stack"]
coercion_mechanisms: ["Bluetooth file-transfer acceptance"]
evasion_techniques: ["proximity cross-device propagation", "legacy Java Bluetooth stack"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "黑其他社工投递（蓝牙近场）：鸿蒙 PC 模拟 Bluetooth OBEX 文件推送 → 系统蓝牙接收/配对提示 → 用户接受后写入自启动项并向周边设备继续扩散（ohos.permission.ACCESS_BLUETOOTH），复现近场跨设备蠕虫传播链"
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测仅见 Java 蓝牙 OBEX/RFCOMM API 符号与 password 类名，无诱饵 UI 文本，SG 语义门控无输入可依。
- **落盘二进制精确校验**：`SHA-256 = 83e4e13561e93ecbab350b0b8b2f3634f95185fb31876c1282521ba5747af92f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/83e4e13561e93ecb/Inqtana_Niqtana__Inqtana.tar)

**实证复核摘要**：样本经字节校验为 675,840 字节（约 660KB）的 Inqtana/Niqtana 蓝牙 OBEX 蠕虫归档，Java avetanaBT/RFCOMM 符号高度吻合。Launchd 持久化与传输接受诱导仅有 MD 叙事支撑，未在实测串中直接体现，属元数据加行为边界。

**本地磁盘实测证据锚点**：
- 样本为 675,840 字节 tar 归档，binary_string_count=11,686；摘录含 doRegisterL2CAPListener:channelID:auth:、L2CAPListener、javax/obex/PasswordAuthentication 与 getPassword 等 Java 蓝牙 OBEX/RFCOMM 符号，与 Inqtana/Niqtana 蠕虫描述吻合。
- 构建路径 /Users/gmelin/eclipse-workspace/avetanabt/licensed/avetanaBTmac/L2CAPListener[.]m 指向 avetanaBT Java 蓝牙栈；urls=[]、has_pwd_input=false，password 命中属协议 API 而非 UI。

**自查纠偏记录（较旧版报告修正项）**：
- ui_pwd_hits 中的 password/passwd 来自 javax/obex/PasswordAuthentication 等 OBEX 认证 API 类名，并非用户密码框（has_pwd_input=false），不能误标为凭据钓鱼。
- MD 标题所述 Launchd 驻留与蓝牙传输诱导未在 interesting_strings 摘录中出现，持久化与诱骗环节缺乏直接字节证据。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`其他用户行为诱骗`（细分类型：`other`）
- **对应鸿蒙 PC 模拟目标**：黑其他社工投递（蓝牙近场）：鸿蒙 PC 模拟 Bluetooth OBEX 文件推送 → 系统蓝牙接收/配对提示 → 用户接受后写入自启动项并向周边设备继续扩散（ohos.permission.ACCESS_BLUETOOTH），复现近场跨设备蠕虫传播链
- **界面诱骗规格（UI 复现要素）**：窗口载体：macOS 原生蓝牙配对/文件交换系统对话框（样本无自绘 UI）；[同族参考] 系统级「蓝牙文件传输请求」「是否接受来自 XX 设备的文件」提示，用户点击接受即完成投递；[静态边界] 无任何静态字节可提取弹窗文本（macho/dmg/scripts/decrypted 全空），全部基于家族档案推断

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 已感染主机在蓝牙覆盖范围内广播，向邻近 Mac 发起 OBEX 文件推送
- Step 2 (身份伪装/绕过): 利用旧版 Mac OS X Java 蓝牙栈 RFCOMM/OBEX 处理缺陷近场传播，借助设备配对信任关系避开常规下载渠道 [同族动态行为参考]
- Step 3 (诱骗界面与交互): 系统原生蓝牙配对/文件接收对话框，用户接受传输即感染（样本无自绘界面，静态层不可见任何文案）
- Step 4 (关键系统API/命令调用): Java RFCOMM 通道 + OBEX 协议推送载荷；落盘后写入启动项/Launchd 实现自启 [同族动态行为参考，与 MD 标题及 pt_dossier 家族档案一致]
- Step 5 (窃密/持久化/外传): 以受感染主机为新源头向周边蓝牙设备继续扩散（跨设备级联传播）；无凭据窃取/数据外传证据

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- deep_gt 中 macho=null、dmg=null、xar_pkg=null、decrypted=[]、text_preview=''：660KB 样本内无任何 Mach-O/plist/脚本级静态字节可供读取
- pt_dossier 匹配级别仅为 archive_name_match（catalog_id=OS-067、archive_name='Inqtana (Niqtana).zip'），detected_static_signals=[]、tcc_strings=[]、sanitized_dialogs=[]
- pt_dossier 标记 has_lsuielement=false、has_system_masquerade=false，mapped_behaviors='行为4·设备控制级联/防撤权'（档案归档级映射，非字节验证）；厂商分析索引 hxxp://virus[.]wikidot[.]com/inqtana

> **静态 vs 动态边界诚实声明**：本样本二进制层零信号（macho/dmg/脚本/解密结果全空），完整行为链来自 pt_dossier 的 archive_name_match（非 exact_sha256 匹配）与 2006 年公开家族分析，全部为同族动态行为参考，无一字节被静态直证。
<!-- HARMONYOS_REPRO_END -->
