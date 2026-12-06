---
title: "[APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载"
category: "APT攻击"
hop: "Hop 27B"
active_period: "2024–2026"
region: "欧洲外交机构、政府部门与 NGO"
target_os: "Windows"
actor_type: "APT"
incubation_mechanism: "长周期养号与定向武器化载体"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - APT档案
  - APT攻击
  - "Hop 27B"
---

# [APT] APT29（Midnight Blizzard）假欧洲外交酒会邀请与WineLoader侧载

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：欧洲外交机构、政府部门与 NGO ｜ **目标端侧**：Windows ｜ **关联组织/家族**：APT29 / Midnight Blizzard（俄 SVR）

## 一、事件核心摘要

Check Point Research（2025）披露俄 SVR 关联组织 APT29 冒充欧洲主要国家外交部发送品酒外交酒会邀请邮件，按地理与时间条件触发下载 `wine.zip`，诱使外交官运行后借 DLL 侧载部署 GRAPELOADER 与 WINELOADER 持久化窃密。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 冒充外交部发酒会邀请：向欧洲驻外使节与外交官群发高度逼真的品酒外交活动邀请邮件。
- 2. 条件过滤触发下载：点击链接后经地理/时间筛选向真实目标下发 `wine.zip` 压缩包。
- 3. DLL 侧载落地加载器：解压运行触发合法程序侧载 GRAPELOADER 并建立注册表持久化。
- 4. 下发内存后门控守：部署 WINELOADER 在内存中隐蔽通信窃取外交机密。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 诱饵载体：`wine.zip`；载荷链：GRAPELOADER → WINELOADER。

## 四、一手权威报告逐字原话

> In this current wave of attacks, the threat actors impersonate a major European Ministry of Foreign Affairs to send out invitations to wine tasting events

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截从外链下载的 `.zip` 压缩包内触发非预期 DLL 侧载并建立外连信标。

## 六、一手权威信源

- [Renewed APT29 Phishing Campaign Against European Diplomats - Check Point Research](https://research.checkpoint.com/2025/apt29-phishing-campaign/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202406_APT29_MidnightBlizzard_OnMouseMove_AsteriskXHTML_7zAsRAR_Smuggling_268061a2|Web 2024-06 俄罗斯 SVR APT29（Midnight Blizzard）星号白字 XHTML 走私页（onmousemove 触发 + Win 平台围栏 + 7z 伪装 06.06.2024.rar + 1px 信标回传实样）]]（`2024-06-11` | `Web` | `268061a244d5`）
- [[samples/[sample] APT29_NOBELIUM_166MB_MotWBypass_Firebase_HTMLSmuggling_dcf48223|俄 SVR APT29 / NOBELIUM 1.66MB MotW 绕过 HTML 走私页（saved from url=localhost + Firebase RTDB + iPhone 分流实样）]]（`dcf48223af8b`，`Web`，永久落盘验证）
- [[samples/[sample] APT29_MidnightBlizzard_WINELOADER_Stage2_WineEvent_HTA_1c759307|俄 SVR APT29（Midnight Blizzard）外交品酒会 WINELOADER 二阶段 wine.hta（211KB WineEvent 内嵌邀请图实样）]]（`1c7593078f69`，`Windows`，永久落盘验证）
