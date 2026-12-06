---
title: "[APT] ScarCruft APT37伪装安全报告LNK与游戏平台供应链投递RokRAT及BirdCall"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-38B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "韩国/东亚研究机构"
date: "2026-06"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-38B"
  - "APT"
---

# [APT] ScarCruft APT37伪装安全报告LNK与游戏平台供应链投递RokRAT及BirdCall

## 1. 事件摘要与核心载体
ESET 与 SentinelLABS 2026 年披露朝鲜 APT ScarCruft（APT37）针对研究机构、安全从业者与特定群体，既通过伪装韩国安全研究报告的恶意 LNK 快捷方式鱼叉投放 RokRAT，又借供应链篡改游戏平台更新包下发跨平台 BirdCall 后门窃取文档、短信与环境录音。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪装知名安全报告的 LNK 快捷方式或借被篡改客户端推送恶意更新 → 2. 触发内嵌脚本并同时打开正常诱饵 PDF 报告麻痹受害者 → 3. 后台部署 RokRAT 并加载更隐蔽的跨平台 BirdCall 后门 → 4. 持续窃取敏感文件、截屏、通讯录与麦克风录音。

## 3. 权威披露原话与诱骗信号
> the RokRAT backdoor, which deployed the more sophisticated BirdCall backdoor

## 4. 3B Agent 端侧防御与检测要点
端侧强制显示文件扩展名并对压缩包内 LNK 文件高危拦截；对文档打开瞬间伴随异常脚本宿主或未知外联的行为实施强阻断。

## 5. 权威一手信源
- [ESET Research: ScarCruft Supply-Chain Espionage](https://www.eset.com/me/about/newsroom/press-releases/press-releases/north-korea-aligned-apt-group-scarcruft-compromises-gaming-platform-in-supply-chain-espionage-attack-eset-research-finds/)
- [SentinelLABS: ScarCruft LNK & RokRAT Targeting Researchers](https://www.sentinelone.com/labs/a-glimpse-into-future-scarcruft-campaigns-attackers-gather-strategic-intelligence-and-target-cybersecurity-professionals/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT37_ScarCruft_ROKRAT_202603_AirGapped_759KB_4Segment_Polyglot_LNK_c07e0f01|朝鲜 APT37（ScarCruft）ROKRAT 2026-03 Air-Gapped 759KB 四段拼接多态 LNK（精准切片 .bat+.ps1+756KB .exe+诱饵文档实样）]]（`c07e0f01e39a`，`Windows`，永久落盘验证）
