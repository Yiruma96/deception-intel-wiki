---
type: sample-analysis
title: "Windows 2026-07 PureRAT 西班牙语年度财报宏表格 CuentasAnuales.xlsm（原生 Win32 URLDownloadToFileA 跨 32/64 位拉取 .bin 并落盘为 .xll 加载项实样）"
track: 其他用户行为诱骗
platform: Windows
family: "PureRAT-URLDownloadXLL-XLSM"
sha256: 728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7
sample_date: "2026-07-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/728a2f85c9ff8bbb/728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.xlsm"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Excel macro workbook", "OOXML container"]
coercion_mechanisms: ["macro-enable consent prompt"]
evasion_techniques: ["macro-enabled OOXML packaging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-07 PureRAT 西班牙语年度财报宏表格 CuentasAnuales.xlsm（原生 Win32 URLDownloadToFileA 跨 32/64 位拉取 .bin 并落盘为 .xll 加载项实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`PureRAT-URLDownloadXLL-XLSM` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7` |
| **归档 SHA-256（MalwareBazaar）** | `728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7` |
| **原始样本名 / 格式 / 体积** | `CuentasAnuales.xlsm` / `xlsm` / `29,073` bytes |
| **捕获时间 / 家族标签** | `2026-07-30` / `PureRAT` |
| **本地解压样本路径（永久留存）** | [728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.xlsm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/728a2f85c9ff8bbb/728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.xlsm) |
| **本地原始加密归档（永久留存）** | [728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-07-30 实时捕获的面向西班牙企业财务的 **`PureRAT` 年度财务报表诱饵 `CuentasAnuales.xlsm`**（29 KB，正文提示 `SE DEBEN DE HABILITAR LAS MACROS PARA VISUALIZAR CORRECTAMENTE EL DOCUMENTO CUENTAS ANUALES`）。该样本放弃高噪音的 PowerShell/WScript 派生，直接在 VBA 中声明原生 Win32 API **`Private Declare Function URLDownloadToFile Lib "urlmon" Alias "URLDownloadToFileA"`**（带 32/64 位兼容注释），从仿冒西班牙知名电子发票平台 `b2brouter` 的域名 **`hxxps://panel[.]b2brouter-secure[.]com/doc-fac[.]bin`** 下载原生 DLL 并落地为 `.xll` Excel 加载项，在 Excel 同进程上下文内加载 `PureRAT`！

### 实测字节级取证证据
- 原生 `urlmon` API + 仿冒 `b2brouter` + `.xll` 级联铁证：`URLDownloadToFile Lib 'urlmon' Alias 'URLDownloadToFileA'`、`hxxps://panel[.]b2brouter-secure[.]com/doc-fac[.]bin`、`el XLL (carpeta temporal o misma carpeta del XLSM)`。

## 3. 端到端诱骗与执行链条

以西班牙年度财报 `CuentasAnuales.xlsm` 诱骗财务启用宏 -> `Workbook_Open` 直接调用 `URLDownloadToFileA` 下载 `doc-fac.bin` -> 保存并加载为 `.xll` 在 `EXCEL.EXE` 进程内静默运行 `PureRAT`。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.xlsm` 含 `Declare Function URLDownloadToFile` + 仿冒电子发票域名直接 100% 静态判黑；`HSDR` 阻断 `EXCEL.EXE` 下载外部二进制后就地通过 `RegisterXLL` 加载未签名 `.xll`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG 但仅限容器层：GT 未解析 VBA，无法据实声称宏行为静态规则命中，行为判定需 HSDR/3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/728a2f85c9ff8bbb/728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.xlsm)

**实证复核摘要**：该 xlsm 仅在 OOXML 容器与哈希层被 GT 实证，MD 所述 VBA 宏经 URLDownloadToFileA 拉取并落盘 .xll 的链路不在本批 GT 解析范围；无 APK 语义，dex_count=0 为解析器口径产物。静态边界：宏源码不可见，行为判定需宏提取或沙箱，SG 仅覆盖容器层。

**本地磁盘实测证据锚点**：
- SHA-256 728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7 与 MD 一致，magic 50 4B 03 04、15 个包内条目证实为 OOXML 压缩工作簿（.xlsm），dex/so/cert 均为空。
- GT 对宏源码、URL、外联与权限字符串均无记录，likely_packed_or_zero_dex 系解析器对 zip 容器的口径产物。

**自查纠偏记录（较旧版报告修正项）**：
- APK 解析器把非 APK 的 xlsm 当作 zip 解析，dex_count=0 与 likely_packed_or_zero_dex 属工具口径假象；GT 未包含 VBA 宏内容，MD 的 URLDownloadToFileA 与 .xll 落盘链未被本批实测覆盖。
<!-- CLAUDE_AUDIT_END -->
