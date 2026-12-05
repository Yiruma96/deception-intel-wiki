---
title: "[事件] 伪造在线文档预览与人机验证弹窗诱导运行mshta加载伪装音频木马"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球企业办公终端"
date: "2026-06"
ui_self_check: "受害者在伪造在线文档加载页与高仿CAPTCHA人机验证浮层界面，被“查阅文档需完成真人验证或更新组件”分步提示欺骗，打开运行框粘贴执行拉取伪装音频后缀脚本的mshta命令。"
tags:
  - "Hop-53A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 伪造在线文档预览与人机验证弹窗诱导运行mshta加载伪装音频木马

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪造在线文档加载页与高仿CAPTCHA人机验证浮层界面，被“查阅文档需完成真人验证或更新组件”分步提示欺骗，打开运行框粘贴执行拉取伪装音频后缀脚本的mshta命令。

## 1. 事件摘要与核心载体
HP Wolf Security《Threat Insights Report》披露文档预览与 ClickFix 复合诱骗链：在精心伪造的文档查阅站弹出带品牌动画的 CAPTCHA 验证框，将指向伪装 `.aif`/`.wav` 音频扩展名远程 HTA 脚本的 `mshta` 命令写入剪贴板诱导粘贴执行，经白程序 Python 3.11 侧加载激活 Amatera Stealer 与 NetSupport RAT。

## 2. 端侧交互行为链（4 阶段）
1. 借财税文档邮件或模糊预览 PDF 将员工导向伪造在线文档验证网页 → 2. 弹出带交互动画的高仿 CAPTCHA 验证框暗写剪贴板并给出按键执行步骤 → 3. 受害者打开运行窗口粘贴执行 `mshta` 命令解析伪装 `.aif` 后缀的远程 HTA 脚本 → 4. 触发 PowerShell 与合法 Python 主程序侧加载恶意 DLL 激活窃密与远控。

## 3. 权威披露原话与界面诱骗信号
> Attackers behind ClickFix malware campaigns disguised malware as audio files to evade detection. Victims are guided through realistic CAPTCHA prompts on well-designed fake websites.

## 4. 3B Agent 端侧防御与检测要点
隔离外源 PDF 跳转网页剪贴板写入权限；端侧严禁 Explorer/Run 调用 `mshta.exe` 请求公网非标准音频后缀 URL，监控合法签名 Python 侧加载未签名 DLL。

## 5. 权威一手信源
- [HP Wolf Security: Threat Insights Report June 2026](https://threatresearch.ext.hp.com/hp-wolf-security-threat-insights-report-june-2026/)
