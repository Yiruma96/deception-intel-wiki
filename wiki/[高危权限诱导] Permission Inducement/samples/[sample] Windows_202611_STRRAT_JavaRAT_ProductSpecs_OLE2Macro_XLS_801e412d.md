---
title: "Windows 2026-11 STRRAT（首次入库 Java 远控）产品规格书 Product_specifications.xls（OLE2 ThisWorkbook + wscript.shell 实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "STRRAT-OLE2-XLS"
sha256: "801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642"
first_seen: "2026-11-18"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\801e412d7dfefef9\801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.xls"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.zip"
parent_page: "[APT] Tortoiseshell虚构美国退伍军人招聘门户与猎头身份诱导下载求职应用及带宏表格植入后门案.md"
attack_surface: ["Windows-Excel-OLE2-Macro", "CrossPlatform-Java-RAT-Delivery"]
coercion_mechanisms: ["b2b-product-specifications-spreadsheet-pretext"]
evasion_techniques: ["legacy-ole2-xls-binary-format", "wscript-shell-jar-payload-launch"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 STRRAT（首次入库 Java 远控）产品规格书 Product_specifications.xls（OLE2 ThisWorkbook + wscript.shell 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642` |
| **归档 SHA-256（MalwareBazaar）** | `801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642` |
| **原始文件名 / 类型** | `Product_specifications.xls` / `xls`（`121,856` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `STRRAT-OLE2-XLS` |
| **首次捕获日期 / 情报标签** | `2026-11-18` / `STRRAT, xls` |
| **本地解包实样路径** | [801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.xls](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/801e412d7dfefef9/801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.xls) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\801e412d7dfefef9\801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.xls`) |
| **本地原始加密归档路径** | [801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.zip`) |
| **挂载父页面** | [[[APT] Tortoiseshell虚构美国退伍军人招聘门户与猎头身份诱导下载求职应用及带宏表格植入后门案]] |

## 2. 实样深度逆向摘要

2026-11-18 实时捕获的 **全库首例知名 Java 远控 `STRRAT`（以伪装勒索后缀 `.crimson` 恐吓受害者却暗中主攻凭据窃密与键盘记录著称）** 武器化 Excel 实样 **`Product_specifications.xls`**（121 KB，传统 OLE2 二进制格式 `D0CF11E0`）。文档含 2026-11-05 创建时间戳及 `ThisWorkbook` + `wscript.shell` 宏执行链，诱导商务/采购人员启用宏后静默拉取并运行 `.jar` 远控体。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`xls` / `121,856` 字节
- **文件头魔数**：`0xd0cf11e0`
- **提取网络指标（已去活）**：`hxxp://purl[.]org/dc/elements/1[.]1/`
- 传统 OLE2 `.xls` 宏实证：静态流提取 `ThisWorkbook`、`wscript[.]shell` 及 `2026-11-05T15:28:51` XMP 元数据。

## 4. 真实诱导与攻击链还原

发送产品规格书 `Product_specifications.xls` 诱骗启用宏 -> 经 `wscript.shell` 下载运行 Java 远控 `STRRAT` -> 窃取浏览器/Outlook 密码并建立远程控制。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 扫描 OLE2 `.xls` 命中 `ThisWorkbook` + `wscript.shell`；`HSDR` 阻断 `EXCEL.EXE` 派生 `wscript.exe` 或 `javaw.exe` 加载外部 `.jar`。
