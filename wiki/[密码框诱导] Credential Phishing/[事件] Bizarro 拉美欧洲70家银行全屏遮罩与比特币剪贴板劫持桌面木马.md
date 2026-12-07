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
