---
title: "[事件] Zoom早期macOS安装器滥用preinstall脚本免确认直装应用并弹拼写错误伪System密码框提权实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-03"
hop: "Hop-90B"
ui_self_check: "用户在macOS双击打开早期Zoom安装包尚未点击最终安装按钮时，程序已通过preinstall前置脚本悄悄解压进Applications目录，并对普通标准用户弹出自称“System”需要权限的误导性密码框索取root特权。"
---

# [事件] Zoom早期macOS安装器滥用preinstall脚本免确认直装应用并弹拼写错误伪System密码框提权实证

## 0. §四.4 界面诱骗一句话自检
> 用户在macOS双击打开早期Zoom安装包尚未点击最终安装按钮时，程序已通过preinstall前置脚本悄悄解压进Applications目录，并对普通标准用户弹出自称“System”需要权限的误导性密码框索取root特权。

## 1. 事件摘要与核心载体
安全研究员Felix Seele与Objective-See（Patrick Wardle）剖析早期Zoom macOS安装器饱受诟病的灰产化诱导提权模式（后迅速修复）：其PKG安装包滥用preinstall前置脚本内置7zip，在用户还未点击向导“安装”确认按钮前即直接将应用解压写入/Applications；若当前用户非管理员，更通过含拼写错误的辅助工具zoomAutenticationTool调用废弃API弹出将自身名称伪造成“System”的root密码认证框诱导授权（且引发本地root提权漏洞）。

## 2. 端侧交互行为链（4 阶段）
1. 用户双击运行PKG安装向导包进入欢迎页尚未点击最终同意安装按钮 → 2. 安装包内置preinstall脚本提前抢跑调用7zip直接将客户端静默解包写入/Applications → 3. 在非管理员账户下调用zoomAutenticationTool与AuthorizationExecuteWithPrivileges接口 → 4. 弹出显示“System想要进行更改”的高误导性系统密码框诱导输入管理员凭据获取root特权

## 3. 权威披露原话与界面诱骗信号
> Zoom's macOS installer abused preinstallation scripts to unpack the app to /Applications without the user ever clicking install, and spawned a highly misleading password prompt identifying itself literally as 'System' via zoomAutenticationTool to gain root privileges.

## 4. 3B Agent 端侧防御与检测要点
端侧SG应严格审计第三方PKG安装包preinstall脚本越过用户向导确认直接写入/Applications及可执行二进制自我命名为“System”调用提权对话框的欺骗模式。

## 5. 权威一手信源
- [Uncovering Local Privilege Escalation and Misleading 'System' Prompt in Zoom's macOS Installer](https://objective-see.org/blog/blog_0x56.html)
