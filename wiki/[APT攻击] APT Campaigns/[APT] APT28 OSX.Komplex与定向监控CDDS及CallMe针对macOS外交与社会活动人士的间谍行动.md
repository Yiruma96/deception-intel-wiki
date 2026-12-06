---
title: "[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动"
category: APT攻击
tags: [APT攻击, APT28, Komplex, CDDS, CallMe, macOS定向间谍, 通讯录与网络监控]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动

## 1. 威胁背景与活动脉络
涵盖多起典型非金融动机 macOS APT 定向间谍样本：APT28 的 `OSX.Komplex` 伪装航天规划 PDF 捆绑启动器部署持久化后门；`CDDS` 集成 `libpcap` 网络抓包与辅助功能/截屏监控；`CallMe` 则针对特定社会活动群体，利用 `AddressBook.framework` 与 `Security.framework` 定向收割联系人网络与凭据。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_DarkCaracal_CrossRAT_JavaImplant_15af5bbf|[sample] APT_DarkCaracal_CrossRAT_JavaImplant_15af5bbf（EFF/Lookout披露Dark Caracal APT跨平台远控CrossRAT hmar6.jar：诱导装JRE实现Windows/macOS/Linux三端监控）]]（`sha256:15af5bbf3c8d` · 本地实样已落盘）
- [[samples/[sample] APT_Lamadai_SabPub_MSDNForumBackdoor_7331ec8d|[sample] APT_Lamadai_SabPub_MSDNForumBackdoor_7331ec8d（APT定向macOS后门Lamadai/SabPub/Olyx.C：LaunchAgents驻留与MSDN论坛伪装特征）]]（`sha256:7331ec8d56f5` · 本地实样已落盘）
- [[samples/[sample] APT_Tibet_MacKontrol_Backdoor_d60f61f1|[sample] APT_Tibet_MacKontrol_Backdoor_d60f61f1（Tibet APT定向macOS后门MacKontrol.B：伪装.dmg后缀的Universal Fat可执行体与持久化远控）]]（`sha256:d60f61f1f03a` · 本地实样已落盘）
- [[samples/[sample] APT_IceFog_PrxlA_MacBackdoor_a771a127|[sample] APT_IceFog_PrxlA_MacBackdoor_a771a127（卡巴斯基披露东亚供应链定向APT IceFog/PrxlA 32KB精简macOS后门：精准快打窃密）]]（`sha256:a771a1271c38` · 本地实样已落盘）
- [[samples/[sample] APT_WildPressure_GuardPython_1448f34f|[sample] APT_WildPressure_GuardPython_1448f34f（卡巴斯基披露中东工业APT WildPressure跨平台Python植入体Guard.py：61KB源码与LaunchAgents驻留）]]（`sha256:1448f34fcde1` · 本地实样已落盘）
- [[samples/[sample] APT_XslCmd_AccessibilityRelay_1db30d5b|[sample] APT_XslCmd_AccessibilityRelay_1db30d5b（FireEye披露APT macOS后门XslCmd：探测AccessibilityAPIEnabled+截屏键录+翻译引擎隐蔽C2中继）]]（`sha256:1db30d5b2bb2` · 本地实样已落盘）
- [[[sample] APT_APT28_KomplexBinder_2a06f142]] — 真实 Objective-See `Komplex.zip` 实测 APT28 macOS 捆绑器 `binder`（`2a06f142d87b`，1.29 MB），与 Wave 12 剖析的 `XAgent` 组成完整 APT28 macOS 杀伤链——打开真实航天规划 PDF 掩护的同时在后台释放持久后门。
- [[[sample] APT_CDDS_LibpcapA11ySurveillance_623f99cb]] — 真实 Objective-See `CDDS.zip` 实测定向间谍二进制 `client`（`623f99cbe20a`，4.67 MB 归档），动态链接 `libpcap.A.dylib` 网络抓包库，同时集成 `a11y_ax_api`、`screen_or_key_capture`、`launchd_persist` 与公网 IP 探测（`cgi1[.]apnic[.]net`）。
- [[[sample] APT_CallMe_AddressBookSpy_c4b6845e]] — 真实 Objective-See `CallMe.zip` 实测定向间谍载荷（`c4b6845e50fd`，仅 44 KB），链接 `AddressBook.framework` 与 `Security.framework`，专门在针对特定群体鱼叉渗透中静默导出本地通讯录社交图谱并持久化驻留。
