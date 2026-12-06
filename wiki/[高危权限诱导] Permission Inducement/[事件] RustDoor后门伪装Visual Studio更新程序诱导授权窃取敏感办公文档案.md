---
title: "[事件] RustDoor后门伪装Visual Studio更新程序诱导授权窃取敏感办公文档案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-02"
hop: "Hop-82A"
ui_self_check: "受害者在伪装成开发工具更新器的密码弹窗与目录访问授权界面，被必装组件更新需验证身份的话术欺骗，诱导输入管理员密码并授予桌面与文稿目录读取权限。"
---

# [事件] RustDoor后门伪装Visual Studio更新程序诱导授权窃取敏感办公文档案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成开发工具更新器的密码弹窗与目录访问授权界面，被必装组件更新需验证身份的话术欺骗，诱导输入管理员密码并授予桌面与文稿目录读取权限。

## 1. 事件摘要与核心载体
RustDoor后门伪装Visual Studio必装更新器，诱导运行裸二进制并在定制伪装弹窗输入管理员密码与授权目录访问，批量窃取敏感办公文档。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪装开发工具更新器或展示保密协议诱饵文档掩护执行 → 2. 根据内置配置冒充合法软件弹出定制化对话框骗取管理员密码 → 3. 写入启动代理与程序坞持久化项并获取桌面与文稿目录访问权 → 4. 调用内嵌脚本按后缀搜刮办公文档、密钥证书与备忘录打包回传

## 3. 权威披露原话与界面诱骗信号
> The configuration options seem to include a list of applications to be impersonated, with the purpose of spoofing the administrator password using a dialog, customized with different messages

## 4. 3B Agent 端侧防御与检测要点
校验开发工具更新进程的数字签名团队标识，阻断无父包裸二进制调用脚本批量枚举打包文稿目录。

## 5. 权威一手信源
- [New macOS Backdoor Written in Rust Shows Possible Link with Windows Ransomware Group - Bitdefender](https://www.bitdefender.com/en-au/blog/labs/new-macos-backdoor-written-in-rust-shows-possible-link-with-windows-ransomware-group)
- [RustDoor and Koi Stealer for macOS Used by North Korea-Linked Threat Actor to Target the Cryptocurrency Sector - Unit 42](https://unit42.paloaltonetworks.com/macos-malware-targets-crypto-sector/)
