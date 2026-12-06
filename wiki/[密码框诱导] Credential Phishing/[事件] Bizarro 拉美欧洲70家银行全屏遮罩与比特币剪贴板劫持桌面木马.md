---
title: "[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马"
category: "密码框诱导"
hop: "Hop 26B"
active_period: "2021–2024（拉美至欧洲扩散核心基线）"
region: "巴西、阿根廷、智利、西、葡、法、意、德"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 26B"
---

# [事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2021–2024（拉美至欧洲扩散核心基线） ｜ **主要波及地区**：巴西、阿根廷、智利、西、葡、法、意、德 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：巴西起源多地区桌面银行木马团伙

## 一、事件核心摘要

卡巴斯基深度溯源的桌面银行木马 Bizarro 瞄准拉美与欧洲 70 家银行客户，经垃圾邮件 `.msi` 安装包释放 Delphi 恶意 DLL 与 AutoHotkey/AutoIt 执行器，内置逾百条指令弹出高仿网银全屏遮罩骗取 2FA，同时持续监控剪贴板替换比特币钱包地址。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 垃圾邮件投递 MSI 安装包：通过钓鱼邮件链接诱导受害者下载运行 `.msi` 安装程序。
- 2. 借 AutoHotkey 加载 Delphi DLL：从被入侵 WordPress/AWS/Azure 拉取 ZIP，借合法脚本引擎加载恶意 DLL。
- 3. 全屏遮罩诱骗双因素验证码：监测网银访问并弹出高仿全屏遮罩，诱骗输入 2FA 口令甚至下载手机端辅助木马。
- 4. 截屏与比特币剪贴板替换：持续截屏并监听剪贴板，一旦发现比特币地址即替换为攻击者钱包地址。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 目标规模：拉美与欧洲 70 家银行；载荷栈：`.msi` → AutoHotkey/AutoIt → Delphi DLL。

## 四、一手权威报告逐字原话

> With its help, the Trojan can capture the screen of a user and also constantly monitor the system clipboard, looking for a Bitcoin wallet address. If it finds one, it is replaced with a wallet belonging to the malware developers.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非预期 AutoHotkey/AutoIt 进程监控全局剪贴板并篡改加密货币地址格式字符串。

## 六、一手权威信源

- [Bizarro banking Trojan expands its attacks to Europe - Securelist](https://securelist.com/bizarro-banking-trojan-expands-its-attacks-to-europe/102258/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202411_Gozi_Ursnif_EuropeanBanker_209MB_ConstLookupArray_VBS_54663fd1|Windows 2024-11 Gozi/Ursnif（首次入库欧洲经典网银注入木马）2.09 MB 常量符号查表数组 VBS 实样]]（`54663fd1d131` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202311_Casbaneiro_Metamorfo_501B_StrReverseXmlHttp_FacturaVBS_bfbbad2b|Windows 2023-11 Casbaneiro/Metamorfo（首次入库第五大拉美银行覆盖木马）501 字节极简发票 VBS FACTURA.PDF.vbs（StrReverse 内存直执实样）]]（`bfbbad2bc98d` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202410_Mekotio_LATAMBankOverlay_Arquivados3_RegPersist_PS1_66d759c9|Windows 2024-10 Mekotio（首次入库拉美桌面银行覆盖木马）PowerShell 投放器 172.104.150.66.ps1（随机目录持久化实样）]]（`66d759c91948` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202609_Guildma_LATAMBankOverlay_BBVAExtension_XOR147_LNK_ebb4e6d6|Windows 2026-09 Guildma（首次入库巴西四大银行覆盖木马）仿西班牙对外银行 BBVA 扩展 LNK BBVA-EXTENSION_UGTLKN.lnk（XOR-147 实样）]]（`ebb4e6d6e106` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_Grandoreiro_LATAMBankOverlay_331MB_WordProse_VBS_1a039072|Windows 2026-11 Grandoreiro（首次入库全球规模最大拉美银行覆盖木马）3.31 MB 英文随机词膨胀 VBS 实样]]（`1a03907273ac` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_Mispadu_LATAMBankOverlay_ForgedMSUpdateHeader_VBS_e6832534|Windows 2026-11 Mispadu（首次入库拉美桌面银行覆盖木马）DOC-9CQC87.vbs（伪造 Microsoft Windows Update Service Helper 版权头实样）]]（`e683253477ca` · `Windows` · 本地实样已落盘）
