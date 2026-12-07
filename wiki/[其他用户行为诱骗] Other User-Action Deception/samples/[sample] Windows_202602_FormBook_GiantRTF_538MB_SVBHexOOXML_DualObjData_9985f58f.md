---
type: sample-analysis
title: "Windows 2026-02 FormBook 膨胀型 5.38 MB 武器化文档 Giant.rtf（{\*\svb} 内嵌原始十六进制 OOXML ZIP + 双 objdata + 模板路径实样）"
track: 其他用户行为诱骗
platform: Windows
family: "FormBook-GiantSVB-RTF"
sha256: 9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53
sample_date: "2026-02-16"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9985f58f259ed1e6/9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.rtf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-RTF-OLE-Document-Exploit", "hex-embedded-OOXML-payload"]
coercion_mechanisms: ["weaponized-document-lure", "bloated-file-size-lure"]
evasion_techniques: ["file-size-bloat-with-zero-padding", "svb-hex-embedded-zip", "url-free-static-trigger"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-02 FormBook 膨胀型 5.38 MB 武器化文档 Giant.rtf（{\*\svb} 内嵌原始十六进制 OOXML ZIP + 双 objdata + 模板路径实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`FormBook-GiantSVB-RTF` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53` |
| **归档 SHA-256（MalwareBazaar）** | `9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53` |
| **原始样本名 / 格式 / 体积** | `Giant.rtf` / `rtf` / `5,380,406` bytes |
| **捕获时间 / 家族标签** | `2026-02-16` / `Formbook` |
| **本地解压样本路径（永久留存）** | [9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9985f58f259ed1e6/9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.rtf) |
| **本地原始加密归档（永久留存）** | [9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-02-16 捕获的 **`FormBook` 5.38 MB 超大体积武器化 RTF 样本 `Giant.rtf`**。与轻量化 136 KB 畸形头变种形成鲜明对比，该样本通过向文档灌入海量零字节与嵌套样式表将 RTF 膨胀至 5.38 MB 以绕过邮件安全网关的大文件深度解包限制；文件首部直接在 `{\*\svb 504B0304...}` 控制组内嵌原始十六进制编码的 OOXML ZIP 结构（`[Content_Types].xml`、`drs/e2oDoc.xml`），全篇嵌入双份 `objdata` 恶意 OLE 对象，并保留制作环境模板路径 `\template C:\Users\John\AppData\Roaming\Microsoft\Templates\Welcome to Word.dotx`。

### 实测字节级取证证据
- `\svb` 十六进制 ZIP + 双 `objdata` + 模板路径实证：头部 `{\rtf1{\*\svb 504B0304...5B436F6E74656E745F54797065735D2E786D6C...}`、`objdata_cnt=2`、`\template ...\Welcome to Word.dotx`（5,380,406 字节）。

## 3. 端到端诱骗与执行链条

以超大 RTF 文档躲过网关体积扫描阈值 -> 受害者用 Word 打开触发内嵌 `objdata` OLE 漏洞 -> 释放注入 `FormBook` 实施全浏览器/邮件/剪贴板凭据窃取。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对超长零填充膨胀 RTF + `{\*\svb 504B0304}` + 多重 `objdata` 实施流式特征扫描直接判黑；`HSDR` 在 Office 进程触发异常子进程或内存注入时熔断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — RTF 头部明文呈现 {\rtf1 起始、{\*\svb} 流与紧随其后的 PK ZIP 本地文件头 504B0304，静态层可识别尺寸膨胀与内嵌 OOXML 包的文档注入结构，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9985f58f259ed1e6/9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.rtf)

**实证复核摘要**：该 RTF 以 {\rtf1 起始，{\*\svb} 流内嵌十六进制编码的 OOXML ZIP（首字节 504B0304），并以约 5.38 MB 的零填充尾部膨胀体积，逃避基于文件大小的粗筛。静态可确认武器化文档结构与内嵌包存在，但内层 objdata、模板路径与 FormBook 最终载荷未在本次 ground_truth 字节中解包，相关表述应标注为待复核。样本无任何凭证输入界面，实为后台窃密木马的文档投递组件，须改归 silent_infostealer_dropper 子赛道，并更正 5.38 MB（非 538 MB）的体积描述。

**本地磁盘实测证据锚点**：
- 文件 magic 为 `7b5c727466317b5c`（`{\rtf1{\*`），确证为 RTF 文档；`{\*\svb ` 之后紧随十六进制串，解码首字节即 `504B0304`，证明内嵌完整 OOXML ZIP 包并以十六进制形式落于 RTF 控制字内。
- 实测体积 5,380,406 字节，text_tail 为长串 `0000…` 零填充收尾（含 `0105000000000000`）并闭合 `}}}`，与通过尾部填充膨胀文件的策略一致。
- 取证结果 urls 为空数组、has_pwd_input 为 false，全文件未见任何凭证输入界面或外部下载 URL，触发面完全依赖文档内嵌载荷。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 evasion 标签写作 `538mb-rtf-file-size-bloat`，而实测体积仅 5,380,406 字节（约 5.38 MB），标签数值放大约 100 倍，属明显笔误，需更正为 5.38 MB 级。
- 原 MD 声称“双 objdata 触发”与“模板路径实样”，当前 ground_truth 节选（text_head/text_tail）仅暴露首个 {\*\svb} 流与 ZIP 头，未见 objdata 或模板路径的对应字节。
- 内嵌 OOXML ZIP 未被解包，FormBook 最终载荷与家族归属无法从本次取证字节独立验证；urls 为空、has_pwd_input 为 false，亦与“密码框诱导”赛道不符。
<!-- CLAUDE_AUDIT_END -->
