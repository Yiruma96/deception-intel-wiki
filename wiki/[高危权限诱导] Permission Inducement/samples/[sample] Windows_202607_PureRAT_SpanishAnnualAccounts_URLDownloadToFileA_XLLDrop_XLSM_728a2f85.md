---
type: sample-analysis
title: "Windows 2026-07 PureRAT 西班牙语年度财报宏表格 CuentasAnuales.xlsm（原生 Win32 URLDownloadToFileA 跨 32/64 位拉取 .bin 并落盘为 .xll 加载项实样）"
track: "高危权限诱导"
platform: "Windows"
family: "PureRAT-URLDownloadXLL-XLSM"
sha256: "728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7"
sample_date: "2026-07-30"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/728a2f85c9ff8bbb/728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.xlsm"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-Excel-OOXML-Macro", "Windows-Excel-XLL-AddIn"]
coercion_mechanisms: ["spanish-corporate-annual-accounts-macro-enable-lure"]
evasion_techniques: ["urlmon-urldownloadtofilea-direct-api-bypass", "xlsm-macro-to-xll-addin-chaining"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
