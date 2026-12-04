---
title: "[事件] SecTopRAT借ClickFix剪贴板诱骗与隐藏桌面窃取资产"
schema_version: "2.2"
hop: "Hop-33B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球"
date: "2025-04"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-33B"
  - "RealWorldCase"
---

# [事件] SecTopRAT借ClickFix剪贴板诱骗与隐藏桌面窃取资产

## 1. 事件摘要与核心载体
Elastic Security Labs 披露远控窃密木马 SecTopRAT（ArechClient2）采用 ClickFix 剪贴板诱骗结合 GHOSTPULSE/HijackLoader 隐蔽加载链，感染后创建隐藏桌面会话在受害者无感知情况下盗取浏览器凭证与加密钱包。

## 2. 端侧交互行为链（4 阶段）
1. 伪造文档查看错误或人机验证弹窗，将恶意命令悄悄写入剪贴板 → 2. 诱导用户按步骤打开运行框粘贴执行触发多阶段加载器 → 3. 内存解包运行 SecTopRAT 并创建不可见隐藏桌面 → 4. 在后台操控浏览器直接窃取已登录金融与加密资产。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字验证弹窗文本（属典型 ClickFix 粘贴执行诱导）。

## 4. 3B Agent 端侧防御与检测要点
端侧阻断剪贴板恶意命令行自动注入与隐藏桌面创建；3B Agent 对要求手动粘贴运行未知脚本的网页弹窗实时高危拦截。

## 5. 权威一手信源
- [Elastic Security Labs: SecTopRAT (ArechClient2) Analysis](https://www.elastic.co/security-labs/threat-command/a-wretch-client)
