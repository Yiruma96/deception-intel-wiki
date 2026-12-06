---
title: "[事件] HandBrake官方下载镜像站遭入侵替换木马化磁盘映像诱导输入系统密码植入OSX.Proton窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-05"
hop: "Hop-88A"
ui_self_check: "受害者从开源视频转码工具HandBrake下载镜像挂载磁盘映像打开时，弹出伪造缺失解码组件需更新的系统管理员密码框，输密后钥匙串与浏览器密码全量失窃。"
---

# [事件] HandBrake官方下载镜像站遭入侵替换木马化磁盘映像诱导输入系统密码植入OSX.Proton窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者从开源视频转码工具HandBrake下载镜像挂载磁盘映像打开时，弹出伪造缺失解码组件需更新的系统管理员密码框，输密后钥匙串与浏览器密码全量失窃。

## 1. 事件摘要与核心载体
攻击者入侵知名开源视频转码软件HandBrake官方下载镜像服务器，在五天窗口期内将HandBrake-1.0.7.dmg替换为植入OSX/Proton.B远程访问木马的磁盘映像；Mac用户下载打开后程序弹出伪造“需要安装额外视频组件”系统认证密码框，一旦输入本机管理员密码即释放activity_agent驻留LaunchAgents，完整导出macOS Keychain钥匙串、浏览器凭据与GPG密钥。

## 2. 端侧交互行为链（4 阶段）
1. 入侵HandBrake官方下载镜像服务器将正版视频转码磁盘映像替换为捆绑Proton木马版本 → 2. 用户挂载磁盘映像启动应用时弹出伪造安装必要视频框架的系统密码认证弹窗 → 3. 捕获用户输入的管理员密码后在Library目录释放fr.handbrake.activity_agent持久化项 → 4. 提权导出OSX Keychain全量钥匙串密码库、1Password数据与浏览器登录会话回传远控端

## 3. 权威披露原话与界面诱骗信号
> HandBrake was briefly distributed on macOS with the OSX/Proton.B trojan backdoor due to a compromised mirror, prompting users for credentials to persist via fr.handbrake.activity_agent.plist and exfiltrate OSX KeyChain and browser password stores.

## 4. 3B Agent 端侧防御与检测要点
通过SG校验开源应用下载包的SHA256官方签名摘要，并结合HSDR拦截视频转码应用启动时弹窗索取root密码导出~/Library/Keychains数据库的行为。

## 5. 权威一手信源
- [HandBrake OSX/Proton.B Trojan Backdoor Technical Advisory](https://www.tenable.com/plugins/nessus/100128)
