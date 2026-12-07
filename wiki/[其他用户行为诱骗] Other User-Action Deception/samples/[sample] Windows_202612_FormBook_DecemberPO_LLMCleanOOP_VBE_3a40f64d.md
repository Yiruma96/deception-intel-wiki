---
title: "Windows 2026-12 FormBook 采购单 .vbe（首次覆盖 .vbe 格式 + LLM 风格面向对象 New Runner 零混淆拉取实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "FormBook-LLM-VBE"
sha256: 3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3a40f64dad99a7bd\\3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.vbe"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-VBE-Downloader", "PowerShell-Payload-Retrieval"]
coercion_mechanisms: ["december-purchase-order-lure"]
evasion_techniques: ["vbe-extension-with-plaintext-vbs", "bootstrap-vendor-path-c2-camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 4,177 字节明文 VBScript 含显式硬编码下载 URL 与 `Scripting[.]FileSystemObject` 对象调用链，代码全量可读、非加密二进制，静态层完全适用。
- **落盘二进制精确校验**：`SHA-256 = 3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3a40f64dad99a7bd/3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.vbe)

**实证复核摘要**：该样本为 4,177 字节的 .vbe，实为明文 VBScript 下载器，采用 `Class Runner` 面向对象结构与 `Scripting[.]FileSystemObject`/HTTP 调用链，明文 C2 为 `hxxps://kizavum[.]shop/scss/bootstrap/vendor/loader[.]ps1`，并以 bootstrap 供应商静态资源路径伪装。样本无密码框、无网页登录表单、无覆盖层，`has_pwd_input` 为 false，应从「密码框诱导」改判为静默窃密投递子赛道。FormBook 家族归属与凭据窃取行为在当前字节中不可见，仅可确认为下载器阶段，须诚实标注为元数据加行为边界。

**本地磁盘实测证据锚点**：
- 本地实样存在：`3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.vbe`，4,177 字节，magic 为 `Option E`，扩展名 .vbe 但内容为明文 VBScript（`Option Explicit` 开头）。
- text_head 明文硬编码下载地址 `hxxps://kizavum[.]shop/scss/bootstrap/vendor/loader[.]ps1` 与工作目录 `C:\Temp\`，`urls` 数组仅含该 1 条。
- 代码以 `Class Runner` 的 `Execute` 方法配合 `Scripting[.]FileSystemObject` 与 HTTP 对象拉取载荷，`has_pwd_input` 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 家族标注 FormBook，但 4,177 字节全量可见代码仅为通用下载器阶段（拉取 `loader[.]ps1`），未见任何 FormBook 特征串，家族归属不可由实测字节证实。
- MD attack_surface 标注浏览器/邮件凭据窃取，但样本字节仅完成 HTTP 拉取与落地，窃密行为断言超出本阶段证据。
- 目录分类「密码框诱导」与 `has_pwd_input` 为 false（无假密码弹窗、无登录表单、无覆盖层）相矛盾，实为静默投递。
<!-- CLAUDE_AUDIT_END -->
