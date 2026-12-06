---
title: "俄 SVR APT29（Midnight Blizzard）外交品酒会 WINELOADER 二阶段 wine.hta（211KB WineEvent 内嵌邀请图实样）"
type: sample_analysis
track: "APT攻击"
platform: "Windows"
family: "APT29 (Midnight Blizzard / WINELOADER)"
sha256: "1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc"
first_seen: "2024-03-02"
source_pool: "live_malwarebazaar"
parent_event: "[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1c7593078f69f642\1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.hta"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.zip"
attack_surface: ["Windows-HTA-JScript-Dropper", "APT-Diplomatic-SpearPhishing"]
coercion_mechanisms: ["embedded-png-wine-tasting-invitation-decoy"]
evasion_techniques: ["ie11-hta-wineevent-wrapper", "hex-array-obfuscated-jscript", "211kb-embedded-base64-png-decoy"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# 俄 SVR APT29（Midnight Blizzard）外交品酒会 WINELOADER 二阶段 wine.hta（211KB WineEvent 内嵌邀请图实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc` |
| **原始交付文件名 / 归档** | `wine.hta` |
| **归属家族 / 赛道** | `APT29 (Midnight Blizzard / WINELOADER)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-03-02`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `211,547` 字节 |
| **本地落盘路径（永久留存）** | [1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1c7593078f69f642/1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.hta) |
| **本地归档路径** | [1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1c7593078f69f642b3442dc558cddff4347334ed7c96cd096367afd08dca67bc.zip) |
| **父级事件档案** | [[[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载]] |

## 2. 核心发现摘要

与 `wine.pdf` 同日（2024-03-02）捕获的 **`APT29` `WINELOADER`** 二阶段真实 HTA 载荷 **`wine.hta`**（211.5 KB，`<HTA:APPLICATION ID="WineEvent" APPLICATIONNAME="Data">`）。样本在 HTML 主体内内嵌高分辨率 Base64 PNG 邀请函徽章图片（使目标打开后看到精致的品酒会正式邀请页，彻底打消怀疑），同时在头部借 `_0x486a61`/`_0x12e9` 重度混淆 JScript 实例化 `ActiveXObject` 与 `XMLHTTP` 静默释放并触发 `WINELOADER` 白加黑 DLL 侧载后门。

## 3. 逆向与静态结构实证

- 高保真内嵌 PNG 外交视觉掩护：211 KB 体积绝大部分为内嵌 `data:image/png;base64,...` 正式邀请函配图与排布（`width: 142px; float: right`），窗口打开即展示完整品酒活动详情。
- 头部重度混淆加载器：`<meta http-equiv="X-UA-Compatible" content="IE=11">` 强迫启用 IE11 JScript 引擎并借 `_0x486a61` 查表混淆调用 `ActiveXObject`、`XMLHTTP` 完成静默落盘与侧载。

## 4. 完整诱导与攻击链还原

由 `wine.pdf` 引流下载并解压 `wine.hta` -> 外交官双击后 `mshta.exe` 渲染精致图文品酒会邀请函 -> 头部混淆脚本静默释放合法白程序与恶意 `WINELOADER` DLL 完成驻留与加密 C2 通信。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-HTA-JScript-Dropper`, `APT-Diplomatic-SpearPhishing`
- **诱导心理机制**：`embedded-png-wine-tasting-invitation-decoy`
- **对抗逃逸特征**：`ie11-hta-wineevent-wrapper`, `hex-array-obfuscated-jscript`, `211kb-embedded-base64-png-decoy`
- **分层落地判定**：`SG` 针对 `.hta` 同时含 `IE=11` 兼容头 + `_0x` 混淆数组 + `ActiveXObject`/`XMLHTTP` + 大体量 Base64 图片伪装文档直接零误报判黑；`HSDR` 阻断 `mshta.exe` 写出 DLL/EXE 并启动侧载宿主；`page-tagger` 与 `3B-Agent` 识别外交文档伪装 HTA。
