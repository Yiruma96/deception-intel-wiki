---
title: "[APT] Earth Kasha针对日台印机构发送鱼叉诱饵文档与侧加载包植入LODEINFO及NOOPDOOR后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "日本 / 中国台湾 / 印度"
date: "2024-11"
hop: "Hop-70A"
ui_self_check: "日本与台湾地区公共机构及学术人员在打开鱼叉邮件投递的业务主题文档或压缩归档界面时，被审阅合作材料的话术诱导启用文档内容或双击运行伪装文件，触发DLL侧加载与MSBuild执行LODEINFO及NOOPDOOR后门。"
---

# [APT] Earth Kasha针对日台印机构发送鱼叉诱饵文档与侧加载包植入LODEINFO及NOOPDOOR后门案

## 0. §四.4 界面诱骗一句话自检
> 日本与台湾地区公共机构及学术人员在打开鱼叉邮件投递的业务主题文档或压缩归档界面时，被审阅合作材料的话术诱导启用文档内容或双击运行伪装文件，触发DLL侧加载与MSBuild执行LODEINFO及NOOPDOOR后门。

## 1. 事件摘要与核心载体
趋势科技披露Earth Kasha在2023至2024年升级针对日本、台湾及印度公共机构与学术界的鱼叉钓鱼行动，通过诱饵文档与压缩包诱导目标点击运行，利用Go加载器DLL侧加载及MSBuild可信工具在内存部署LODEINFO v0.7与新型NOOPDOOR后门。

## 2. 端侧交互行为链（4 阶段）
1. 向日台印公共机构与高校学者发送本土化业务与学术议题鱼叉钓鱼邮件 → 2. 诱导收件人在终端下载打开诱饵附件并触发宏或伪装组件执行 → 3. 调用合法程序DLL侧加载GOSICLOADER或借MSBuild加载XML载荷 → 4. 在内存中解密驻留LODEINFO与NOOPDOOR后门实施长期潜伏窃密

## 3. 权威披露原话与界面诱骗信号
> Earth Kasha has been known to have targeted public institutions and academics with spear-phishing emails since their emergence.

## 4. 3B Agent 端侧防御与检测要点
通过攻击面减少规则阻断Office与归档解压文件拉起MSBuild等开发编译工具，检测工作目录下异常签名宿主加载未签名Go编写DLL的行为。

## 5. 权威一手信源
- [Spot the Difference: Earth Kasha's New LODEINFO Campaign | Trend Micro](https://www.trendmicro.com/en/research/24/k/lodeinfo-campaign-of-earth-kasha.html)
