---
title: "Windows 2026-12 FormBook 采购单 .vbe（首次覆盖 .vbe 格式 + LLM 风格面向对象 New Runner 零混淆拉取实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "FormBook-LLM-VBE"
sha256: "3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3a40f64dad99a7bd\3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.vbe"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSH-VBE-Downloader", "Windows-Browser-Mail-Credential-Theft"]
coercion_mechanisms: ["december-purchase-order-po2026-b2b-pretext"]
evasion_techniques: ["vbe-extension-plain-vbs-clean-oop-code", "bootstrap-vendor-path-c2-camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 FormBook 采购单 .vbe（首次覆盖 .vbe 格式 + LLM 风格面向对象 New Runner 零混淆拉取实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e` |
| **归档 SHA-256（MalwareBazaar）** | `3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e` |
| **原始文件名 / 类型** | `PODESEMBERPO-2026X1203001DanPO-2026X1203002.vbe` / `vbe`（`4,177` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `FormBook-LLM-VBE` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `Formbook, vbe` |
| **本地解包实样路径** | [3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.vbe](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3a40f64dad99a7bd/3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.vbe) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3a40f64dad99a7bd\3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.vbe`) |
| **本地原始加密归档路径** | [3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 **全库首例 `.vbe`（VBScript Encoded 扩展名）诱骗实样**——`PODESEMBERPO-2026X1203001DanPO-2026X1203002.vbe`（4,177 字节，`FormBook`）。极具对抗巧思的是，样本虽用 `.vbe` 扩展名规避只拦截 `.vbs` 的旧策略，内容却采用 **LLM 风格极度整洁的面向对象 VBScript 类封装**（`Option Explicit`、`Dim objRunner: Set objRunner = New Runner`、`Class Runner`），并将恶意 PowerShell 载荷伪装在仿前端静态资源路径 **`hxxps://kizavum[.]shop/scss/bootstrap/vendor/loader[.]ps1`** 下拉取至 `C:\Temp\` 执行！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbe` / `4,177` 字节
- **文件头魔数**：`0x4f707469`
- **提取网络指标（已去活）**：`hxxps://kizavum[.]shop/scss/bootstrap/vendor/loader[.]ps1`
- 零乱码 OOP 类封装 + 仿 Bootstrap 前端目录路径：`g_sUrl = "hxxps://kizavum[.]shop/scss/bootstrap/vendor/loader[.]ps1"`、`New Runner`、`Private Sub Emit`。

## 4. 真实诱导与攻击链还原

以 2026 年 12 月印尼/国际采购单 `.vbe` 附件避开 `.vbs` 黑名单 -> 借规范类结构躲避高熵脚本检测 -> 拉取 `loader.ps1` 内存部署 `FormBook` 盗取浏览器与邮箱凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 将 `.vbe`/`.jse` 与 `.vbs`/`.js` 统一纳入 WSH 语义解析，命中外部远程 `.ps1` 拉取至 `C:\Temp\` 直接判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 下载执行脚本。
