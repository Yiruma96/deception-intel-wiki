---
title: "[事件] MALET与Katalina大规模macOS恶意软件实证揭示1628例osascript假系统设置弹窗与吊销证书xattr拆盾规律案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（数万份macOS样本统计基线）"
date: "2026-11"
hop: "Hop-101B"
ui_self_check: "Mac用户运行伪装应用时屏幕弹出标题为“System Preferences”、带黄色警告图标并提示“MacOS wants to access System Preferences”的输入框诱导填入密码，同时后台调用xattr剥离隔离标记，即便样本携带的开发者证书中有28.4%已被吊销仍能借拆盾落地驻留。"
---

# [事件] MALET与Katalina大规模macOS恶意软件实证揭示1628例osascript假系统设置弹窗与吊销证书xattr拆盾规律案

## 0. §四.4 界面诱骗一句话自检
> Mac用户运行伪装应用时屏幕弹出标题为“System Preferences”、带黄色警告图标并提示“MacOS wants to access System Preferences”的输入框诱导填入密码，同时后台调用xattr剥离隔离标记，即便样本携带的开发者证书中有28.4%已被吊销仍能借拆盾落地驻留。

## 1. 事件摘要与核心载体
学术界在2026年11月发布的macOS大规模恶意软件数据集与静态分析研究`MALET & Katalina`（arXiv:2611.31949）系统量化了当代Mac端高危权限诱导与防线绕过的规模化特征：在全量样本库中，高达`1,628`份（占比3.63%，集中于AMOS与Banshee等窃密变种）通过`osascript -e`内联执行AppleScript指令弹出伪造系统授权框，高频标准话术为`display dialog "MacOS wants to access System Preferences" with title "System Preferences" with icon caution default answer "" with hidden answer`；同时研究发现CA签名恶意样本中`28.4%`（816份）在分析时证书已被苹果吊销，黑产因此普遍结合系统自带`xattr`工具移除`com.apple.quarantine`扩展隔离属性绕过Gatekeeper拦截并写入LaunchAgents开机驻留。

## 2. 端侧交互行为链（4 阶段）
1. 利用短期有效或已吊销CA证书（占签名样本28.4%）结合社工引导与`xattr`命令行工具清除下载文件quarantine隔离标记绕过Gatekeeper → 2. 恶意二进制或脚本拉起`/usr/bin/osascript -e`内联AppleScript执行环境 → 3. 在桌面弹出标题伪装为`System Preferences`、挂载`caution`系统警告图标并声称`MacOS wants to access System Preferences`的隐藏输入密码框 → 4. 捕获用户输入的明文开机密码解锁钥匙串凭据，并在`~/Library/LaunchAgents`写入plist实现跨重启持久化

## 3. 权威披露原话与界面诱骗信号
> MALET与Katalina大规模macOS样本实证研究统计发现，1,628份恶意样本调用osascript -e弹出伪装“System Preferences”的系统密码框窃取口令，且28.4%的CA签名样本证书已被吊销，广泛依赖xattr剥离quarantine隔离属性配合LaunchAgent驻留。

## 4. 3B Agent 端侧防御与检测要点
将`MALET`统计揭示的`osascript -e`内联`display dialog` + `System Preferences / System Settings`标题伪装 + `with hidden answer`设为HSDR硬阻断规则，并对证书吊销或无签名进程调用`xattr`篡改隔离扩展属性实施强拦截。

## 5. 权威一手信源
- [MALET & Katalina: A Large-Scale Dataset and Static Analysis of macOS Malware (1,628 osascript Samples & xattr Bypass) - arXiv](https://arxiv.org/html/2611.31949)
