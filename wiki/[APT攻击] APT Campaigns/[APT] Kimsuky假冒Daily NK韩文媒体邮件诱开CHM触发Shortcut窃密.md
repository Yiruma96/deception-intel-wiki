---
title: "[APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "韩国/涉朝智库"
date: "2024-06"
ui_self_check: "受害者在韩文仿冒媒体邮件中，被“审阅文稿”话术诱导打开 CHM 帮助文档触发恶意 Shortcut 快捷方式。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] Kimsuky假冒Daily NK韩文媒体邮件诱开CHM触发Shortcut窃密

## 0. §四.4 界面诱骗一句话自检
> 受害者在韩文仿冒媒体邮件中，被“审阅文稿”话术诱导打开 CHM 帮助文档触发恶意 Shortcut 快捷方式。

## 1. 事件摘要与核心载体
SentinelOne 披露朝鲜 APT43（Kimsuky）冒充 Daily NK 首席执行官发送韩文约稿/审稿鱼叉邮件，附件包含伪装文稿的 `.chm` 编译帮助文件，打开点击即触发内嵌 Shortcut 控件运行 VBS 窃密。

## 2. 端侧交互行为链（4 阶段）
1. 收到冒充 Daily NK 负责人的韩文约稿邮件 → 2. 解压打开附带的 CHM 帮助文档 → 3. 点击文档界面触发内嵌 Shortcut 控件 → 4. 后台静默执行 VBS 脚本搜集系统情报。

## 3. 权威披露原话与界面诱骗信号
> request the recipient to review an attached document claiming to be authored by Lee Kwang-baek, the CEO of Daily NK

## 4. 3B Agent 端侧防御与检测要点
端侧默认禁用外部下载或邮件附件中的 `.chm` 文件关联执行，高危智库强化邮件外部发件人核验。

## 5. 权威一手信源
- [SentinelOne Labs: Kimsuky Tailored Reconnaissance Toolkit](https://www.sentinelone.com/labs/kimsuky-ongoing-campaign-using-tailored-reconnaissance-toolkit/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202604_Kimsuky_CondorAPI_DeveloperHelp_ITSF_CHM_a32e2d40|Windows 2026-04 朝鲜 Kimsuky 面向开发者的伪造 API 帮助文档 Condor_API-1.chm（16.3 KB ITSF 编绎帮助载体，与同期 api_reference.chm 形成研发鱼叉系列实样）]]（`2026-04-15` | `Windows` | `a32e2d400bb7`）
- [[samples/[sample] APT_202309_ScarCruft_APT37_DPRK_12KB_StartHtml_CHM_b31b89e6|APT 2023-09 朝鲜 ScarCruft（APT37，首次入库 CHM 载体）12.9 KB 极简编译帮助陷阱 1.chm（内嵌 /Start.html 实样）]]（`b31b89e646de` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_202605_DPRK_Kimsuky_BN_FIU_2026_FinancialIntel_CHM_bc0fe921|APT 2026-05 朝鲜 Kimsuky 冒充金融情报机构诱饵 BN_FIU_2026.chm（15.8 KB 精简 ITSF 帮助文件实样）]]（`bc0fe921f3da` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_202606_DPRK_Kimsuky_ReviewCHM_CompiledHelp_Spearphish_0efbd18c|APT 2026-06 朝鲜 Kimsuky 组织审稿诱饵 Review.chm（15.6 KB 精简 ITSF 帮助文件定向钓鱼实样）]]（`0efbd18c7747` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_Kimsuky_AesJs_CaesarEncoded_Stager_PS1_202606_c7a188ab|朝鲜 Kimsuky APT 2026-06 轻量级过渡加载器（%TEMP%\aes.js 释放 + 凯撒混淆 -EncodedCommand 实样）]]（`c7a188ab2668`，`Windows`，永久落盘验证）
- [[samples/[sample] APT_Kimsuky_CaesarAntiVM_Recon_Backdoor_PS1_202606_e54f95f0|朝鲜 Kimsuky APT 2026-06 凯撒位移反虚拟机侦察脚本 5vyvx4z1.mhq.ps1（40KB 动态反沙箱与 ROT13 协议实样）]]（`e54f95f0bc43`，`Windows`，永久落盘验证）
