---
title: "[事件] Raspberry Robin利用外部驱动器伪装文件夹图标LNK快捷方式诱导双击加载木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-10"
hop: "Hop-69B"
ui_self_check: "受害者在插入外部U盘或挂载归档镜像后打开的资源管理器窗口中，将顶着驱动器或文件夹图标的Windows快捷方式误认为正常目录双击打开，触发系统安装程序远程拉取并执行蠕虫与勒索前置载荷。"
---

# [事件] Raspberry Robin利用外部驱动器伪装文件夹图标LNK快捷方式诱导双击加载木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在插入外部U盘或挂载归档镜像后打开的资源管理器窗口中，将顶着驱动器或文件夹图标的Windows快捷方式误认为正常目录双击打开，触发系统安装程序远程拉取并执行蠕虫与勒索前置载荷。

## 1. 事件摘要与核心载体
微软威胁情报披露Raspberry Robin蠕虫生态通过外部存储介质隐藏真实目录，在根目录仅展示伪装成文件夹或磁盘名称与图标的LNK快捷方式，诱导用户双击查看文件时后台调用msiexec拉取恶意DLL与FakeUpdates等后续载荷。

## 2. 端侧交互行为链（4 阶段）
1. 外部移动存储或归档包挂载后在资源管理器展示伪装文件夹图标的LNK文件 → 2. 用户误以为是正常目录而双击该快捷方式试图浏览文件 → 3. 快捷方式后台静默调用msiexec或cmd向外部节点拉取恶意DLL载荷 → 4. 修改RunOnce注册表持久化驻留并投递FakeUpdates与勒索前置组件

## 3. 权威披露原话与界面诱骗信号
> Signatures created to detect Raspberry Robin DLL samples on hosts infected by the publicly known LNK file spreading mechanism

## 4. 3B Agent 端侧防御与检测要点
在操作系统侧禁用外部移动介质自动运行并拦截来自可移动驱动器LNK快捷方式发起的msiexec远程URL包安装请求。

## 5. 权威一手信源
- [Raspberry Robin worm part of larger ecosystem facilitating pre-ransomware activity | Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2022/10/27/raspberry-robin-worm-part-of-larger-ecosystem-facilitating-pre-ransomware-activity/)
