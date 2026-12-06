---
title: "[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-46A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "欧洲外交官/德国政党"
date: "2024-02"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-46A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门

## 1. 事件摘要与核心载体
Zscaler 与 Mandiant 2024 年披露俄 SVR 关联组织 APT29（Cozy Bear）针对欧洲外交使团与德国政党发起精准鱼叉行动：伪造“印度大使馆品酒会邀请函”或政党晚宴 PDF，经被控合法网站分阶段投递 ROOTSAW/HTA 并内存加载高度模块化的 WINELOADER 后门。

## 2. 端侧交互行为链（4 阶段）
1. 发送高度贴合外交社交日程的假冒使馆品酒会或政党晚宴邀请 PDF → 2. 诱导点击文内链接跳转至被攻陷的合法网站下载首阶段载荷 → 3. 经 ROOTSAW/HTA 脚本解密并在内存中无文件加载 WINELOADER 后门 → 4. 长期加密驻留外交终端窃取涉密通信。

## 3. 权威披露原话与诱骗信号
> This PDF file is masqueraded as an invitation letter from the Ambassador of India, inviting diplomats to a wine-tasting event in February 2024.

## 4. 3B Agent 端侧防御与检测要点
外交与政企人员对外来活动邀请 PDF 中附带的外部下载压缩包链接务必二次核验；端侧全面禁用 HTA 脚本宿主。

## 5. 权威一手信源
- [Zscaler: European Diplomats Targeted by APT29 WINELOADER](https://www.zscaler.com/jp/blogs/security-research/european-diplomats-targeted-apt29-cozy-bear-wineloader)
- [Mandiant: APT29 WINELOADER Targeting German Political Parties](https://cloud.google.com/blog/topics/threat-intelligence/apt29-wineloader-german-political-parties)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_202611_UNC4057_Hungarian_BP_PS_OctalURI_PDF_6ee17554|APT 2026-11 UNC4057 匈牙利语定向诱饵 BP_PS_kapcsolata.pdf（八进制转义 /URI 规避邮件网关静态提取实样）]]（`6ee17554545e` · `Cross-Platform` · 本地实样已落盘）
- [[samples/[sample] APT29_RootSaw_GermanPoliticalDinner_InviteHTA_a0f183ea|俄 SVR APT29 RootSaw 德国政党晚宴定向鱼叉 invite.hta（德语晚宴着装要求诱饵 + 混淆解包实样）]]（`a0f183ea54cb`，`Windows`，永久落盘验证）
- [[samples/[sample] APT29_MidnightBlizzard_WINELOADER_Stage1_WinePDF_3739b2ea|俄 SVR APT29（Midnight Blizzard）外交品酒会 WINELOADER 一阶段 wine.pdf（/OpenAction -> seeceafcleaners[.]co[.]uk/wine.php 实样）]]（`3739b2eae11c`，`Windows`，永久落盘验证）
