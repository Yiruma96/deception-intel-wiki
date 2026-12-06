---
title: "[事件] Luna Moth针对律所发送假Zoho与MasterClass续费账单诱回拨装Atera远控勒索"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-56B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "北美/欧洲律所与金融企业"
date: "2025-05"
ui_self_check: "律所员工在收件箱打开伪造Zoho、MasterClass或Duolingo自动续费PDF账单界面，被“24小时内扣款请致电取消”话术诱导主动拨号，按假客服指导在浏览器下载授权Zoho Assist或Atera合法远控。"
tags:
  - "Hop-56B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Luna Moth针对律所发送假Zoho与MasterClass续费账单诱回拨装Atera远控勒索

## 0. §四.4 界面诱骗一句话自检
> 律所员工在收件箱打开伪造Zoho、MasterClass或Duolingo自动续费PDF账单界面，被“24小时内扣款请致电取消”话术诱导主动拨号，按假客服指导在浏览器下载授权Zoho Assist或Atera合法远控。

## 1. 事件摘要与核心载体
FBI 警报与 Unit 42 披露 Silent Ransom Group（Luna Moth / UNC3753）针对美国律所的回拨钓鱼（TOAD）战役：邮件不含任何恶意链接仅附带唯一退订编号的假 Zoho / MasterClass 高额续费 PDF 账单，诱使律师主动致电假客服并在语音引导下访问指定网页确认安装合法商业 RMM 工具（Zoho Assist、Atera、Syncro），纯手工打包窃取案卷实施勒索。

## 2. 端侧交互行为链（4 阶段）
1. 投递无恶意链接的伪造 Zoho/MasterClass/Duolingo 高额自动续费 PDF 账单穿透镜检 → 2. 账单红字提示即将扣款诱导员工主动拨打内附假退订客服热线 → 3. 语音客服引导打开指定连接页并在系统弹窗点击批准安装 Zoho Assist/Atera 远控 → 4. 借已获授权的合法 RMM 会话静默窃取律所高敏案件文档实施双重勒索。

## 3. 权威披露原话与界面诱骗信号
> deceiving victims in a phishing campaign under the theme of Zoho MasterClass and Duolingo subscriptions, leading to the installation of an initial remote management tool.

## 4. 3B Agent 端侧防御与检测要点
端侧识别“打开订阅账单 PDF → 外呼通话 → 浏览器首次下载启动未备案商业 RMM 客户端”跨模态序列，强制实行企业 RMM 工具白名单。

## 5. 权威一手信源
- [Unit 42: Luna Moth Callback Phishing Campaign](https://unit42.paloaltonetworks.com/luna-moth-callback-phishing/)
- [FBI Cyber Alert: Silent Ransom Group Targeting Law Firms (PDF)](https://www.fbi.gov/file-repository/cyber-alerts/silent-ransom-group-targeting-law-firms-052325.pdf/view)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] WinMSI_AteraRMM_BrazilFraud_FakeAdobeFlashMSI_99943cbf|[sample] WinMSI_AteraRMM_BrazilFraud_FakeAdobeFlashMSI_99943cbf（巴西金融欺诈武器化Atera MSI实样Adobeflash.msi：冒充Adobe Flash安装包静默部署合法AteraAgent接管网银）]]（`sha256:99943cbf5119` · 本地实样已落盘）
- [[samples/[sample] WinMSI_AteraRMM_2025Aug_ItalianCartaIdentita_SignedMSI_d9db8018|[sample] WinMSI_AteraRMM_2025Aug_ItalianCartaIdentita_SignedMSI_d9db8018（2025-08-22 合法签名AteraAgent MSI实样：仿意大利身份证cartaidentita投毒+硬编码黑产租户ID 001Q30000015af2IAA）]]（`sha256:d9db8018bb65` · 本地实样已落盘）
