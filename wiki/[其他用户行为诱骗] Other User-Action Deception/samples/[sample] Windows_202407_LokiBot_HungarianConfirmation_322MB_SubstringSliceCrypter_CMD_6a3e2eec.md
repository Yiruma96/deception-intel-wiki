---
type: sample-analysis
title: "Windows 2024-07 LokiBot（首次入库经典窃密家族）匈牙利语确认单 3.22 MB megerosites.cmd（64 字符映射表 + 全文 %_:~i,1% 逐字符切片重构实样）"
track: 其他用户行为诱骗
platform: Windows
family: "LokiBot-SubstringCrypter-CMD"
sha256: 6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc
sample_date: "2024-07-25"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6a3e2eecb7f7f464/6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc.cmd"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["batch substring crypter", "script-only delivery"]
coercion_mechanisms: ["payment-confirmation-lure (byte-unverified)"]
evasion_techniques: ["substring-index crypter", "zero plaintext keywords", "PADDING pseudo-CRL filler"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 全文为 %_:~i,1% 下标切片重构，urls 为空、has_pwd_input=false，静态文本层没有任何明文关键字或 URL 可供判据，SG 不可用。
- **落盘二进制精确校验**：`SHA-256 = 6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6a3e2eecb7f7f464/6a3e2eecb7f7f464c57a7159570d2d55c6893839be852af898089550265f5dfc.cmd)

**实证复核摘要**：3,220,162 B 的 CMD 以『COMCOM』+UTF-16 BOM 开头，text_head 直接呈现 64 字符表与 %_:~i,1% 下标切片逐字符重构，零明文关键字、urls 为空、has_pwd_input=false。text_tail 的 Base64 解码后为『PADDINGXXPADDING…』的 ASCII 十六进制填充，并以伪 `-----END X509 CRL-----` 尾注收束，说明 3.22 MB 体积主要由显式填充构成而非可读载荷。LokiBot 家族、匈牙利语确认单诱饵及映射表内容均无法在 ground_truth 明文层复核，属诚实的不透明脚本层；静态关键字门控失效，仅行为侧可覆盖，应作静默投递器重分类。

**本地磁盘实测证据锚点**：
- 实样 3,220,162 B，魔数 434f4d434f4dfffe（『COMCOM』+UTF-16 BOM）；text_head 呈现 `%_:~i,1%` 下标切片逐字符重构语句，零明文关键字。
- ground_truth urls 为空且 has_pwd_input=false，无任何密码框或外联 URL 的字节证据。
- text_tail 的 Base64 解码为十六进制串 50414444494e47…（即 ASCII 『PADDINGXXPADDING…』循环），并以伪 `-----END X509 CRL-----` 收尾，属显式填充与格式伪装，而非真实证书。

**自查纠偏记录（较旧版报告修正项）**：
- 原始文件名 megerosites.cmd 与匈牙利语付款确认单主题在 ground_truth 中不可复核：磁盘取证仅见哈希名，text_head/text_tail 均为混淆或填充内容。
- LokiBot 家族归属与『全库首例』结论无任何字节证据，urls 为空、无家族特征串，仅为 MD 单方陈述。
- MD 将 SG 列为可解层，但实测为零明文关键字、空 URL 列表，静态文本门控在证据上不成立。
- MD 未说明尾部 Base64 实为『PADDING』填充并配伪造 X509 CRL 尾注，该结构对体积稀释与格式伪装的意义被遗漏。
<!-- CLAUDE_AUDIT_END -->
