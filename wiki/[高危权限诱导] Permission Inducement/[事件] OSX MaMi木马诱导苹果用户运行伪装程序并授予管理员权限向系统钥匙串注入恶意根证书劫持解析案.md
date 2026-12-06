---
title: "[事件] OSX MaMi木马诱导苹果用户运行伪装程序并授予管理员权限向系统钥匙串注入恶意根证书劫持解析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-01"
hop: "Hop-82B"
ui_self_check: "受害者在虚假安全警告弹窗或诱饵安装界面中，被诱导运行伪装安装程序并在权限弹窗中输入管理员凭据，致使木马将流氓根证书写入系统钥匙串并持久化篡改网络域名解析地址。"
---

# [事件] OSX MaMi木马诱导苹果用户运行伪装程序并授予管理员权限向系统钥匙串注入恶意根证书劫持解析案

## 0. §四.4 界面诱骗一句话自检
> 受害者在虚假安全警告弹窗或诱饵安装界面中，被诱导运行伪装安装程序并在权限弹窗中输入管理员凭据，致使木马将流氓根证书写入系统钥匙串并持久化篡改网络域名解析地址。

## 1. 事件摘要与核心载体
OSX MaMi木马通过网页虚假安全警报与社工诱饵诱导苹果用户下载运行伪装程序并授予管理员权限，静默往系统级钥匙串添加受信任恶意根证书并锁定恶意域名解析服务器。

## 2. 端侧交互行为链（4 阶段）
1. 网页伪造安全提示诱导用户下载并打开伪装修复程序 → 2. 程序请求管理员权限诱导受害者完成提权授权 → 3. 静默向系统钥匙串注入受信任的第三方恶意根证书 → 4. 持久篡改网络配置中的域名解析服务器劫持加密访问流量

## 3. 权威披露原话与界面诱骗信号
> Additionally, it installed a new trusted root certificate in the keychain

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应持续审计系统钥匙串新增根证书与网络解析配置变更的因果链，发现未知进程联动修改两项核心信任配置时立即回滚告警。

## 5. 权威一手信源
- [Analyzing a New macOS DNS Hijacker: OSX/MaMi - Objective-See](https://objective-see.org/blog/blog_0x26.html)
- [The state of Mac malware - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2018/03/the-state-of-mac-malware)
