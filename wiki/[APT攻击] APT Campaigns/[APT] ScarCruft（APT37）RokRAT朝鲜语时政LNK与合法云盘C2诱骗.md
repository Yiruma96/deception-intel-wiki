---
title: "[APT] ScarCruft（APT37）RokRAT朝鲜语时政LNK与合法云盘C2诱骗"
category: "APT攻击"
hop: "Hop 27A"
active_period: "2023–2026"
region: "韩国涉朝人士、脱北者及中国延边朝鲜族用户"
target_os: "Windows / Android"
actor_type: "APT"
incubation_mechanism: "长周期养号与定向武器化载体"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - APT攻击
  - "Hop 27A"
---

# [APT] ScarCruft（APT37）RokRAT朝鲜语时政LNK与合法云盘C2诱骗

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2023–2026 ｜ **主要波及地区**：韩国涉朝人士、脱北者及中国延边朝鲜族用户 ｜ **目标端侧**：Windows / Android ｜ **关联组织/家族**：ScarCruft / APT37 / InkySquid

## 一、事件核心摘要

ESET 与 Genians 披露 APT37（Operation ToyBox Story 等）以真实涉朝学术论坛议题（如 `Trump 2.0 Era: Prospects and South Korea's Response`）或朝鲜语游戏平台更新为饵，经 Dropbox 分发内含超大伪装文档图标 LNK 的压缩包，触发无文件加载 RokRAT 并滥用合法云盘（Dropbox/OneDrive/pCloud/Yandex）作为 C2。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 时政论坛/社群精准引流：借涉朝研讨会或朝鲜语游戏更新通过鱼叉邮件或社交平台发云盘链接。
- 2. 超大 LNK 绕过宏限制：压缩包内嵌伪装成文档图标的超大恶意 LNK 快捷方式。
- 3. 前台诱饵+后台无文件加载：双击 LNK 后展示正常朝鲜语文档，后台多阶段脚本在内存中加载 RokRAT。
- 4. 合法云盘 LoTS 隐蔽回传：经 Dropbox/OneDrive/pCloud 回传截屏、录音与本地敏感文件。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 2025-03 诱饵标题：`Trump 2.0 Era: Prospects and South Korea's Response`；载荷：RokRAT + 云盘 C2。

## 四、一手权威报告逐字原话

> Trump 2.0 Era: Prospects and South Korea's Response

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截压缩包内超大尺寸 `.lnk` 快捷方式触发 PowerShell 无文件加载及后台调用云盘 API 上传录屏。

## 六、一手权威信源

- [A rigged game: ScarCruft compromises gaming platform in a supply-chain attack - ESET](https://www.eset.com/blog/en/research/rigged-game-scarcruft-compromises-gaming-platform-supply-chain-attack/)
- [Analysis of APT37 Attack Case: Operation ToyBox Story - Genians](https://www.genians.co.kr/en/blog/threat_intelligence/toybox-story)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202602_APT37_ScarCruft_ROKRAT_HangulHWPv5_EmbeddedOLE_5c2f0ca1|Windows 2026-02 朝鲜 APT37（ScarCruft）ROKRAT 韩国 Hangul .hwp v5 复合文档实样（伪标 .xls，内嵌 BIN0002–0004.OLE + DefaultJScript 实样）]]（`2026-02-26` | `Windows` | `5c2f0ca1465c`）
- [[samples/[sample] APT37_ScarCruft_ROKRAT_202512_NKHumanRights_FakeTooltip_LNK_4f2617a9|朝鲜 APT37（ScarCruft）ROKRAT 2025-12 涉朝人权讲题诱饵 LNK（伪造 PDF 悬停属性提示 + PowerShell 块注释混淆实样）]]（`4f2617a971b9`，`Windows`，永久落盘验证）
