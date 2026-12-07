---
title: "APT 2026-06 朝鲜 Kimsuky 组织审稿诱饵 Review.chm（15.6 KB 精简 ITSF 帮助文件定向钓鱼实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "Kimsuky-CHM-Spearphish"
sha256: 0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4
first_seen: "2026-06-22"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0efbd18c77479b45\\0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.chm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
attack_surface: ["chm_execution", "wallet_lure"]
coercion_mechanisms: ["manuscript_review_request"]
evasion_techniques: ["lzx_compressed_container", "hh_exe_abuse"]
solvable_layers: ["3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# APT 2026-06 朝鲜 Kimsuky 组织审稿诱饵 Review.chm（15.6 KB 精简 ITSF 帮助文件定向钓鱼实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4` |
| **归档 SHA-256（MalwareBazaar）** | `0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4` |
| **原始文件名 / 类型** | `Review.chm` / `chm`（`15,686` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `Kimsuky-CHM-Spearphish` |
| **首次捕获日期 / 情报标签** | `2026-06-22` / `apt, chm, DPRK, Kimsuky` |
| **本地解包实样路径** | [0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.chm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0efbd18c77479b45/0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.chm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0efbd18c77479b45\0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.chm`) |
| **本地原始加密归档路径** | [0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.zip`) |
| **挂载父页面** | [[[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密]] |

## 2. 实样深度逆向摘要

2026-06-22 实时捕获的朝鲜 **`Kimsuky`（Emerald Sleet / Velvet Chollima）** 组织学术审稿主题武器化编译帮助文件 **`Review.chm`**（15,686 字节，`ITSF` 魔数头，内含 `/page_1.html`）。相较南亚 `Bitter` 动辄数百 KB 的文档型 CHM，朝鲜 `Kimsuky` 的 `Review.chm` 极其短小精悍（仅 15.6 KB），沿袭该组织针对智库学者、记者与政策研究员发送“稿件评审意见”压缩包的经典剧本，诱导目标双击由系统 `hh.exe` 解析 `/page_1.html` 触发静默指令拉取二阶段间谍脚本。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`chm` / `15,686` 字节
- **文件头魔数**：`0x49545346`
- 朝鲜 Kimsuky 标志性轻量级审稿 CHM：`15,686` 字节 `ITSF` 文件内嵌 `/page_1.html`，精准印证该组织 2026 年仍持续复用 CHM 绕过 Office 宏默认禁用的传统战术。

## 4. 真实诱导与攻击链还原

冒充智库/学术期刊编辑发送“论文审稿意见 `Review.chm`” -> 学者双击经 `hh.exe` 打开 `/page_1.html` -> 隐藏 ActiveX `Shortcut` 静默调用 PowerShell/VBS 建立持久化并窃取研究稿件与邮箱凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对外来轻量级 `.chm` 解压检查 `/page_1.html` 嵌入式执行对象；`HSDR` 对 `hh.exe` 产生任意脚本/命令行子进程实施零容忍拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — CHM 正文经 LZX 压缩，实测 printable_ratio=0.162 且仅见 `wallet[.]hhc`/`wallet[.]hhk` 文件名，无明文行为串，禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0efbd18c77479b45/0efbd18c77479b458078521c18bdad84852b71250122a17cb8105c10d3df38d4.chm)

**实证复核摘要**：15.6 KB ITSF CHM，因 LZX 压缩仅容器元数据与两个 hhc/hhk 条目名可核，实际载荷与 Shortcut 触发链无法静态确认，检测判定需解压或运行期行为验证。

**本地磁盘实测证据锚点**：
- magic `4954534603000000` 为 ITSF 头，确认 15,686 B 样本为 CHM 编译帮助文件容器。
- 可读字符串仅有 `/wallet[.]hhc`、`/wallet[.]hhk` 两个内部条目名，正文段不可读。

**自查纠偏记录（较旧版报告修正项）**：
- MD 自述 solvable_layers 含 SG，但实测仅 37 条字符串且无任何行为明文，SG 无静态依据
- urls 字段为空，未提取到任何载荷或回连地址
- Shortcut/窃密行为无法由字节层确证，只能依赖运行期观察
<!-- CLAUDE_AUDIT_END -->
