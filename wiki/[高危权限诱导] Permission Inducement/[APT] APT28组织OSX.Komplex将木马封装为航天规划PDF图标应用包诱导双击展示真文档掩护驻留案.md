---
title: "[APT] APT28组织OSX.Komplex将木马封装为航天规划PDF图标应用包诱导双击展示真文档掩护驻留案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与北美"
date: "2016-09"
hop: "Hop-86A"
ui_self_check: "航空航天领域目标收到邮件附件解压看到酷似PDF文档图标的俄罗斯航天规划文件，双击打开后系统Preview正常展示17页真实PDF报告而后台已植入远控。"
---

# [APT] APT28组织OSX.Komplex将木马封装为航天规划PDF图标应用包诱导双击展示真文档掩护驻留案

## 0. §四.4 界面诱骗一句话自检
> 航空航天领域目标收到邮件附件解压看到酷似PDF文档图标的俄罗斯航天规划文件，双击打开后系统Preview正常展示17页真实PDF报告而后台已植入远控。

## 1. 事件摘要与核心载体
Palo Alto Unit 42披露Sofacy（APT28）针对macOS航空航天人员投递OSX.Komplex木马，将Mach-O绑定加载器封装成带自定义PDF文档图标的Roskosmos_2015-2025应用捆绑包；目标误以为是普通PDF报告双击打开后，程序立即调用系统Preview展示真实的俄罗斯联邦航天局十年规划PDF文档消除怀疑，同时在隐藏目录释放核心载荷写入LaunchAgents持久化。

## 2. 端侧交互行为链（4 阶段）
1. 鱼叉邮件投递内含顶着自定义PDF文档图标的Roskosmos航天报告应用捆绑包 → 2. 目标误认其为普通PDF研究报告双击触发捆绑包内Mach-O Binder主程序执行 → 3. 前台立即写出并调用macOS原生预览程序打开真实的17页航天规划PDF诱饵文档 → 4. 后台在临时与库目录释放二阶段木马注册com.apple.update.plist启动项建立加密远控

## 3. 权威披露原话与界面诱骗信号
> Komplex is a Trojan that the Sofacy group created to compromise individuals using OS X devices, leading with a binder component that is responsible for saving a second payload and opening a decoy PDF document to the system.

## 4. 3B Agent 端侧防御与检测要点
利用SG + page-tagger检测Finder归档解压目录中使用PDF或Office文档图标伪装的.app应用捆绑包，并在用户双击前提示真实可执行文件类型。

## 5. 权威一手信源
- [Sofacy's 'Komplex' OS X Trojan Technical Analysis](https://unit42.paloaltonetworks.com/unit42-sofacys-komplex-os-x-trojan/)
