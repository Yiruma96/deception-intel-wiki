---
title: "[事件] OSX.Pirrit伪装软件更新包诱导输入Mac管理员密码获取root权限篡改网络代理配置向所有网页注入脚本案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（兼容Intel与M1）"
date: "2016-07"
hop: "Hop-93B"
ui_self_check: "Mac用户运行伪装播放器或组件更新的安装器并按提示输入管理员开机密码后，系统被写入随机命名的root级开机守护进程与本地网络代理劫持规则，无法常规卸载且打开任意网站均被强插弹窗脚本。"
---

# [事件] OSX.Pirrit伪装软件更新包诱导输入Mac管理员密码获取root权限篡改网络代理配置向所有网页注入脚本案

## 0. §四.4 界面诱骗一句话自检
> Mac用户运行伪装播放器或组件更新的安装器并按提示输入管理员开机密码后，系统被写入随机命名的root级开机守护进程与本地网络代理劫持规则，无法常规卸载且打开任意网站均被强插弹窗脚本。

## 1. 事件摘要与核心载体
Cybereason高级安全研究员Amit Serper深度逆向揭露披着商业广告公司外衣但具备完整木马提权劫持特征的OSX.Pirrit（后亦率先推出Apple Silicon M1原生变种）：通过捆绑包与虚假软件更新诱导Mac用户运行并输入管理员密码获取root最高权限，不仅主动扫描删除竞争对手组件、使用随机化plist名称深度隐藏于/Library/LaunchDaemons阻止普通用户清除，更通过数千行Bash、AppleScript与JavaScript劫持本机HTTP网络流量与浏览器设置，在机主不知情下向所有网页注入商业脚本。

## 2. 端侧交互行为链（4 阶段）
1. 捆绑软件与网页虚假升级提示诱导Mac用户下载安装器并在弹窗中输入本机管理员密码 → 2. 借root权限清扫本机同类插件并以随机化守护进程名写入/Library/LaunchDaemons深度驻留 → 3. 组合执行混淆Bash与AppleScript脚本篡改macOS本地网络代理设置与主流浏览器配置 → 4. 劫持全机HTTP通信流向用户浏览的任意网页强制注入外部广告与重定向JavaScript代码

## 3. 权威披露原话与界面诱骗信号
> Cybereason逆向研究指出，OSX.Pirrit在安装阶段诱导用户授予root管理员权限，综合运用数千行Bash、AppleScript与JavaScript脚本篡改网络流量与浏览器配置，且利用系统级守护进程阻碍常规移除。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截虚假更新安装器获取root权限后在/Library/LaunchDaemons创建随机字符串命名plist并配置本地流量劫持代理注入外部JS脚本的行为。

## 5. 权威一手信源
- [VB2018: How We Reverse Engineered OSX/Pirrit Root Privilege & Traffic Hijacking - Amit Serper (Cybereason)](https://virusbulletin.com/conference/vb2018/abstracts/adware-just-malware-legal-department-how-we-reverse-engineered-osxpirrit-received-legal-threats-and-survived/)
- [Cybereason Research on Aggressive Mac Malware OSX.Pirrit Root Access and Persistence](https://www.cybereason.co.jp/blog/security_information_explanation/cyberattack/3923/)
