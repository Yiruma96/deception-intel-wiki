---
title: "[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗"
category: "APT攻击"
hop: "Hop 27A"
active_period: "2012–2026"
region: "韩、日、美智库学者、媒体记者与外交专家"
target_os: "Windows / Webmail"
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

# [APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗

> **归属类别**：`[APT攻击] APT Campaigns`（候选孵化手法：长周期养号与定向武器化载体） ｜ **活跃周期**：2012–2026 ｜ **主要波及地区**：韩、日、美智库学者、媒体记者与外交专家 ｜ **目标端侧**：Windows / Webmail ｜ **关联组织/家族**：Kimsuky / Emerald Sleet（朝鲜 RGB）

## 一、事件核心摘要

CISA 与美韩联合公告深度披露朝鲜 Kimsuky 标志性“无毒破冰”鱼叉社工：先冒充知名记者或韩国智库研究员发送无附件正常邮件邀约采访或征求半岛政策意见，待专家回复后再发带恶意宏、HWP/LNK 或 Google Drive 链接的问卷，窃取凭据并配置邮箱自动转发。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 无毒破冰建立信任：盗用真实学者/记者签名发送不含附件的采访邀约（如 `Skype Interview requests of ...`）。
- 2. 定向跟进投递提纲：待目标回复同意后，发送附带采访提纲、问卷或云盘链接的后续邮件。
- 3. 附操作指引诱导触发：指导打开恶意 HWP/LNK/宏文档或在仿冒门户登录查看文档。
- 4. 潜伏转发与取消采访：植入 BabyShark 等后门、设置邮箱自动转发，临近采访日发信取消以掩盖异常。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型主题：`Skype Interview requests of [Redacted TV Show] in Seoul`；载荷：HWP/LNK/宏文档、BabyShark。

## 四、一手权威报告逐字原话

> Skype Interview requests of [Redacted TV Show] in Seoul

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 针对科研/智库/媒体用户识别“多轮无毒约稿后突转云盘/HWP/LNK 问卷并附打开教程”高阶社工。

## 六、一手权威信源

- [North Korean Advanced Persistent Threat Focus: Kimsuky - CISA AA20-301A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-301a)
- [North Korea Using Social Engineering to Enable Hacking of Think Tanks, Academia, and Media - US/ROK Joint CSA](https://media.defense.gov/2023/Jun/01/2003234055/-1/-1/0/JOINT_CSA_DPRK_SOCIAL_ENGINEERING.PDF)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202606_Kimsuky_Caesar3Cipher_EfaabkHidden_FormatSlice_PS1_a557cb88|Windows 2026-06 朝鲜 Kimsuky 内联凯撒位移 +3 加密 PowerShell 载荷（运行时将 Efaabk 解密为 Hidden + 格式化切片拼装 -WindowStyle/-EncodedCommand 实样）]]（`2026-06-16` | `Windows` | `a557cb887387`）
- [[samples/[sample] APT_202606_DPRK_Kimsuky_BlackwoodHotel_94KB_LNKPDFPolyglot_SchTask_56a90f24|APT 2026-06 朝鲜 Kimsuky 94 KB 多态文档 LNK Shadows of BlackwoodHotel.pdf.lnk（内嵌 FlateDecode PDF + 格式化拆词计划任务实样）]]（`56a90f247ccf` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_202606_DPRK_Kimsuky_DualCaesarAntiVM_40KB_PS1_dfef3646|APT 2026-06 朝鲜 Kimsuky 组织 40 KB 双偏移凯撒反虚拟机后门 ynteok4g.idw.ps1（+19/+22 凯撒混淆 + vmtools 探测实样）]]（`dfef36469751` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_Kimsuky_CropProposal_HancomPDF_XOR_Tar_Polyglot_LNK_202607_625f912f|朝鲜 Kimsuky APT 2026-07 农资提案多态 LNK（内嵌真 Hancom PDF + XOR 0xBF Tar 载荷 + 16 分钟计划任务自毁实样）]]（`625f912f4bdb`，`Windows`，永久落盘验证）
- [[samples/[sample] APT_Kimsuky_Insurance_INS20260910_DomadoFruit_LNK_202611_7978e6f4|朝鲜 Kimsuky APT 2026-11 保单诱饵 INS_20260910_No84729103.lnk（conhost --headless + domado=fruit 同源双层 Hex 实样）]]（`7978e6f49f87`，`Windows`，永久落盘验证）
- [[samples/[sample] APT_Kimsuky_HealthCheckup_ConhostHeadless_DoubleHex_LNK_202611_399cc615|朝鲜 Kimsuky APT 2026-11 韩文体检报告诱饵 건강검진.lnk（conhost --headless + 双层十六进制 PowerShell 实样）]]（`399cc61557f4`，`Windows`，永久落盘验证）
- [[samples/[sample] APT_Kimsuky_2026Nov_8MBPolyglotLNK_18e8b4e0|[sample] APT_Kimsuky_2026Nov_8MBPolyglotLNK_18e8b4e0（2026-11-06 朝鲜Kimsuky 8.91MB巨型膨胀多态LNK ATTACH_83920174.lnk：超长载体夹带诱饵与脚本反沙箱）]]（`sha256:18e8b4e09db3` · 本地实样已落盘）
- [[samples/[sample] APT_Kimsuky_2026Nov_TaxNoticeNotepadIcon_fb0be85c|[sample] APT_Kimsuky_2026Nov_TaxNoticeNotepadIcon_fb0be85c（2026-11-29 朝鲜Kimsuky同源退税LNK：伪装记事本notepad.exe图标与conhost最小化静默执行）]]（`sha256:fb0be85cb7a4` · 本地实样已落盘）
- [[samples/[sample] APT_Kimsuky_2026Dec_KoreanTaxRefundLNK_62fd766e|[sample] APT_Kimsuky_2026Dec_KoreanTaxRefundLNK_62fd766e（2026-12-03 朝鲜Kimsuky韩文国税退税通知快捷方式국세환급금지급통지서.lnk：最小化窗口+conhost隐身拉起PowerShell）]]（`sha256:62fd766e66c1` · 本地实样已落盘）
