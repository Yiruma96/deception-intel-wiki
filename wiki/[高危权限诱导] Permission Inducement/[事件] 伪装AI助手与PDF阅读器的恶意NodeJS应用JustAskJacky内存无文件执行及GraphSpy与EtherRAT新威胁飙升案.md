---
title: "[事件] 伪装AI助手与PDF阅读器的恶意NodeJS应用JustAskJacky内存无文件执行及GraphSpy与EtherRAT新威胁飙升案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球企业与个人桌面终端（Red Canary全网威胁榜前四）"
date: "2026-08"
hop: "Hop-105B"
ui_self_check: "用户为阅读文档或使用AI辅助功能下载打开外观酷似免费PDF阅读器或实用AI桌面小工具的JustAskJacky安装包后，前台展示基础界面，后台Node.js运行时直接在内存中无文件执行任意侦察与远控指令而不在磁盘释放传统木马二进制。"
---

# [事件] 伪装AI助手与PDF阅读器的恶意NodeJS应用JustAskJacky内存无文件执行及GraphSpy与EtherRAT新威胁飙升案

## 0. §四.4 界面诱骗一句话自检
> 用户为阅读文档或使用AI辅助功能下载打开外观酷似免费PDF阅读器或实用AI桌面小工具的JustAskJacky安装包后，前台展示基础界面，后台Node.js运行时直接在内存中无文件执行任意侦察与远控指令而不在磁盘释放传统木马二进制。

## 1. 事件摘要与核心载体
Red Canary（Zscaler旗下）在2026年8月发布的《Intelligence Insights》全网端点威胁十强榜单中披露，与榜首`ClearFake`伪验证粘贴集群并驾齐驱、飙升至全网第四位的高频伪装应用威胁为**`JustAskJacky`**：这是一个基于`Node.js`构建的跨平台恶意应用程序家族，早期常伪装成贴心的桌面AI问答助手或系统效率工具，而在2026年夏季集中转向**伪装成免费PDF阅读器（PDF Readers）**诱导用户主动下载安装运行；一旦用户在桌面双击启动该伪装阅读器，内置的Node.js环境无需向磁盘落地二阶段独立可执行文件，直接在进程内存中静默执行环境侦察与任意远端Shell指令（同期新晋打入前十的还包括结合区块链C2驻留的`EtherRAT`、`Phexia` macOS窃密器与`CastleRAT`）。

## 2. 端侧交互行为链（4 阶段）
1. 通过搜索推广与软件下载页将恶意Node.js打包应用`JustAskJacky`包装成免费PDF文档阅读器或桌面AI效率助手诱导用户下载 → 2. 用户因日常办公阅读需求主动双击运行安装器并放行基础运行提示 → 3. 应用前台维持PDF阅读或工具外壳降低戒心，后台Node.js引擎直接从远端拉取JavaScript载荷在内存中无文件（In-memory）解析执行 → 4. 静默开展主机软硬件与凭据环境侦察，并按需下发`Phexia`、`EtherRAT`等后续窃密或区块链C2驻留模块

## 3. 权威披露原话与界面诱骗信号
> Red Canary 2026年8月威胁情报月报显示，重返全网威胁榜第四位的恶意NodeJS应用家族JustAskJacky集中伪装成PDF阅读器与实用AI工具诱导用户运行，在后台直接通过内存执行任意命令与侦察，同期Phexia与EtherRAT首次打入全网前十。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层针对Electron/Node.js封装的桌面PDF阅读器与轻量AI工具建立行为沙箱基线：凡内置`node`运行时在打开文档之外调用`vm.runInNewContext`/`eval`执行远端拉取代码并枚举系统目录与钥匙串者，立即判定为伪装壳内存木马。

## 5. 权威一手信源
- [Intelligence Insights August 2026: JustAskJacky Malicious NodeJS Apps Masquerading as PDF Readers/AI Tools & Phexia/EtherRAT Debuts - Red Canary](https://redcanary.com/blog/threat-intelligence/intelligence-insights-august-2026/)
