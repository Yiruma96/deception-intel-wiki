---
title: "[sample] APT_UkraineCHM_2026Oct_LoanContractHelpFile_9a47db5e（2026-10-12 乌克兰定向武器化编译帮助文档Zayava-pro-vyznachennya-obsyagu.chm：442KB ITSF容器伪装借款合同范本诱骗双击）"
category: APT攻击
platform: Windows
family: Ukraine-CHM-SpearPhish
sha256: 9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543
archive_sha256: 21bab8bcb652fe23c129fbb72a6ac3e9917bd42bf674ffeca112d5271f48bf0e
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9a47db5e7fed418d\\9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.chm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_chm_itsf_container", "spearphish_attachment_vector"]
coercion_mechanisms: ["apt_spearphish_attachment_lure"]
evasion_techniques: ["itsf_lzx_compressed_container", "compiled_help_gateway_blindspot"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] UAC-0050假冒乌克兰政务与财务催缴邮件诱导运行Remcos木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] UAC-0050假冒乌克兰政务与财务催缴邮件诱导运行Remcos木马.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_UkraineCHM_2026Oct_LoanContractHelpFile_9a47db5e（2026-10-12 乌克兰定向武器化编译帮助文档Zayava-pro-vyznachennya-obsyagu.chm：442KB ITSF容器伪装借款合同范本诱骗双击）

> **一句话画像**：**2026-10-12** 捕获的乌克兰语定向编译 HTML 帮助文档实样 **`Zayava-pro-vyznachennya-obsyagu.chm`**（“关于确定范围的声明”，441.7 KB 标准 `ITSF` 压缩容器）：内部嵌入乌克兰语法律诱饵页 **`/zrazok-dogovoru-pozyky.html`**（“借款合同范本”），借助 Windows 原生帮助阅读器 `hh.exe` 在打开正常合同页面的同时利用 LZX 压缩封装隐匿脚本或 ActiveX/Shortcut 触发链，规避无法深度解压 `ITSF/LZX` 流的传统邮件网关。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/CHM` / `Ukraine-CHM-SpearPhish` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Zayava-pro-vyznachennya-obsyagu.chm` / `2026-10-12` / `441,664` 字节 |
| 文件形态 / 静态特征命中 | `chm` / `itsf_lzx_compressed` |
| 本地解包实体路径 | [9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.chm](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a47db5e7fed418d/9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.chm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a47db5e7fed418d\9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.chm`) |
| 本地加密归档包（密码 `infected`） | [9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.zip`) |
| 挂载主事件档案 | [[[APT] UAC-0050假冒乌克兰政务与财务催缴邮件诱导运行Remcos木马]] |

## 2. 实际攻击手法与静态逆向实证

- **本库首份 2026 真实落盘 `.chm` (`ITSF`) 实样**：补齐了 Windows 端除 `.lnk`/`.url`/`.hta`/`.wsf`/`.vbs`/`.bat`/`.ps1` 之外的第八种非 PE 社会工程交付载体，并实证 `ITSF` 内部 LZX 压缩流导致纯明文正则难以直接看到隐藏命令（`hits=[]`，仅目录头暴露 `/zrazok-dogovoru-pozyky.html`），有力支撑 `SG` 内置 `ITSF/LZX` 解包器 + `HSDR` 监控 `hh.exe` 异常派生子进程的架构设计。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_chm_compiled_html_help_execution, legal_contract_spear_phish_lure`
  - 诱导/胁迫机制：`ukrainian_official_application_and_loan_agreement_lure`
  - 规避与对抗特征：`itsf_compressed_chm_container_441kb, decoy_html_zrazok_dogovoru_pozyky_display`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在静态解析管线中对外部邮件/下载的 `.chm`（`ITSF`）强制解压 LZX 流审计 `hhctrl.ocx` / `ShortCut` / 内嵌脚本，并重点标记“政务申请书/借款合同却采用软件帮助文件 `.chm` 封装”的极端格式错配。
  - **HSDR（高敏行为识别）**：严格拦截 `hh.exe`（Windows 帮助查看器）派生 `cmd.exe`/`powershell.exe`/`mshta.exe` 或发起外网请求（零误报硬规则）。
  - **3B-Agent**：针对假借政务申报表/法律合同诱导打开 `.chm` 的钓鱼附件给出高危提示。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 仅给出 ITSF 容器头部（magic/体积/SHA-256），未提供任何解包条目或明文内容，静态可见面不足以支撑 SG 静态层结论，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a47db5e7fed418d/9a47db5e7fed418dd1b391ef03c60ec7c990eb1f0777ff72bcd653697a016543.chm)

**实证复核摘要**：本地实样经字节核验为 441,664 字节的标准 ITSF(CHM) 编译帮助文档容器，哈希与落盘路径一致，但 ground_truth 只覆盖容器头部层面。原报告中的诱饵页文件名、hh.exe 触发链与 ActiveX/Shortcut 路径均未在字节层得到任何条目或字符串支撑，属于无法验证的推断。在未完成 CHM/LZX 解包前，该样本只能做容器级画像，其诱骗与执行机制应标注为待动态验证。

**本地磁盘实测证据锚点**：
- 本地实样确为 441,664 字节的 CHM 容器，文件头魔数 `49 54 53 46`（ITSF）与 SHA-256 `9a47db5e…6543` 均与落盘记录一致。
- ground_truth 未记录任何内部文件条目、URL、域名或行为字符串，可核验的静态事实仅限于容器头部。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称内部嵌入诱饵页 `/zrazok-dogovoru-pozyky.html` 并存在 LZX 流内脚本/ActiveX/Shortcut 触发链，但 ground_truth 仅有 magic、体积与 SHA-256，无任何内部条目列表、解压结果或字符串佐证。
- MD 标注 `archive_sha256: 21bab8bc…` 及首次捕获时间 2026-10-12，ground_truth 无对应归档校验与时间字段，无法验证。
- MD 正文以“利用 LZX 压缩封装隐匿脚本或 ActiveX/Shortcut 触发链”这类含“或”的推测表述代替实测证据，属未证实的机制外推。
<!-- CLAUDE_AUDIT_END -->
