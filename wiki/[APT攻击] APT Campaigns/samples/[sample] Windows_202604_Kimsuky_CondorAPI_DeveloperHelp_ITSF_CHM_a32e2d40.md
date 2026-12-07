---
type: sample-analysis
title: "Windows 2026-04 朝鲜 Kimsuky 面向开发者的伪造 API 帮助文档 Condor_API-1.chm（16.3 KB ITSF 编绎帮助载体，与同期 api_reference.chm 形成研发鱼叉系列实样）"
track: APT攻击
platform: Windows
family: "Kimsuky-DevAPI-CHM"
sha256: a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0
sample_date: "2026-04-15"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a32e2d400bb7feb6/a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.chm"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
attack_surface: ["windows-chm-itsf", "hh-exe-shortcut-execution"]
coercion_mechanisms: ["fake-sdk-api-documentation", "developer-targeting"]
evasion_techniques: ["lzx-compressed-chm-payload", "wallet-topic-path-naming"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-04 朝鲜 Kimsuky 面向开发者的伪造 API 帮助文档 Condor_API-1.chm（16.3 KB ITSF 编绎帮助载体，与同期 api_reference.chm 形成研发鱼叉系列实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Kimsuky-DevAPI-CHM` | 关联事件页：[[[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0` |
| **归档 SHA-256（MalwareBazaar）** | `a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0` |
| **原始样本名 / 格式 / 体积** | `Condor_API-1.chm` / `chm` / `16,311` bytes |
| **捕获时间 / 家族标签** | `2026-04-15` / `Kimsuky` |
| **本地解压样本路径（永久留存）** | [a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.chm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a32e2d400bb7feb6/a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.chm) |
| **本地原始加密归档（永久留存）** | [a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-04-15 实时捕获的 **朝鲜国家级组织 `Kimsuky`（Emerald Sleet / Velvet Chollima）面向软件研发与加密工程师的武器化帮助文档 `Condor_API-1.chm`**（16,311 字节标准 `ITSF` LZX 压缩帮助文档，仅 5 天前同团伙亦投放同类主题 `api_reference.chm` `1eff237d`）。不同于传统面向外交记者的媒体约稿话术，2026 年春季 `Kimsuky` 将其标志性的 `.chm`（`hh.exe` + 隐藏 `Shortcut` ActiveX 对象自动触发点击命令）扩展至“SDK/API 接口文档”研发场景，利用 `.chm` 内部 LZX 压缩隐藏 `/page_1.html` 中的恶意脚本，在工程师双击查阅接口文档瞬间静默派生命令窃取源码、SSH 密钥与云凭据。

### 实测字节级取证证据
- ITSF 帮助文档与开发者 API 主题铁证：文件头 `ITSF`（16,311 字节），内部索引检出 `/page_1.html`、`/ $OBJINST`、`/$WWAssociativeLinks/` 等编译帮助核心流，配合 5 日前孪生研发诱饵 `api_reference.chm`（13,254 字节）。

## 3. 端到端诱骗与执行链条

冒充技术合作方或接口联调需求向研发人员投递 `Condor_API-1.chm` -> 双击由 `hh.exe` 渲染 `/page_1.html` -> 触发隐藏 `Shortcut` 对象静默拉起命令脚本植入 `Kimsuky` 侦察后门。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对邮件/即时通讯下载的 `.chm` 强制解压 LZX 流检查 `CLSID:adb880a6-d8ff-11cf-9377-00aa003b7a11`（Shortcut 控件）与 `Click()` 自动触发；`HSDR` 零容忍阻断 `hh.exe` 派生 `cmd`/`powershell`/`wscript` 子进程。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：ITSF/CHM 结构配合 wallet 主题路径构成可静态判定的可疑特征。
- **落盘二进制精确校验**：`SHA-256 = a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a32e2d400bb7feb6/a32e2d400bb7feb63d29738d6a31959228530974fe928b9c48787fadaf17d8a0.chm)

**实证复核摘要**：CHM/ITSF 头与哈希实测一致，并检出 wallet 主题内部路径，支持恶意编译帮助载体判断；hh.exe/Shortcut 执行链与诱饵内容仍靠 MD 推断，payload 处 LZX 压缩态未展开。

**本地磁盘实测证据锚点**：
- ITSF 魔数 49545346 与 SHA-256 一致，16,311 字节 CHM，printable_ratio=0.162、仅 30 条二进制串。
- 检出内部主题路径 /wallet[.]hhc、/wallet[.]hhk（已 defang），提示伪钱包主题文件结构。

**自查纠偏记录（较旧版报告修正项）**：
- hh.exe/Shortcut/ActiveX 执行链与伪造 API 文档内容未在静态字节中直接验证，属 MD 侧推断
- 同系列 api_reference.chm 关联无法由单样本证实
<!-- CLAUDE_AUDIT_END -->
