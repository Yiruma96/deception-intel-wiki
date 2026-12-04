---
title: "[事件] RisePro 借PrivateLoader与RiseLoader分发桌面窃密木马"
category: "密码框诱导"
hop: "Hop 24A"
active_period: "2023–2025"
region: "全球个人与企业终端"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24A"
---

# [事件] RisePro 借PrivateLoader与RiseLoader分发桌面窃密木马

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：全球个人与企业终端 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：RisePro / PrivateLoader PPI 生态

## 一、事件核心摘要

Zscaler ThreatLabz 剖析的 C++ 窃密木马 RisePro 深度绑定按安装付费（PPI）渠道 PrivateLoader 与专用加载器 RiseLoader，主打仿冒破解软件与游戏外挂下载，重点收割信用卡、浏览器凭据与加密货币资产。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 破解站/游戏外挂诱骗：在 SEO 破解下载站诱导运行伪装安装程序（PrivateLoader / RiseLoader）。
- 2. 混淆解包绕过检测：RiseLoader 在内存中解密并释放 RisePro 主体，规避磁盘静态查杀。
- 3. 广谱窃密采集：扫描浏览器保存密码、Cookie、银行卡信息、加密钱包及桌面文本文件。
- 4. 暗网日志市场变现：将受害者完整指纹与凭据日志上传至暗网交易平台（如 Russian Market）。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 分发链：PrivateLoader / RiseLoader → RisePro（C++ 窃密器）。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截破解/外挂下载目录触发的多阶段内存释放及浏览器凭据批量读取。

## 五、一手权威信源

- [Technical Analysis of RiseLoader (RisePro) - Zscaler ThreatLabz](https://www.zscaler.com/blogs/security-research/technical-analysis-riseloader)
