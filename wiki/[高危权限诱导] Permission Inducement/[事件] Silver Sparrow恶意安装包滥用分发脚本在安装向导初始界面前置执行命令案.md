---
title: "[事件] Silver Sparrow恶意安装包滥用分发脚本在安装向导初始界面前置执行命令案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-02"
hop: "Hop-84B"
ui_self_check: "受害者在刚刚双击打开图形化系统安装向导的首个提示弹窗中，被允许运行程序以确定该更新软件能否正常安装的系统提示诱导点击继续并触发前置恶意脚本。"
---

# [事件] Silver Sparrow恶意安装包滥用分发脚本在安装向导初始界面前置执行命令案

## 0. §四.4 界面诱骗一句话自检
> 受害者在刚刚双击打开图形化系统安装向导的首个提示弹窗中，被允许运行程序以确定该更新软件能否正常安装的系统提示诱导点击继续并触发前置恶意脚本。

## 1. 事件摘要与核心载体
适配苹果自研芯片的Silver Sparrow伪装更新安装包，利用向导分发脚本在用户刚点击允许安装前环境检查时即提前执行命令并注册持久化代理。

## 2. 端侧交互行为链（4 阶段）
1. 恶意推广渠道诱导用户下载伪装系统更新的安装包 → 2. 用户点开图形化安装向导触发安装前环境检查提示 → 3. 点击继续瞬间借分发定义脚本调用系统接口派生命令行进程 → 4. 赶在正式安装步骤前写入定时启动代理并周期性回连云端

## 3. 权威披露原话与界面诱骗信号
> In order of appearance, the first novel and noteworthy thing about Silver Sparrow is that its installer packages leverage the macOS Installer JavaScript API to execute suspicious commands.

## 4. 3B Agent 端侧防御与检测要点
审计图形化安装器父进程异常派生命令行解释器的行为，结合启动代理目录变更检测前置脚本驻留。

## 5. 权威一手信源
- [Clipping Silver Sparrow's wings: Outing macOS malware before it takes flight - Red Canary](https://redcanary.com/blog/threat-intelligence/clipping-silver-sparrows-wings/)
- [The mystery of the Silver Sparrow Mac malware - Malwarebytes](https://www.malwarebytes.com/blog/news/2021/02/the-mystery-of-the-silver-sparrow-mac-malware)
