---
type: sample-analysis
title: "Windows 2026-02 朝鲜 APT37（ScarCruft）ROKRAT 韩国 Hangul .hwp v5 复合文档实样（伪标 .xls，内嵌 BIN0002–0004.OLE + DefaultJScript 实样）"
track: "APT攻击"
platform: "Windows"
family: "APT37-ROKRAT-HWP-OLE"
sha256: "5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07"
sample_date: "2026-02-26"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5c2f0ca1465c486d/5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07.xls"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07.zip"
parent_page: "[APT] ScarCruft（APT37）RokRAT朝鲜语时政LNK与合法云盘C2诱骗.md"
attack_surface: ["Windows-Hangul-HWP-OLE-Exploit", "APT-Korean-Ecosystem-Targeting"]
coercion_mechanisms: ["korean-government-hancom-hwp-document-lure"]
evasion_techniques: ["hancom-hwp-v5-ole2-format-niche-evasion", "embedded-bin-ole-and-defaultjscript-streams"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-02 朝鲜 APT37（ScarCruft）ROKRAT 韩国 Hangul .hwp v5 复合文档实样（伪标 .xls，内嵌 BIN0002–0004.OLE + DefaultJScript 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`APT37-ROKRAT-HWP-OLE` | 关联事件页：[[[APT] ScarCruft（APT37）RokRAT朝鲜语时政LNK与合法云盘C2诱骗]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07` |
| **归档 SHA-256（MalwareBazaar）** | `5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07` |
| **原始样本名 / 格式 / 体积** | `f13a4834e3e1613857b84a1203e2e182.xls` / `xls` / `797,696` bytes |
| **捕获时间 / 家族标签** | `2026-02-26` / `ROKRAT` |
| **本地解压样本路径（永久留存）** | [5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07.xls](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5c2f0ca1465c486d/5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07.xls) |
| **本地原始加密归档（永久留存）** | [5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5c2f0ca1465c486d53c4e64fe11f234da2dd26bb2767e36a72d122729d8e2f07.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-02-26 实时捕获的 **朝鲜国家背景组织 `APT37`（ScarCruft / RedEyes）主力远控 `ROKRAT` 韩国本土办公格式实样**（797 KB，样本库虽误标 `.xls`，字节级 OLE2 流结构实测确认为标准 **Hancom Hangul `.hwp` v5 复合文档**，含 `HWP Document File` 签名、`FileHeader`、`HwpSummaryInformation`、`DocInfo`、`BodyText/Section0`、`PrvImage`/`PrvText`）。文档在 `BinData` 中连续嵌入 **`BIN0002.OLE`、`BIN0003.OLE`、`BIN0004.OLE`** 三个原生 OLE 对象，并携带 `Scripts/JScriptVersion` 与 `DefaultJScript` 脚本流——系 APT37 长期定向攻击韩国政界、智库、记者与脱北者群体以释放 `ROKRAT`（并借助合法云盘 C2 回传）的经典标配武器载体，填补全库东亚区域小众办公格式 `.hwp` 的空白！

### 实测字节级取证证据
- Hancom HWP v5 OLE2 流结构铁证：`HWP Document File` 签名命中，检出 `FileHeader`、`HwpSummaryInformation`、`BIN0001.png`、`BIN0002.OLE`、`BIN0003.OLE`、`BIN0004.OLE`、`Scripts/DefaultJScript`（797,696 字节）。

## 3. 端到端诱骗与执行链条

以韩语时政/涉朝评论 `.hwp` 附件定向投递韩国目标 -> Hancom Office 打开触发内嵌 `BIN0002–0004.OLE` 对象或关联漏洞/点击诱骗 -> 释放并内存加载 `ROKRAT` 后门连接云盘 C2 窃密。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 不能仅依赖文件扩展名判断格式，须按 OLE2 流结构识别 `HWP Document File` + `BinData/BIN*.OLE` + `DefaultJScript` 组合并告警；`HSDR` 阻断 `Hwp.exe` 异常派生 `cmd`/`powershell` 或外部进程。
