---
title: "Android 2025-02 AhMyth / L3MON 仿进程管理 Process Manager（17 权限零无障碍 + 通知跳转 + 明文 C2 实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "AhMyth (L3MON)"
sha256: "0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a"
first_seen: "2025-02-21"
source_pool: "live_malwarebazaar"
parent_event: "[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0c258de0590aefc9\0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.zip"
attack_surface: ["Android-Notification-Listener", "Android-OpenSource-RAT-Abuse"]
coercion_mechanisms: ["fake-system-process-manager-lure"]
evasion_techniques: ["zero-manifest-a11y-declaration", "custom-highport-22222-c2", "l3mon-opensource-rat-rebrand"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Android 2025-02 AhMyth / L3MON 仿进程管理 Process Manager（17 权限零无障碍 + 通知跳转 + 明文 C2 实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a` |
| **原始交付文件名 / 归档** | `build.apk` |
| **归属家族 / 赛道** | `AhMyth (L3MON)` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2025-02-21`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `271,472` 字节 |
| **本地落盘路径（永久留存）** | [0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0c258de0590aefc9/0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.apk) |
| **本地归档路径** | [0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0c258de0590aefc9b66be08a33015581373e19fe9887355c57d9fef59153906a.zip) |
| **父级事件档案** | [[[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案]] |

## 2. 核心发现摘要

2025-02-21 捕获的开源移动监控套件 **`L3MON`**（`AhMyth` 衍生分支）实样 `Process Manager`（保留原始开源包名 `com.etechd.l3mon`，17 权限，`targetSdk=24`，`a11y=0, notif=1`）。静态分析直接提取其明文非标高端口 C2 端点 **`hxxp://zoonux[.]nontonlah[.]site:22222?model=`**（东南亚印尼语系域名 `nontonlah`）及 `notif_listener_jump` 原语，呈现零门槛开源监控木马在 2025 年仍广泛活跃于定向骚扰与灰产窃密的现状。

## 3. 逆向与静态结构实证

- 开源远控包名与明文 C2 铁证：`pkg=com.etechd.l3mon` 直连 `hxxp://zoonux[.]nontonlah[.]site:22222?model=`（按设备型号上报上线），未做任何包名伪装或 C2 加密。
- 系统工具伪装 + 通知监听跳转：桌面伪装 `Process Manager`，通过 `notif_listener_jump` 引导开启通知访问以持续窃取短信、通讯录、定位与第三方聊天通知。

## 4. 完整诱导与攻击链还原

以手机清理/进程优化工具诱导侧载 `Process Manager` -> 借优化后台通知为名引导打开系统通知监听权限 -> 通过 Socket.IO 长连接 `zoonux[.]nontonlah[.]site:22222` 持续监控受害者通知、录音与定位。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Android-Notification-Listener`, `Android-OpenSource-RAT-Abuse`
- **诱导心理机制**：`fake-system-process-manager-lure`
- **对抗逃逸特征**：`zero-manifest-a11y-declaration`, `custom-highport-22222-c2`, `l3mon-opensource-rat-rebrand`
- **分层落地判定**：`SG` 针对 `com.etechd.l3mon` 等开源 RAT 默认包名及高端口 `?model=` 上线心跳直接秒级阻断；`HSDR` 拦截未签名系统优化应用读取全部第三方通知并直连动态 DNS 高端口；`3B-Agent` 兜底识别。
