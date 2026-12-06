---
title: "Windows 2025-06 QuasarRAT 采购单宏文档 PO061225.docm（VBA 直拉 GitHub Raw microsoft.zip 并调 wscript 实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "QuasarRAT-GitHub-Docm"
sha256: "c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f"
first_seen: "2025-06-14"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c2b78e277970e160\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip"
parent_page: "[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察.md"
attack_surface: ["Windows-Office-VBA-Macro", "Windows-WScript-VBS-Dropper"]
coercion_mechanisms: ["purchase-order-enable-macro-b2b-pretext"]
evasion_techniques: ["github-raw-white-domain-hosting", "shell-application-zip-extraction", "microsoft-vbs-brand-naming"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2025-06 QuasarRAT 采购单宏文档 PO061225.docm（VBA 直拉 GitHub Raw microsoft.zip 并调 wscript 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f` |
| **归档 SHA-256（MalwareBazaar）** | `c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f` |
| **原始文件名 / 类型** | `PO061225.docm` / `docm`（`22,423` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `QuasarRAT-GitHub-Docm` |
| **首次捕获日期 / 情报标签** | `2025-06-14` / `docm, QuasarRAT` |
| **本地解包实样路径** | [c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c2b78e277970e160/c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c2b78e277970e160\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm`) |
| **本地原始加密归档路径** | [c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip`) |
| **挂载父页面** | [[[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察]] |

## 2. 实样深度逆向摘要

2025-06-14 捕获的 22.4 KB B2B 采购订单武器化 Word 宏文档 **`PO061225.docm`**（`QuasarRAT`）。提取其 `vbaProject.bin` 可见清晰白域投毒链：宏代码直接从 **GitHub Raw（`hxxps://raw[.]githubusercontent[.]com/kevin536376/documnets/refs/heads/main/microsoft[.]zip`）** 下载伪装系统补丁压缩包，借 `Shell.Application` 解压后明文注释 `Execute the microsoft.vbs file after extraction` 并调用 **`wscript.exe "...\microsoft.vbs"`** 植入开源远控 `QuasarRAT`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`docm` / `22,423` 字节
- GitHub 白域直链 + 规范英文注释 VBA：`hxxps://raw[.]githubusercontent[.]com/kevin536376/documnets/refs/heads/main/microsoft[.]zip` + `Shell.Application` + `wscript.exe ...\microsoft.vbs`。

## 4. 真实诱导与攻击链还原

向企业采购部投递 `PO061225.docm` -> 诱导点击“启用宏” -> VBA 从 GitHub 拉取 `microsoft.zip` 解压运行 `microsoft.vbs` -> 落地并持久化 `QuasarRAT` 远控窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 解析 `.docm` VBA 静态命中 `raw.githubusercontent.com` + `Shell.Application` + `wscript.exe`；`HSDR` 阻断 `WINWORD.EXE` 派生 `wscript.exe` 执行临时目录 `.vbs`。
