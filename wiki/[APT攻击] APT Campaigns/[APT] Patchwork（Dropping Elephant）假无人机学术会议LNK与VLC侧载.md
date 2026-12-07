---
title: "[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载"
category: "APT攻击"
hop: "Hop 27B"
active_period: "2015–2025"
region: "巴基斯坦、中国、南亚及土耳其国防工业"
target_os: "Windows"
actor_type: "APT"
incubation_mechanism: "长周期养号与定向武器化载体"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - APT攻击
  - "Hop 27B"
---

# [APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2015–2025 ｜ **主要波及地区**：巴基斯坦、中国、南亚及土耳其国防工业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Patchwork / Dropping Elephant

## 一、事件核心摘要

Arctic Wolf（2025）与 Unit 42 披露 Patchwork 既伪造军政公文投递 BADNEWS 后门，又在 2025 年 7 月定向攻击土耳其国防工业：仿冒 WASET 无人机学术大会发送恶意 `Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.lnk`，后台拉取高仿会议 PDF 掩饰并借合法 VLC 播放器侧载恶意 DLL。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 学术大会/军政公文投递：发送高仿国际无人机会议邀请 LNK 或军方晋升主题办公文档。
- 2. 双击触发 PowerShell 拉取：目标打开会议 LNK 快捷方式，后台静默运行 PowerShell。
- 3. 假会议 PDF 掩护 + VLC 侧载：弹出高仿会议日程 PDF 迷惑受害者，同时落地合法 VLC 播放器侧载恶意 DLL。
- 4. 计划任务持久化控守：解密注入 Shellcode 持久化收集国防主机信息回连 C2。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- LNK 诱饵：`Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.lnk`；诱饵 PDF SHA-256：`588021b5553838fae5498de40172d045b5168c8e608b8929a7309fd08abfaa93`。

## 四、一手权威报告逐字原话

> The threat actor kicks off the attack by delivering a malicious LNK file to the intended targets: Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.lnk.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截邮件/下载目录中的 `.lnk` 调用 PowerShell 落地播放器组件执行 DLL 侧载。

## 六、一手权威信源

- [Dropping Elephant APT Group Targets Turkish Defense Industry - Arctic Wolf](https://arcticwolf.com/resources/blog/dropping-elephant-apt-group-targets-turkish-defense-industry/)
- [Patchwork Continues to Deliver BADNEWS to the Indian Subcontinent - Unit 42](https://unit42.paloaltonetworks.com/unit42-patchwork-continues-deliver-badnews-indian-subcontinent/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202507_Patchwork_IstanbulUAVConference_PesterBatLOLBin_PepxpeVLCSideload_LNK_341f2741|Windows 2025-07 南亚 Patchwork 假伊斯坦布尔无人机大会诱饵 Unmanned_Vehicle_Systems_Conference_2025_In_Istanbul.pdf.lnk（滥用微软签名 Pester.bat + 去 p 还原 vlc.exe/libvlc.dll 侧载实样）]]（`2025-07-10` | `Windows` | `341f27419bec`）
- [[samples/[sample] Windows_202509_Patchwork_FakePakistanNR3C_EmptyQuotePS_VLCSideload_LNK_2f329a11|Windows 2025-09 南亚 Patchwork APT 冒充巴基斯坦国家网警 nr3cgovpk[.]org 恶意 .lnk（空引号切片 + 展示 9_2025.pdf + VLC 侧载 + 分钟级计划任务实样）]]（`2025-09-13` | `Windows` | `2f329a1171d2`）
- [[samples/[sample] APT_202512_Patchwork_InternalFraud_PakGovSpoof_VLCSideload_LNK_79192cba|APT 2025-12 南亚 Patchwork 内部舞弊恐吓 LNK Suspected_Internal_Fraud.lnk（仿巴基斯坦内阁域名 + 单引号拆词 + VLC DLL 侧载实样）]]（`79192cba1c70` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_Patchwork_202604_PakistanPSCA_Report2026_EdgeIcon_LNK_045d995d|南亚 Patchwork APT 2026-04 仿巴基斯坦平安城市局 Report_2026.lnk（psca-gop-org 政务冒充 + Edge PDF 图标实样）]]（`045d995dee9b`，`Windows`，永久落盘验证）
- [[samples/[sample] APT_Patchwork_2026Nov_DPAPIMigSideloadLNK_67eb386f|[sample] APT_Patchwork_2026Nov_DPAPIMigSideloadLNK_67eb386f（2026-11-14 南亚Patchwork APT PICT.lnk：单引号切分命令+白利用dpapimig.exe侧加载SAMLIB.dll+计划任务）]]（`sha256:67eb386f9931` · 本地实样已落盘）
