---
title: "Windows 2025-01 1.41 MB 反弹 Shell 宏文档（AutoOpen+Document_Open 双触发 + 反引号混淆写入 Startup/DnsSystem.exe 实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "ReverseShell-Docm-Startup"
sha256: "221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292"
first_seen: "2025-01-23"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\221292a9f77f1a16\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip"
parent_page: "[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察.md"
attack_surface: ["Windows-Office-VBA-Macro", "Windows-StartupFolder-Persistence"]
coercion_mechanisms: ["office-document-enable-macro-execution"]
evasion_techniques: ["141mb-embedded-binary-docm-padding", "powershell-backtick-filename-obfuscation", "fake-dnssystem-startup-masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2025-01 1.41 MB 反弹 Shell 宏文档（AutoOpen+Document_Open 双触发 + 反引号混淆写入 Startup/DnsSystem.exe 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292` |
| **归档 SHA-256（MalwareBazaar）** | `221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292` |
| **原始文件名 / 类型** | `221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm` / `docm`（`1,415,758` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `ReverseShell-Docm-Startup` |
| **首次捕获日期 / 情报标签** | `2025-01-23` / `docm, ReverseShell` |
| **本地解包实样路径** | [221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/221292a9f77f1a16/221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\221292a9f77f1a16\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm`) |
| **本地原始加密归档路径** | [221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip`) |
| **挂载父页面** | [[[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察]] |

## 2. 实样深度逆向摘要

2025-01-23 捕获的 1.41 MB 离线带载荷武器化 Word 宏文档（`ReverseShell`，`221292a9`）。其 `vbaProject.bin` 同时挂载 **`AutoOpen`** 与 **`Document_Open`** 双入口，并利用 PowerShell 反引号混淆（**`DnsSyste`m.exe`**）将内置反弹 Shell 二进制直接写入 **`\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\DnsSystem.exe`**，借合法系统 DNS 命名伪装实现开机自动持久化控制。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`docm` / `1,415,758` 字节
- 双触发宏 + Startup 持久化铁证：`AutoOpen`/`Document_Open` + `\Start Menu\Programs\Startup\DnsSystem[.]exe` + 反引号扰动 `DnsSyste`m[.]exe`。

## 4. 真实诱导与攻击链还原

诱导打开 1.41 MB `.docm` 并启用宏 -> VBA 静默释放伪系统可执行文件 `DnsSystem.exe` 至当前用户启动目录 -> 下次登录或即刻建立远程反向 Shell 控制终端。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.docm` 宏内含 `Start Menu\Programs\Startup` 与 `.exe` 释放路径 100% 静态标黑；`HSDR` 对 `WINWORD.EXE` 直接向 `Startup` 目录写可执行文件零容忍拦截。
