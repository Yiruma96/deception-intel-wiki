---
title: "[事件] OBTS v8剖析macOS公证干净Swift加载器（Odyssey等）与Docker Desktop黑盒隔离免弹窗规避Gatekeeper及XProtect窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-10"
hop: "Hop-123B"
ui_self_check: "新型macOS窃密木马（如Odyssey）将不含明显恶意特征的Swift下载器提交Apple完成签名与公证以零警告穿过Gatekeeper/XProtect，或借本机已装Docker Desktop在无用户弹窗下隐蔽窃取钥匙串与SSH密钥并自清理痕迹。"
---

# [事件] OBTS v8剖析macOS公证干净Swift加载器（Odyssey等）与Docker Desktop黑盒隔离免弹窗规避Gatekeeper及XProtect窃密案

## 0. §四.4 界面诱骗一句话自检
> 新型macOS窃密木马（如Odyssey）将不含明显恶意特征的Swift下载器提交Apple完成签名与公证以零警告穿过Gatekeeper/XProtect，或借本机已装Docker Desktop在无用户弹窗下隐蔽窃取钥匙串与SSH密钥并自清理痕迹。

## 1. 事件摘要与核心载体
Objective by the Sea v8演讲《This is BYOB: Bring your own Blackbox Isolated Defense Evasion on macOS》系统剖析两类绕过macOS传统防线的前沿规避手法：第一，如Odyssey等新型窃密木马采用“无显性恶意代码”的极简Swift下载加载器，顺利通过Apple官方签名与公证（Notarization）审查，从而无视Gatekeeper与XProtect拦截落地后再动态拉取执行窃密载荷；第二，利用开发者Mac普遍安装的Docker Desktop（即便未启动运行）构建隔离黑盒执行环境，在零用户授权弹窗干扰下高速收割钥匙串、SSH密钥与机密文件并在完成后彻底清理痕迹。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者编写不含静态恶意特征的极简Swift加载器并通过Apple开发者签名与公证审查 → 2. 诱导macOS用户运行已公证载荷，零警告穿透Gatekeeper与XProtect静态检测 → 3. 动态拉取二阶段载荷或借本机已装Docker Desktop黑盒环境规避端侧行为监测且不触发用户弹窗 → 4. 高速打包窃取钥匙串、SSH密钥与敏感文档后自清理落盘痕迹以对抗事后取证

## 3. 权威披露核心信号与界面诱骗机制
> 已获Apple签名公证的极简Swift加载器与借道Docker Desktop黑盒隔离执行，使macOS窃密载荷得以零弹窗穿透Gatekeeper与XProtect并抹除取证痕迹。

## 4. 3B Agent 端侧防御与检测要点
端侧SG + HSDR不应过度信任Apple公证状态，需对已公证极简Swift下载器首次外联拉取二阶段可执行载荷及非交互脚本静默拉起Docker挂载宿主敏感目录（~/.ssh、~/Library/Keychains）的行为实施严密拦截。

## 5. 权威一手信源
- [This is BYOB: Bring your own Blackbox Isolated Defense Evasion on MacOS - OBTS v8](https://objectivebythesea.org/v8/talks/OBTS_v8_cWilhoit.pdf)
