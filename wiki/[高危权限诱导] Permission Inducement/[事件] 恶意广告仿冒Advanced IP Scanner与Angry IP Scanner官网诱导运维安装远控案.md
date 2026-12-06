---
title: "[事件] 恶意广告仿冒Advanced IP Scanner与Angry IP Scanner官网诱导运维安装远控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-12"
hop: "Hop-69B"
ui_self_check: "企业运维人员在搜索局域网扫描工具时点击搜索广告进入高仿官网，点击下载按钮获取并双击运行捆绑正版程序的伪造安装器，在前台正常使用扫描工具的同时于企业内网植入远控木马。"
---

# [事件] 恶意广告仿冒Advanced IP Scanner与Angry IP Scanner官网诱导运维安装远控案

## 0. §四.4 界面诱骗一句话自检
> 企业运维人员在搜索局域网扫描工具时点击搜索广告进入高仿官网，点击下载按钮获取并双击运行捆绑正版程序的伪造安装器，在前台正常使用扫描工具的同时于企业内网植入远控木马。

## 1. 事件摘要与核心载体
勒索软件附属团伙针对IT管理员高频使用的Advanced IP Scanner与Angry IP Scanner投放恶意搜索广告，导向拼写近似的仿冒下载站，诱骗下载运行捆绑正版界面的EXE或MSI安装包，在域主机后台加载远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 运维人员检索局域网扫描工具点击置顶恶意搜索广告 → 2. 跳转仿冒工具官网诱导点击下载捆绑式安装程序 → 3. 双击运行安装器并在前台展示正版扫描软件界面掩护 → 4. 识别域内主机环境并静默加载远控木马建立内网横向通道

## 3. 权威披露原话与界面诱骗信号
> observed several incidents stemming from a malvertising campaign distributing a trojanized version of the Advanced IP Scanner installer

## 4. 3B Agent 端侧防御与检测要点
严禁运维人员在生产终端直接通过外部搜索下载网络诊断工具，统一收口至企业签名校验的内部软件仓库。

## 5. 权威一手信源
- [Former DarkSide ransomware affiliate distributing trojanized installers via malvertising - ConnectWise](https://www.connectwise.com/blog/former-darkside-ransomware-affiliate-distributing-trojanized-installers-via-malvertising)
- [DarkGate reloaded via malvertising and SEO poisoning campaigns - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2023/08/darkgate-reloaded-via-malvertising-campaigns)
