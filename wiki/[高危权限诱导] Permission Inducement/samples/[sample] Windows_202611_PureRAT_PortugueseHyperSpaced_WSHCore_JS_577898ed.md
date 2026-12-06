---
title: "Windows 2026-11 PureRAT 葡语超间距 WSH 混淆模块 meerda507312.js（UTF-16LE 字符插空 + 伪分布式内核头实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "PureRAT-Portuguese-WSH-JS"
sha256: "577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03"
first_seen: "2026-11-10"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\577898ede66159f9\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-WSH-JScript-RAT-Loader"]
coercion_mechanisms: ["archive-attached-script-execution"]
evasion_techniques: ["utf16le-hyper-spaced-character-obfuscation", "portuguese-distributed-wsh-core-banner"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 PureRAT 葡语超间距 WSH 混淆模块 meerda507312.js（UTF-16LE 字符插空 + 伪分布式内核头实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03` |
| **归档 SHA-256（MalwareBazaar）** | `577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03` |
| **原始文件名 / 类型** | `meerda507312.js` / `js`（`712,626` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `PureRAT-Portuguese-WSH-JS` |
| **首次捕获日期 / 情报标签** | `2026-11-10` / `js, PureRAT` |
| **本地解包实样路径** | [577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/577898ede66159f9/577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\577898ede66159f9\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js`) |
| **本地原始加密归档路径** | [577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-11-10 实时捕获的巴西/葡语黑产圈 **`PureRAT`（PureHVNC 家族）** JScript 加载器 `meerda507312.js`。样本采用 UTF-16LE 宽字符编码，并在顶部用葡萄牙语高调宣称 **`MODULO DE PROCESSAMENTO DISTRIBUIDO E HIPER-ESPACADO (WSH / CORE) Versao: 9.2.1-H`**（“超间距分布式处理模块 WSH 内核 v9.2.1-H”），借宽字符与超额空白符拉大脚本结构间距规避固定窗口字节特征，释放具备隐蔽桌面的 `PureRAT`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `712,626` 字节
- 葡语定制 WSH 混淆框架版本指纹：明文暴露 `MODULO DE PROCESSAMENTO DISTRIBUIDO E HIPER-ESPACADO (WSH / CORE) Versao: 9.2.1-H`，说明为面向拉美/巴西团伙持续迭代至 9.2.1 的专用免杀框架。

## 4. 真实诱导与攻击链还原

经拉美钓鱼邮件或假文档归档诱导双击 `meerda507312.js` -> `wscript.exe` 解析 UTF-16LE 超间距脚本 -> 内存加载 `PureRAT` 实现远程桌面接管与凭据盗取。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 归一化 UTF-16 编码并压缩冗余空白后提取真实 WSH 执行流静态判黑；`HSDR` 阻断 `wscript.exe` 注入远程线程与落地远控体。
