---
title: "[事件] VNCSpy演进家族调用多模态大模型实时解析屏幕界面自动锁定最近任务卡片防清理常驻案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "中国香港与阿根廷"
date: "2026-02"
hop: "Hop-98A"
ui_self_check: "受害者侧载多阶段应用并批准无障碍权限后，无论使用的是哪个手机品牌定制系统，木马都能看懂当前“最近任务（Recents）”界面布局，自动模拟手势把自身应用卡片加上“小锁”钉死，防止机主一键清理后台。"
---

# [事件] VNCSpy演进家族调用多模态大模型实时解析屏幕界面自动锁定最近任务卡片防清理常驻案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载多阶段应用并批准无障碍权限后，无论使用的是哪个手机品牌定制系统，木马都能看懂当前“最近任务（Recents）”界面布局，自动模拟手势把自身应用卡片加上“小锁”钉死，防止机主一键清理后台。

## 1. 事件摘要与核心载体
ESET于2026年2月披露由早期香港样本`VNCSpy`升级演进（后在阿根廷广泛投放）的首款滥用生成式AI解决碎片化ROM持久化难题的安卓远控家族PromptSpy：由于各大安卓OEM厂商（三星、小米、vivo、荣耀、摩托罗拉等）对“最近任务列表（Recent Apps）卡片加锁防清理”的图标位置、长按菜单与下拉手势千差万别，传统硬编码无障碍脚本极易点错失效；该木马在诱导受害者开启AccessibilityService与VNC控屏权限后，直接截取当前系统最近任务界面发往Google Gemini多模态模型分析，由大模型返回针对当前品牌UI的精确分步点击/滑动指令，自动将恶意应用钉死在后台任务栈中免遭一键清理或系统回收。

## 2. 端侧交互行为链（4 阶段）
1. 通过多阶段加载器诱导目标安装伪装应用，并在初始化向导中引导开启AccessibilityService无障碍与屏幕投影VNC权限 → 2. 为解决不同安卓OEM品牌“最近任务卡片锁定防杀”UI交互差异巨大的痛点，自动唤起系统最近任务概览屏并截取画面 → 3. 将屏幕图像与界面元素发往生成式大模型Gemini请求视觉理解，获取适配当前ROM的精确“下拉/点击菜单/锁定应用”分步动作指令 → 4. 由无障碍引擎照单执行手势将自身永久钉死在最近任务列表，阻止用户滑除清理并全天候维持VNC远控在线

## 3. 权威披露原话与界面诱骗信号
> ESET研究报告指出，基于VNCSpy演进的多阶段安卓木马在获取无障碍权限后，专门调用Gemini生成式AI实时分析受害者手机当前屏幕布局，生成分步操作指令自动将恶意应用钉死（Pinned）在最近任务列表中，防止被用户或系统清理。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层严格限制第三方无障碍服务对系统桌面Launcher的`RecentsView`（最近任务卡片管理容器）执行自动化长按、下拉加锁（Pin/Lock Task）手势注入。

## 5. 权威一手信源
- [VNCSpy to PromptSpy: Android Threats Using GenAI to Pin Malicious Apps in Recent Apps List - ESET Research](https://www.eset.com/blog/en/research/promptspy-ushers-in-era-android-threats-using-genai/)
