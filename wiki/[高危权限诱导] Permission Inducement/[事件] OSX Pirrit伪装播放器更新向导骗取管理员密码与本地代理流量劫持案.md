---
title: "[事件] OSX Pirrit伪装播放器更新向导骗取管理员密码与本地代理流量劫持案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-04"
hop: "Hop-84B"
ui_self_check: "受害者在伪装成视频播放器或网页多媒体插件必装更新的安装向导弹窗中，被完成组件升级需验证系统权限的话术诱导输入管理员密码完成提权。"
---

# [事件] OSX Pirrit伪装播放器更新向导骗取管理员密码与本地代理流量劫持案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成视频播放器或网页多媒体插件必装更新的安装向导弹窗中，被完成组件升级需验证系统权限的话术诱导输入管理员密码完成提权。

## 1. 事件摘要与核心载体
攻击者将广告木马伪装成视频播放器与插件必装更新安装包，诱导用户在安装向导输入管理员密码提权，创建隐藏账户并注入本地网络代理持久化劫持浏览器流量。

## 2. 端侧交互行为链（4 阶段）
1. 恶意网页弹窗推送伪装播放器必装更新磁盘映像 → 2. 安装向导弹窗诱导用户输入管理员密码提权 → 3. 后台创建隐藏系统账户并配置本地数据包转发代理 → 4. 注册系统启动守护进程持久化劫持全部网页流量

## 3. 权威披露原话与界面诱骗信号
> While this program only delivers ads to a browser, it does use social engineering to get privilege escalation and eventually take total control of your machine.

## 4. 3B Agent 端侧防御与检测要点
结合安装包行为审计与本地网络代理规则监控，拦截异常隐藏账户创建与未授权的浏览器流量重定向行为。

## 5. 权威一手信源
- [Analysis of an Intrusive Cross-Platform Adware; OSX/Pirrit - Objective-See](https://objective-see.org/blog/blog_0x0E.html)
- [OSX.Pirrit - Malwarebytes Threat Alert](https://www.malwarebytes.com/blog/detections/osx-pirrit)
