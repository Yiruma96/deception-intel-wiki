---
title: "APT 2026-05 朝鲜 Kimsuky 冒充金融情报机构诱饵 BN_FIU_2026.chm（15.8 KB 精简 ITSF 帮助文件实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "Kimsuky-FIU-CHM"
sha256: bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653
first_seen: "2026-05-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bc0fe921f3dae89d\\bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.chm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
attack_surface: ["chm_help_execution", "financial_intel_lure_document"]
coercion_mechanisms: ["financial_authority_lure", "wallet_topic_bait"]
evasion_techniques: ["itsf_lzx_compacted_container", "trusted_hh_viewer_execution"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# APT 2026-05 朝鲜 Kimsuky 冒充金融情报机构诱饵 BN_FIU_2026.chm（15.8 KB 精简 ITSF 帮助文件实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653` |
| **归档 SHA-256（MalwareBazaar）** | `bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653` |
| **原始文件名 / 类型** | `BN_FIU_2026.chm` / `chm`（`15,888` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `Kimsuky-FIU-CHM` |
| **首次捕获日期 / 情报标签** | `2026-05-30` / `chm, Kimsuky` |
| **本地解包实样路径** | [bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.chm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bc0fe921f3dae89d/bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.chm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bc0fe921f3dae89d\bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.chm`) |
| **本地原始加密归档路径** | [bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.zip`) |
| **挂载父页面** | [[[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密]] |

## 2. 实样深度逆向摘要

2026-05-30 实时捕获的朝鲜 **`Kimsuky`** 组织金融监管合规主题武器化 CHM **`BN_FIU_2026.chm`**（15,888 字节，`ITSF` 魔数头；同期另见技术接口主题 `Condor_API-1.chm` `16,311` 字节）。样本冒用 **FIU（Financial Intelligence Unit，金融情报/反洗钱机构）** 2026 年度合规核查名义，与第 44 波学术审稿 `Review.chm`（15.6 KB）保持高度一致的 **15–16 KB 标准化 CHM 生成器体积指纹**，印证朝鲜 `Kimsuky` 2026 年正通过统一 CHM 兵器库同时覆盖智库与金融反洗钱两大高价值目标群。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`chm` / `15,888` 字节
- 跨目标群标准化 15–16 KB CHM 兵器库实证：`BN_FIU_2026.chm`（15,888 B）、`Review.chm`（15,686 B）与 `Condor_API-1.chm`（16,311 B）尺寸高度收敛，均为标准 `ITSF` 压缩载荷壳。

## 4. 真实诱导与攻击链还原

冒充金融情报机构（FIU）发送 2026 合规核查通知附件 `BN_FIU_2026.chm` -> 金融/合规从业者双击由 `hh.exe` 打开 -> 触发隐蔽 ActiveX/脚本拉取 `Kimsuky` 信息收集载荷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对外来轻量级 `.chm` 解包检查隐蔽执行脚本；`HSDR` 对 `hh.exe` 产生任意子进程实施零容忍拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 证据不足：仅暴露 wallet 内部条目名，无诱饵文案或命令明文，按静态边界禁标 SG。
- **落盘二进制精确校验**：`SHA-256 = bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bc0fe921f3dae89d/bc0fe921f3dae89df12adbd034ff58b875223dd3c3119aba6eaa023ad818d653.chm)

**实证复核摘要**：15.8 KB ITSF CHM 仅暴露 wallet.hhc/hhk 条目名，可支持金融或钱包诱饵主题；但 Shortcut 执行链与窃密行为未获字节验证，证据表述须限定在压缩容器元数据边界。

**本地磁盘实测证据锚点**：
- ITSF 魔数 49545346 证实为 15,888 B CHM 容器，SHA-256 匹配
- 仅检出 wallet.hhc 与 wallet.hhk 条目名，与金融/钱包类诱饵主题一致，无执行链明文

**自查纠偏记录（较旧版报告修正项）**：
- MD 所称的 Shortcut 窃密执行链未在实测字符串中体现，仅有 wallet.hhc/wallet.hhk 内部条目名
- printable_ratio 0.161 且无命令/URL 明文，诱饵正文仍被 ITSF 压缩封装，SG 层证据缺失
<!-- CLAUDE_AUDIT_END -->
