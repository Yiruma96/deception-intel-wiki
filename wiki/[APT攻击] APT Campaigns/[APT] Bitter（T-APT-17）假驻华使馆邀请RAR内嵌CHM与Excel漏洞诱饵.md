---
title: "[APT] Bitter（T-APT-17）假驻华使馆邀请RAR内嵌CHM与Excel漏洞诱饵"
category: "APT攻击"
hop: "Hop 27B"
active_period: "2013–2025"
region: "中国核能/政务、巴基斯坦、孟加拉国及沙特军政学术机构"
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

# [APT] Bitter（T-APT-17）假驻华使馆邀请RAR内嵌CHM与Excel漏洞诱饵

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2013–2025 ｜ **主要波及地区**：中国核能/政务、巴基斯坦、孟加拉国及沙特军政学术机构 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Bitter / T-APT-17

## 一、事件核心摘要

Intezer 与 Cisco Talos 披露南亚 APT 组织 Bitter 冒充驻华使馆（如吉尔吉斯斯坦驻华大使馆）向中国核能行业人员发送会议邀请，诱骗解压 RAR 并打开内嵌的编译 HTML 帮助文件（CHM）或漏洞 Excel/RTF 公文，经计划任务拉取伪装为 Windows 安全更新的 ZxxZ 木马。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 冒充使馆/强力部门发信：以驻华大使馆行业会议邀请或日常军警政务公文发送鱼叉邮件。
- 2. 诱导解压打开 CHM/Excel：诱使目标解压 RAR 附件并双击其中的 `.chm` 帮助文件或 Excel 表格。
- 3. 低交互执行或漏洞触发：CHM 直接触发编码 PowerShell 命令，或由 Excel/RTF 触发 CVE-2017-11882 漏洞。
- 4. 计划任务拉取 ZxxZ 后门：注册计划任务下载 MSI/EXE 载荷（如 ZxxZ），实现远程命令执行与窃密。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 伪装身份：吉尔吉斯斯坦驻华大使馆；载体：RAR + CHM / Excel；载荷：ZxxZ。

## 四、一手权威报告逐字原话

> The lures are designed to socially engineer the recipient to download and open an attached RAR file that contains either a Microsoft Compiled HTML Help (CHM) or Excel payload.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 强阻断 `hh.exe`（CHM 帮助阅读器）派生 `cmd.exe`/`powershell.exe` 子进程及创建远程下载计划任务。

## 六、一手权威信源

- [Phishing Campaign Targets Chinese Nuclear Energy Industry - Intezer](https://intezer.com/blog/phishing-campaign-targets-nuclear-energy-industry)
- [Bitter APT adds Bangladesh to their targets - Cisco Talos](https://blog.talosintelligence.com/bitter-apt-adds-bangladesh-to-their/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202511_Bitter_WordGlobalTemplate_NormalDOTM_EventDocOpenShell_a39a2683|Windows 2025-11 南亚 Bitter（T-APT-17）Word 全局模板持久化实样 Normal.dotm（vbaData.xml eventDocOpen 劫持所有新建/打开 Word 文档触发 Call Shell 实样）]]（`2025-11-07` | `Windows` | `a39a26838e6b`）
- [[samples/[sample] APT_202511_Bitter_SouthAsia_212thConfirmMinutes_CHM_dd057578|APT 2025-11 南亚 Bitter（T-APT-17）组织会议纪要武器化 CHM 212th_Confirm_Minutes.chm 实样]]（`dd057578e314` · `Windows` · 本地实样已落盘）
