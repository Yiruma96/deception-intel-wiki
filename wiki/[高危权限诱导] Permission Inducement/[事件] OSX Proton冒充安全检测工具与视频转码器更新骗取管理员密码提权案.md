---
title: "[事件] OSX Proton冒充安全检测工具与视频转码器更新骗取管理员密码提权案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-11"
hop: "Hop-84A"
ui_self_check: "受害者在高仿系统原生授权样式的自定义密码窗口中，被安装附加视频编解码器或运行安全恶意软件检测工具的话术诱导，输入了管理员账户密码并授予最高系统提权。"
---

# [事件] OSX Proton冒充安全检测工具与视频转码器更新骗取管理员密码提权案

## 0. §四.4 界面诱骗一句话自检
> 受害者在高仿系统原生授权样式的自定义密码窗口中，被安装附加视频编解码器或运行安全恶意软件检测工具的话术诱导，输入了管理员账户密码并授予最高系统提权。

## 1. 事件摘要与核心载体
OSX Proton篡改视频转码器镜像并仿冒安全博客分发假专杀工具，运行后弹出高仿原生授权框索要编解码器安装权限，骗取管理员密码以解密钥匙串与密码金库。

## 2. 端侧交互行为链（4 阶段）
1. 搭建仿冒安全博客或劫持软件下载源投递带签名的伪装安装包 → 2. 诱导用户运行后弹出高仿原生样式的附加组件安装授权密码框 → 3. 骗取并验证管理员明文密码获取最高系统控制权限 → 4. 篡改权限配置持久化并打包窃取系统钥匙串与密码管理器金库

## 3. 权威披露原话与界面诱骗信号
> Since the malware has phished the user's password, the hackers will be able to decrypt the keychain files at a minimum.

## 4. 3B Agent 端侧防御与检测要点
核验特权认证窗口是否由系统原生安全框架唤起，拦截第三方应用自绘密码框及篡改授权配置行为。

## 5. 权威一手信源
- [Proton spreading through fake Symantec blog - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2017/11/osx-proton-spreading-through-fake-symantec-blog)
- [Proton B: A brief analysis, at 6 miles up - Objective-See](https://objective-see.org/blog/blog_0x1F.html)
