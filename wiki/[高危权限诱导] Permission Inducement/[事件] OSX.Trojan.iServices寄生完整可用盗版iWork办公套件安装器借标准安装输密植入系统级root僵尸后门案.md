---
title: "[事件] OSX.Trojan.iServices寄生完整可用盗版iWork办公套件安装器借标准安装输密植入系统级root僵尸后门案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2009-01"
hop: "Hop-94B"
ui_self_check: "逾两万名Mac用户从种子站下载功能完全正常的Apple iWork办公套件安装包，在原生安装向导按常规提示输入管理员密码完成安装后，本属于苹果系统保留区的StartupItems目录被静默写入root权限远控木马。"
---

# [事件] OSX.Trojan.iServices寄生完整可用盗版iWork办公套件安装器借标准安装输密植入系统级root僵尸后门案

## 0. §四.4 界面诱骗一句话自检
> 逾两万名Mac用户从种子站下载功能完全正常的Apple iWork办公套件安装包，在原生安装向导按常规提示输入管理员密码完成安装后，本属于苹果系统保留区的StartupItems目录被静默写入root权限远控木马。

## 1. 事件摘要与核心载体
Intego披露早期轰动苹果生态的供应链重打包诱骗样本OSX.Trojan.iServices.A：攻击者将完全真实可用的Apple iWork 09办公套件安装器额外塞入一个名为iWorkServices.pkg的隐藏子包投放BT站点（短时间内超2万人下载）；由于安装大型办公套件请求管理员密码完全符合用户预期，受害者在安装器弹出标准密码框时毫不犹豫输入密码，使恶意子包直接以root最高权限安装进苹果系统级自启目录`/System/Library/StartupItems/iWorkServices`并连入DDoS与远控僵尸网络。

## 2. 端侧交互行为链（4 阶段）
1. 在BT共享站点投放包含真实完整办公功能但额外夹带iWorkServices.pkg的盗版iWork安装器 → 2. 用户启动标准macOS安装流程并在系统弹出的管理员密码验证框中放心输入密码 → 3. 隐藏子包借合法授予的root安装上下文将后门写入系统保留区/System/Library/StartupItems/ → 4. 开机以root读写执行最高权限自动连接远端C2拉取二阶段模块并受控发起分布式攻击

## 3. 权威披露原话与界面诱骗信号
> Intego安全警报指出，夹带在完整可用盗版iWork安装器内的iWorkServices.pkg直接借用用户开始安装时输入的管理员密码，在苹果保留的/System/Library/StartupItems目录植入root级开机自启后门。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在PKG安装前逐一校验复合安装包（Metapackage）内所有子`.pkg`与脚本的Apple官方证书链一致性，严防未签名子包搭便车共享同一次管理员密码提权上下文。

## 5. 权威一手信源
- [Mac Trojan Horse OSX.Trojan.iServices.A Found in Pirated Apple iWork Installer - Intego](https://www.intego.com/mac-security-blog/mac-trojan-horse-osxtrojaniservicesa-found-in-pirated-apple-iwork-09/)
