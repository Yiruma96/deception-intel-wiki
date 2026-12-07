---
title: "APT 2021-04 拉美 Machete（首次入库组织）军政密电编号诱饵 02-RAD-2572.doc（AutoOpen + WScript.Shell 实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "Machete-LATAM-MilitaryDoc"
sha256: 813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b
first_seen: "2021-04-16"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\813c8b8b43be5a92\\813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.doc"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案.md"
attack_surface: ["Windows-OLE2-Macro", "Military-Radiogram-Lure"]
coercion_mechanisms: ["latam-military-radiogram-lure"]
evasion_techniques: ["autoopen-wshshell-macro"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2021-04 拉美 Machete（首次入库组织）军政密电编号诱饵 02-RAD-2572.doc（AutoOpen + WScript.Shell 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b` |
| **归档 SHA-256（MalwareBazaar）** | `813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b` |
| **原始文件名 / 类型** | `02-RAD-2572.doc` / `doc`（`594,944` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `Machete-LATAM-MilitaryDoc` |
| **首次捕获日期 / 情报标签** | `2021-04-16` / `apt, APT_C_43, doc, Machete` |
| **本地解包实样路径** | [813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/813c8b8b43be5a92/813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.doc) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\813c8b8b43be5a92\813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.doc`) |
| **本地原始加密归档路径** | [813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.zip`) |
| **挂载父页面** | [[[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案]] |

## 2. 实样深度逆向摘要

2021-04-16 捕获的 **全库首例专注渗透委内瑞拉、哥伦比亚、厄瓜多尔等拉美军队与情报机构的西语 APT 组织 `Machete`（APT-C-43）真实实样——`02-RAD-2572.doc`**（594 KB OLE2 文档，`RAD` 为拉美军队无线电密电/公文收发号缩写！）。文档底层流实测命中 `VBE7.DLL`、`AutoOpen`、`Auto_Open` 与 `WScript.Shell`/`WshShell`，诱导拉美军政人员启用宏后部署 Python 编写的 `Machete` 间谍套件持续窃取 GIS 军事地图、涉密公文与账号凭据。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`doc` / `594,944` 字节
- **文件头魔数**：`0xd0cf11e0`
- 典型拉美军用密电编号 `02-RAD-2572.doc`（594,944 字节），OLE2 静态检出 `AutoOpen`、`Auto_Open`、`WScript[.]Shell` 与 `VBE7.DLL`。

## 4. 真实诱导与攻击链还原

冒充拉美军方内部公文发送 `02-RAD-2572.doc` -> 军政人员启用宏 -> 经 `WScript.Shell` 落地并持久化 `Machete` Python 间谍套件定时外传机密文件。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 解析 OLE2 文档命中 `AutoOpen` + `WScript.Shell` 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 派生 `wscript`/`cmd`/`python` 落地持久化。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：未见渲染态 UI 密码框或诱导输入，`cvv` 仅为文档文本命中而非密码控件（has_pwd_input=false）。
- **落盘二进制精确校验**：`SHA-256 = 813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/813c8b8b43be5a92/813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.doc)

**实证复核摘要**：OLE2 文档经字节核验含 AutoOpen 与 WScript[.]Shell 明文串，支持 Machete 宏投递判定；VBA 正文未从 GT 完整提取，分析深度限于元数据与行为边界。

**本地磁盘实测证据锚点**：
- OLE2 文档（`d0cf11e0…` 魔数，594,944 字节）明文串检出 `AutoOpen` 与 `WScript[.]Shell`，符合 VBA 宏自动执行并外联载荷的投递链。
- SHA-256 与 MD 一致；GT 未见外链 URL，`ui_pwd_hits` 中的 `cvv` 为文本命中而非密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- VBA 正文与拉美军政诱饵文本未在 GT 中直接提取，宏行为仅由 AutoOpen/WScript[.]Shell 明文串佐证
- MD 声明 SG/page-tagger 可解，但 GT 无渲染文本证据
<!-- CLAUDE_AUDIT_END -->
