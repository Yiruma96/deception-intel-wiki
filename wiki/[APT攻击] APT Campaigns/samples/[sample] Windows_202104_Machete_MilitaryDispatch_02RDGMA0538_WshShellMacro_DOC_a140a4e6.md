---
type: sample-analysis
title: "Windows 2021-04 拉美军政间谍组织 Machete（APT-C-43）军事电文诱饵 02-RDGMA-0538.doc（611 KB OLE2 Word 宏调用 WScript.Shell 定向渗透拉美军方实样）"
track: "APT攻击"
platform: "Windows"
family: "Machete-MilitaryMacro-DOC"
sha256: "a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13"
sample_date: "2021-04-16"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a140a4e60c699dcf/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip"
parent_page: "[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案.md"
attack_surface: ["Windows-OLE2-Word-Macro", "APT-Military-Intelligence-Espionage"]
coercion_mechanisms: ["venezuelan-latam-military-radiogram-dispatch-lure"]
evasion_techniques: ["legacy-ole2-doc-vba-wshshell-exec", "authentic-military-serial-naming-convention"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2021-04 拉美军政间谍组织 Machete（APT-C-43）军事电文诱饵 02-RDGMA-0538.doc（611 KB OLE2 Word 宏调用 WScript.Shell 定向渗透拉美军方实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Machete-MilitaryMacro-DOC` | 关联事件页：[[[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13` |
| **归档 SHA-256（MalwareBazaar）** | `a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13` |
| **原始样本名 / 格式 / 体积** | `02-RDGMA-0538.doc` / `doc` / `610,816` bytes |
| **捕获时间 / 家族标签** | `2021-04-16` / `Machete-MilitaryMacro-DOC` |
| **本地解压样本路径（永久留存）** | [a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a140a4e60c699dcf/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.doc) |
| **本地原始加密归档（永久留存）** | [a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐拉美西班牙语国家级间谍组织 **`Machete`（APT-C-43 / El Machete）** 军事电报系列实证的 **`02-RDGMA-0538.doc`**（611 KB 传统 OLE2 Word 文档，与第 48 波 `02-RAD-2572.doc` 同属 `02-R*-<4位编号>.doc` 军用无线电报文命名体系）。逆向提取 OLE2 宏流清晰检出 `Set WshShell = CreateObject("WScript.Shell")` 执行链，利用目标军政人员每日签收标准编号军事公文的工作习惯，诱骗点击“启用宏”后静默植入 Python/PyInstaller 间谍套件持续窃取机密军用文档与 GPS 定位。

### 实测字节级取证证据
- 军事电文编号 + OLE2 宏执行铁证：文件名 `02-RDGMA-0538.doc`（610,816 字节 `D0CF11E0`），OLE2 内部直接检出 `WScript[.]Shell`、`Set WshShell`。

## 3. 端到端诱骗与执行链条

以标准编号军事无线电电文 `02-RDGMA-0538.doc` 投递拉美军政目标 -> 诱点启用宏触发 `WshShell` 落地并运行 `Machete` 间谍模块 -> 定时打包敏感文档与剪贴板回传。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 扫描 OLE2 `.doc` 命中 `WScript.Shell` 宏调用即静态阻断；`HSDR` 禁止 `WINWORD.EXE` 派生 `cmd`/`wscript`/`python` 子进程。
