---
title: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案"
category: "密码框诱导"
hop: "Hop 31B"
active_period: "2022–2025-05（多国联合捣毁）"
region: "全球（2025 年 3–5 月 394,000+ Windows 终端感染）"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31B"
---

# [事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2022–2025-05（多国联合捣毁） ｜ **主要波及地区**：全球（2025 年 3–5 月 394,000+ Windows 终端感染） ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Shamel / Lumma Stealer MaaS 生态

## 一、事件核心摘要

微软 DCU（2025-05-21）联合美国司法部、Europol EC3 与日本 JC3 宣布捣毁全球头号窃密生态 Lumma Stealer，扣押或沉洞阻断约 **2,300 个核心域名**；行动前仅两个月全球即有超 394,000 台 Windows 设备中招，主要经假 Booking.com 钓鱼、恶意广告与 ClickFix 假 CAPTCHA 传播。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假品牌钓鱼与恶意广告引流：仿冒 Booking.com、Microsoft 或投放破解软件搜索广告导流。
- 2. ClickFix 假验证码触发执行：诱导用户在假 CAPTCHA 页复制粘贴命令绕过网关与常规杀软。
- 3. 全量收割浏览器与加密资产：静默提取浏览器密码、信用卡、2FA 扩展与加密货币钱包。
- 4. 面板回传供勒索团伙二次利用：数据汇总至地下交易市场，常被 Scattered Spider 等勒索团伙采购作为初始访问入口。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 主开发者代号：`Shamel`；2025-05 联合查封 ~2,300 个域名；两月内感染 394,000+ 终端。

## 四、一手权威报告逐字原话

> Microsoft's DCU seized and facilitated the takedown, suspension, and blocking of approximately 2,300 malicious domains that formed the backbone of Lumma's infrastructure.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截 ClickFix 链路与非浏览器进程批量解密 Chromium `Login Data` 及钱包扩展目录。

## 六、一手权威信源

- [Disrupting Lumma Stealer: Microsoft leads global action against favored cybercrime tool - Microsoft DCU](https://blogs.microsoft.com/on-the-issues/2025/05/21/microsoft-leads-global-action-against-favored-cybercrime-tool/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202611_PureLogsStealer_SWIFT4201_JSE_LinkedToSecuredStubPS1_907116a7|Windows 2026-11 PureLogsStealer SWIFT 汇款单 .jse（直链 173.231.39.107/rune/secured_stub.ps1 精准衔接第 47 波两阶段闭环实样）]]（`907116a7702a` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202408_RedLine_MSI_RawIP_StegoFakeJPG_MadisMeta_db8d4cc2|Windows 2024-08 RedLine 凭据窃密 MSI（裸 IP 拉取伪装 JPG 图片载荷 Madis.jpg / Meta.jpg 实样）]]（`db8d4cc2d61f` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202510_MetaStealer_AnyDeskTyposquat_ManualPdfLNK_7e842508|Windows 2025-10 MetaStealer 仿冒 AnyDesk 拼写劫持 LNK manual.pdf.lnk（anydesck.net + 同源构建机 desktop-gm3ka0f 实样）]]（`7e842508efd5` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_PureLogsStealer_379MB_PSSecureLoaderV2_CrossFamily_PS1_5911fd63|Windows 2026-11 PureLogsStealer 3.79 MB secured_stub.ps1（跨家族复用 PS Secure Loader v2 加壳引擎铁证）]]（`5911fd63541c` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_PureLogsStealer_TenderRFQ_162MB_21KVarChaff_JS_c7fcca61|Windows 2026-11 PureLogsStealer 招投标询价单 1.62 MB JS Tender Items List – RFQ_HD-2026-59554.js（2.1 万行合成工程词表变量膨胀实样）]]（`c7fcca617e6c` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202604_MetaStealer_WiX404_EnvBroadcast_MSI_79f7b67c|Windows 2026-04 MetaStealer WiX 4.0.4 安装包 inst24.msi（WixBroadcastEnvironmentChange 环境篡改实样）]]（`79f7b67ce8b3` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_FunStealer_FakeBehringerUSBAudio_NoRemoveMSI_6ebbbb7b|Windows 2026-12 FunStealer（首次入库家族）假声卡驱动 Set-up.msi（冒充 Behringer USB Audio + 三重防卸载锁定实样）]]（`6ebbbb7b5184` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_WARDENStealer_10KB_MicroMSI_FakeEdgeUpdSvc_ServerXMLHTTP_dc138598|Windows 2026-12 WARDENStealer 10.7 KB 极简微型 MSI（伪装 Microsoft Systems Inc EdgeUpdSvc + 内联 VBS 上报实样）]]（`dc138598ffae` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_PureLogsStealer_USD511K_SelfSizeAntiTruncate_BAT_82648f44|Windows 2026-12 PureLogsStealer 大额汇款诱饵 USD 511,283.05.bat（if %~z0 lss 1647989 自校验防截断壳实样）]]（`82648f44dc02` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202607_MetaStealer_ITJobInterview_DualAction_MsEdge_LNK_c0b2ad27|Windows 2026-07 MetaStealer IT 面试指南双动作 LNK（前台 msedge 弹真指南 PDF + 后台同步窃密实样）]]（`c0b2ad27cbc8` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_PureLogsStealer_PerUserNoUAC_WiX_MSI_29f8fc3a|Windows 2026-12 PureLogsStealer 零 UAC 单用户静默安装 MSI（ALLUSERS=2 + MSIINSTALLPERUSER=1 落地 LocalAppData 实样）]]（`29f8fc3a8ee3` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_LummaStealer_202611_DualFile_Base64PE_Dat_PS1_3afbba77|Windows 2026-11 LummaStealer 双文件内嵌脚本 w42351.ps1（148KB 落地 videoframezkx.exe + channelzkx.dat 实样）]]（`3afbba775a0b`，`Windows`，永久落盘验证）
- [[samples/[sample] WinLNK_LummaStealer_2026DefenseGitHub_6afa4283|[sample] WinLNK_LummaStealer_2026DefenseGitHub_6afa4283（2026-11-27 LummaStealer防务研讨会LNK：伪装PDF图标+滥用GitHub Raw直链拉取VBS窃密载荷）]]（`sha256:6afa4283b216` · 本地实样已落盘）
