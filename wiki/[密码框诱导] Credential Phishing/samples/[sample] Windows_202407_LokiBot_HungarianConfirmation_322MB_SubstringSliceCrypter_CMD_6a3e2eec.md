---
type: sample-analysis
title: "Windows 2024-07 LokiBot（首次入库经典窃密家族）匈牙利语确认单 3.22 MB megerosites.cmd（64 字符映射表 + 全文 %_:~i,1% 逐字符切片重构实样）"
track: "密码框诱导"
platform: "Windows"
family: "LokiBot-SubstringCrypter-CMD"
sha256: "6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc"
sample_date: "2024-07-25"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6a3e2eecb7f7f464/6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc.cmd"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc.zip"
parent_page: "[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马.md"
attack_surface: ["Windows-CMD-Batch-Crypter", "Windows-Credential-Stealer"]
coercion_mechanisms: ["hungarian-payment-confirmation-megerosites-lure"]
evasion_techniques: ["322mb-batch-substring-index-reconstruction", "zero-plaintext-keyword-cmd-crypter"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2024-07 LokiBot（首次入库经典窃密家族）匈牙利语确认单 3.22 MB megerosites.cmd（64 字符映射表 + 全文 %_:~i,1% 逐字符切片重构实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`LokiBot-SubstringCrypter-CMD` | 关联事件页：[[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc` |
| **归档 SHA-256（MalwareBazaar）** | `6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc` |
| **原始样本名 / 格式 / 体积** | `megerosites.cmd` / `cmd` / `3,220,162` bytes |
| **捕获时间 / 家族标签** | `2024-07-25` / `Loki` |
| **本地解压样本路径（永久留存）** | [6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc.cmd](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6a3e2eecb7f7f464/6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc.cmd) |
| **本地原始加密归档（永久留存）** | [6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐老牌高产凭据窃密木马谱系的 **全库首例 `LokiBot` 实样——匈牙利语付款确认单 `megerosites.cmd`**（3.22 MB，匈牙利语 *megerősítés* 意为“确认/回执”）。脚本完全消除任何明文 PowerShell/URL 关键词，仅在首行定义 64 字符映射表 `set "_=SNXfle@awg2GkFdHAunU63OB51t8IzTbYhZcsprQ9jmDRK7iqP4JVyvCWx 0LMoE"`，随后用长达 3.22 MB 的 **`%_:~6,1%%_:~36,1%...`** 逐字节下标切片语法在 `cmd.exe` 运行期拼接还原整个加密加载器与内嵌 `LokiBot` 载荷，窃取 100+ 款浏览器、邮件客户端与 FTP/SSH 软件凭据！

### 实测字节级取证证据
- 64 字符映射表 + 3.22 MB 下标切片重构铁证：`COMCOM&@cls&@set '_=SNXfle@awg2GkFdHAunU63OB51t8IzTbYhZcsprQ9jmDRK7iqP4JVyvCWx 0LMoE'` 后接全篇 `%_:~6,1%%_:~36,1%...`（3,220,162 字节）。

## 3. 端到端诱骗与执行链条

以匈牙利语确认回执 `megerosites.cmd` 诱导双击 -> `cmd.exe` 按下标逐字符还原脚本并在内存中解码执行 `LokiBot` -> 全量收割终端存储凭据回传 C2。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.cmd`/`.bat` 出现单变量映射表 + 超高密度 `%<var>:~<n>,1%` 下标切片直接模拟展开并 100% 静态判黑；`HSDR` 阻断 `cmd.exe` 注入系统进程读取浏览器与邮箱凭据库。
