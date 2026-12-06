---
title: "[APT] TodoSwift伪装比特币投资风险研报诱导双击运行并在诱饵文档掩护下拉取远控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-08"
hop: "Hop-84A"
ui_self_check: "受害者在查收加密行业钓鱼邮件链接并在系统首次打开下载应用的确认框中，被比特币价格暴涨潜在风险等研报标题与公证开发者签名迷惑，双击确认运行了伪装成文档的应用程序。"
---

# [APT] TodoSwift伪装比特币投资风险研报诱导双击运行并在诱饵文档掩护下拉取远控案

## 0. §四.4 界面诱骗一句话自检
> 受害者在查收加密行业钓鱼邮件链接并在系统首次打开下载应用的确认框中，被比特币价格暴涨潜在风险等研报标题与公证开发者签名迷惑，双击确认运行了伪装成文档的应用程序。

## 1. 事件摘要与核心载体
朝鲜背景组织投递通过苹果公证签名的伪装加密研报程序，诱导从业者双击打开后前台渲染真实比特币文档掩护，后台静默拉取二阶段远控载荷并篡改终端配置驻留。

## 2. 端侧交互行为链（4 阶段）
1. 冒充行业人士发送钓鱼邮件诱导下载冠以比特币风险研报标题的公证签名应用 → 2. 目标误认其为普通分析文档并在系统首次运行提示框中点击打开 → 3. 前台从云盘拉取并调用默认阅读器打开真实研报文档稳住受害者 → 4. 后台静默下载无签名二阶段远控载荷并写入终端环境配置文件实现无提示驻留

## 3. 权威披露原话与界面诱骗信号
> Under the guise of downloading and presenting a PDF to the user, it simultaneously downloads and executes a malicious stage 2 binary.

## 4. 3B Agent 端侧防御与检测要点
检测文档图标应用启动后并发调用网络工具拉取外部无签名二进制载荷及篡改终端配置文件的行为。

## 5. 权威一手信源
- [BlueNoroff Hidden Risk | Threat Actor Targets Macs with Fake Crypto News and Novel Persistence - SentinelOne](https://www.sentinelone.com/labs/bluenoroff-hidden-risk-threat-actor-targets-macs-with-fake-crypto-news-and-novel-persistence/)
- [TodoSwift Disguises Malware Download Behind Bitcoin PDF - Kandji](https://www.kandji.io/blog/todoswift-disguises-malware-download-behind-bitcoin-pdf)
