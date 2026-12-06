---
title: "[APT] BlueNoroff组织利用投资招聘话术诱导加密企业工程师运行ObjCShellz远程终端载荷案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "日本与美国及全球"
date: "2023-11"
hop: "Hop-84B"
ui_self_check: "受害者在社工沟通引导下的本地文件执行与权限确认界面中，被风险投资尽调或高薪技术测试话术诱导手动运行临时自签名开发测试程序并授予终端命令执行权限。"
---

# [APT] BlueNoroff组织利用投资招聘话术诱导加密企业工程师运行ObjCShellz远程终端载荷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在社工沟通引导下的本地文件执行与权限确认界面中，被风险投资尽调或高薪技术测试话术诱导手动运行临时自签名开发测试程序并授予终端命令执行权限。

## 1. 事件摘要与核心载体
朝鲜BlueNoroff组织冒充投资人或猎头接触加密企业工程师，利用社工话术诱导手动执行临时签名的伪装工具并授予终端权限，回连仿冒域名执行远程命令。

## 2. 端侧交互行为链（4 阶段）
1. 冒充创投机构或猎头接触加密资产企业工程师建立多轮社工信任 → 2. 投递多阶段诱饵引导目标手动执行临时自签名的通用架构载荷 → 3. 驻留主事件循环采集系统版本信息并拼接仿冒知名加密平台的域名 → 4. 定时发送加密请求拉取远端指令并调用系统接口提供交互式远程控制

## 3. 权威披露原话与界面诱骗信号
> In this campaign, the actor reaches out to a target claiming to be interested in partnering with or offering them something beneficial under the guise of an investor or head hunter.

## 4. 3B Agent 端侧防御与检测要点
对临时自签名通用二进制文件的网络连接与系统命令调用实施行为管控，结合仿冒行业域名的周期性信标识别远控。

## 5. 权威一手信源
- [BlueNoroff strikes again with new macOS malware - Jamf Threat Labs](https://www.jamf.com/blog/bluenoroff-strikes-again-with-new-macos-malware/)
