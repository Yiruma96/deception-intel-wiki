---
title: "[事件] Objective-See逆向剖析macOS 26.4原生ClickFix粘贴防护与BlockBlock拦截⌘+V终端粘贴阻断Infiniti Stealer案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-120B"
ui_self_check: "针对黑产借Google搜索与LLM结果投放ClickFix页面诱导macOS用户在终端按⌘+V粘贴命令以彻底绕过Gatekeeper与公证检查的手法，Apple在macOS 26.4加入原生粘贴防护，Objective-See则开源了在⌘+V瞬间拦截Infiniti Stealer的边界防线。"
---

# [事件] Objective-See逆向剖析macOS 26.4原生ClickFix粘贴防护与BlockBlock拦截⌘+V终端粘贴阻断Infiniti Stealer案

## 0. §四.4 界面诱骗一句话自检
> 针对黑产借Google搜索与LLM结果投放ClickFix页面诱导macOS用户在终端按⌘+V粘贴命令以彻底绕过Gatekeeper与公证检查的手法，Apple在macOS 26.4加入原生粘贴防护，Objective-See则开源了在⌘+V瞬间拦截Infiniti Stealer的边界防线。

## 1. 事件摘要与核心载体
Objective-See创始人Patrick Wardle于2026年3月31日发布深度逆向文章《No Paste for You!》，系统剖析Apple在macOS 26.4中首次引入的系统级ClickFix粘贴防护机制及开源工具BlockBlock的轻量级执行边界拦截方案：面对ClickFix（诱导用户复制命令粘贴至Terminal执行以零漏洞绕过Gatekeeper与Apple公证检查，甚至已渗透至Google搜索与LLM回答结果）的爆发，BlockBlock通过NSEvent.addGlobalMonitorForEventsMatchingMask监测终端内的⌘+V快捷键粘贴事件并核查剪贴板高危命令，实战成功拦截包括新型Infiniti Stealer在内的多起在野macOS窃密攻击。

## 2. 端侧交互行为链（4 阶段）
1. 黑产借中毒搜索结果、恶意广告或钓鱼页渲染ClickFix话术，诱骗macOS用户复制恶意终端命令 → 2. 诱导用户打开Terminal并按下⌘+V粘贴执行，从而完全绕过Gatekeeper与Apple公证校验 → 3. 端侧防护（macOS 26.4原生机制或BlockBlock全局NSEvent键盘监听）在⌘+V粘贴落入终端瞬间截获并审计剪贴板内容 → 4. 识别curl/bash管道执行等窃密特征（如Infiniti Stealer）并在命令回车落地前即时弹窗阻断

## 3. 权威披露核心信号与界面诱骗机制
> ClickFix通过诱导macOS用户在终端粘贴命令直接穿透Gatekeeper与公证防线，macOS 26.4原生防护与BlockBlock在⌘+V粘贴边界干预已成功阻断Infiniti Stealer等新变种。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与3B Agent应在macOS粘贴进入Terminal/iTerm等Shell窗口的瞬间对剪贴板实施“来源网页+高危下载执行管道”联合打标，实现执行前零窗口拦截。

## 5. 权威一手信源
- [No Paste for You! - Objective-See's Blog](https://objective-see.org/blog/blog_0x87.html)
