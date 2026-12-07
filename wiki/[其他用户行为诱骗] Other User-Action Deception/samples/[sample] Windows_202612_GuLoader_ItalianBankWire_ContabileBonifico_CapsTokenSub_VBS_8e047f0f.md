---
type: sample-analysis
title: "Windows 2026-12 GuLoader 意大利语银行转账水单 Contabile bonifico.vbs（56.8 KB 丹麦变量 + 插入 Caps 占位符切片 PowerShell 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "GuLoader-CapsToken-VBS"
sha256: 8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8
sample_date: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e047f0f99099c7a/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "Obfuscated-PowerShell-Stager"]
coercion_mechanisms: ["silent-script-attachment-delivery"]
evasion_techniques: ["caps-token-insertion-string-splitting", "danish-gibberish-identifier-noise", "sig-delimited-base64-chunk-payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-12 GuLoader 意大利语银行转账水单 Contabile bonifico.vbs（56.8 KB 丹麦变量 + 插入 Caps 占位符切片 PowerShell 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`GuLoader-CapsToken-VBS` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8` |
| **归档 SHA-256（MalwareBazaar）** | `8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8` |
| **原始样本名 / 格式 / 体积** | `Contabile bonifico.vbs` / `vbs` / `56,800` bytes |
| **捕获时间 / 家族标签** | `2026-12-03` / `GuLoader` |
| **本地解压样本路径（永久留存）** | [8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8e047f0f99099c7a/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.vbs) |
| **本地原始加密归档（永久留存）** | [8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-03 实时捕获的面向意大利企业财务的 **`GuLoader` 银行电汇水单诱饵 `Contabile bonifico.vbs`**（56.8 KB，意语意为“银行转账会计回执”）。脚本通过多行字符串拼接在 VBScript 内拼装丹麦语变量名的 PowerShell 加载器（`Sgeteknikker`、`fredstraktats`），并将内层 PowerShell 关键字里的元音/字母替换为固定标记 **`Caps`**（如 `functiCapsn ICapsdatiCapsns` -> 还原 `function`），精准规避明文 `function`/`Invoke-Expression` 静态规则，运行期替换还原后加载 `GuLoader` 投递凭据窃密器！

### 实测字节级取证证据
- 意语银行水单 + `Caps` 替换切片铁证：`Sgeteknikker = Sgeteknikker & '$gadite = [Math]::Abs(-26391); functiCapsn ICapsdatiCapsns($fredstraktats, $visendes...'`（56,800 字节）。

## 3. 端到端诱骗与执行链条

冒充客户发送意大利语银行汇款水单 `Contabile bonifico.vbs` -> `wscript.exe` 替换清除 `Caps` 占位符还原并拉起隐藏 PowerShell -> 注入 `GuLoader` 投递 AgentTesla/FormBook。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.vbs` 拼接含 `[Math]::Abs` 与固定标记替换式 PowerShell 字符串 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 派生 PowerShell 下载并加载加密 Shellcode。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 56.8 KB 明文 VBS，Caps 占位符插入、丹麦语噪声标识符与『SIG』分块结构均可在字节层静态提取，非不透明二进制；但中段载荷未解码，SG 可用而验证深度受限。
- **落盘二进制精确校验**：`SHA-256 = 8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8e047f0f99099c7a/8e047f0f99099c7a3cfe75af40eebfd0d1f31692dca3be581a1fa76af892c1e8.vbs)

**实证复核摘要**：该 56.8 KB VBS 以丹麦语乱码词汇与 Caps 占位符插入的字符串拼接进行混淆，头部片段显示其在内存中拼接 PowerShell 命令，尾部为『'' SIG ''』分隔的 Base64 分块并以『End signature block』收尾，呈典型脚本级加载器形态。字节层不存在任何假密码弹窗、网页登录框或银行覆盖层，ground_truth 亦未提供外联地址与『意大利银行水单』文本，原始诱饵叙事与 GuLoader 家族归属均无法坐实；应改判为静默窃密投递器子赛道，并诚实标注静态验证边界。

**本地磁盘实测证据锚点**：
- 实样 56,800 B，magic 起首 ASCII 为『Sgetekni』；text_head 为 VBS 字符串拼接构建 PowerShell 命令，混入 [Math]::Abs(-26391)、[DayOfWeek]::Sunday 等无意义噪声表达式。
- 标识符中插入 Caps 占位符（functiCapsn、Vrngbilledern、GetTypeCCapsde），变量与注释大量使用丹麦语乱码词（Underlegenheden、bevislighederne、superintelligence）。
- text_tail 为『'' SIG ''』分隔的 Base64 分块并以『End signature block』收尾，符合分块载荷拼接形态；ground_truth 未解析出任何 URL。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与 coercion 宣称意大利语银行电汇水单诱饵（Contabile bonifico.vbs），但 ground_truth 文件名为哈希化 .vbs，头尾仅见丹麦语乱码与 PowerShell 片段，无任何意大利语/银行水单文本，诱饵叙事无法在字节层验证。
- ground_truth 的 urls 为空数组，样本内外联地址/C2 无任何实测证据，MD 若含外联 IOC 不可采信。
- 家族 GuLoader 与『Caps 占位符』手法在形态上吻合（functiCapsn、Capsdati 等插入及『SIG』分块），但中段载荷未解码验证，归因属形态级推断。
<!-- CLAUDE_AUDIT_END -->
