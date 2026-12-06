---
title: "[事件] 苹果官方开发者安全警告点名OpenClaw与Dots等桌面AI智能体用箭头向导诱导开启全盘访问暴露iMessage与提示词注入风险案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS桌面AI智能体用户"
date: "2026-10"
hop: "Hop-103B"
ui_self_check: "Mac用户安装OpenClaw、Dots或Muse等热门桌面AI个人助手时，新手引导页用醒目动态箭头手把手教用户打开系统设置将“完全磁盘访问（Full Disk Access）”开关拨至开启以“读取日程消息”，殊不知一旦后续收到一封暗藏提示词注入的恶意邮件，AI即可能越界翻遍并外传全盘邮件、Safari历史、iMessage聊天库与时间机器备份。"
---

# [事件] 苹果官方开发者安全警告点名OpenClaw与Dots等桌面AI智能体用箭头向导诱导开启全盘访问暴露iMessage与提示词注入风险案

## 0. §四.4 界面诱骗一句话自检
> Mac用户安装OpenClaw、Dots或Muse等热门桌面AI个人助手时，新手引导页用醒目动态箭头手把手教用户打开系统设置将“完全磁盘访问（Full Disk Access）”开关拨至开启以“读取日程消息”，殊不知一旦后续收到一封暗藏提示词注入的恶意邮件，AI即可能越界翻遍并外传全盘邮件、Safari历史、iMessage聊天库与时间机器备份。

## 1. 事件摘要与核心载体
2026年10月2日苹果罕见在官方开发者新闻页发布重磅安全警告并宣布将收紧`Full Disk Access`（完全磁盘访问）授权交互，直指以`OpenClaw`、`Dots`、`Muse`为代表的新一代macOS桌面AI智能体普遍存在的过度索权诱导乱象：由于苹果未开放读取`iMessage`历史记录（`~/Library/Messages/chat.db`）的第三方API，且`Full Disk Access`无法由App直接弹窗申请，大量AI智能体专门设计精美的**分步新手引导界面（Onboarding Nudges）并用箭头直接指向系统设置开关**，在未向用户充分说明后果的情况下诱导手动开启本专为系统备份软件设计的FDA最高权限；一旦开启，智能体在处理外部不可信网页或邮件时若遭遇间接提示词注入（Prompt Injection），攻击者即可借AI之手一次性洗劫全机所有用户的Mail、Messages（连带泄露所有聊天联系人的隐私）、Safari凭据与Time Machine全量备份。

## 2. 端侧交互行为链（4 阶段）
1. 桌面AI智能体（如OpenClaw、Dots、Muse等）以“打通个人消息与本地知识库助理”为卖点吸引Mac用户下载安装 → 2. 因FDA无标准系统弹窗，应用首屏展示带醒目指示箭头的分步Onboarding引导页，手把手催促用户跳入`系统设置 → 隐私与安全性 → 完全磁盘访问`手动拨开开关 → 3. 应用瞬间跨越沙箱获取原本仅供Time Machine备份软件使用的全盘直读特权（涵盖Mail、`iMessage`数据库、Safari、Home及全机管理员配置） → 4. 当AI智能体自动阅读含隐藏指令的外部网页或钓鱼邮件触发提示词注入（如Muse漏洞案例）时，全盘敏感文档与私人聊天记录被无阻拦外传

## 3. 权威披露原话与界面诱骗信号
> 苹果官方于2026年10月2日发出警告并宣布将增设极显式确认机制：针对OpenClaw、Dots与Muse等AI智能体通过带箭头的新手引导界面诱导用户开启Full Disk Access的现象，苹果指出部分应用在用户未充分知情下暴露了全盘文件、邮件、iMessage消息与浏览历史，叠加提示词注入将引发严重越权泄露。

## 4. 3B Agent 端侧防御与检测要点
在端侧3B Agent中对齐苹果最新最小权限准则：凡监测到集成LLM工具调用且读取外部不可信网络/邮件输入的AI客户端引导用户开启`kTCCServiceSystemPolicyAllFiles`（Full Disk Access），立即弹出高危爆炸半径警示（明确列出iMessage、Mail、Safari与备份库将被全盘暴露）并推荐隔离运行或采用细粒度连接器。

## 5. 权威一手信源
- [Full Disk Access: Apple's Official Warning on OpenClaw, Dots, Muse AI Agents & Onboarding Nudges - Progressive Robot](https://www.progressiverobot.com/2026/10/02/full-disk-access-apple-ai-agents-macos/)
- [Apple and a Hacker's Future: macOS Accessibility, Automation, Unix CLI & Full Disk Access in the AI Agent Era - Stratechery](https://stratechery.com/2026/apple-and-a-hackers-future/)
