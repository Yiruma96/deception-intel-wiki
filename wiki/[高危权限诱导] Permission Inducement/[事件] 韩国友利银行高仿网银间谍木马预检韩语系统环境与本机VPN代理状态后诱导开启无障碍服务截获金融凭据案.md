---
title: "[事件] 韩国友利银行高仿网银间谍木马预检韩语系统环境与本机VPN代理状态后诱导开启无障碍服务截获金融凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "韩国（定向针对友利银行Woori Bank客户）"
date: "2021-09"
hop: "Hop-104A"
ui_self_check: "使用韩语系统且未开启抓包代理VPN的韩国用户侧载高仿友利银行（Woori Bank）移动客户端后，应用按正规网银界面引导开启系统无障碍服务以完成“金融安全键盘保护”，实则借无障碍全程监听屏幕输入与网银交易活动。"
---

# [事件] 韩国友利银行高仿网银间谍木马预检韩语系统环境与本机VPN代理状态后诱导开启无障碍服务截获金融凭据案

## 0. §四.4 界面诱骗一句话自检
> 使用韩语系统且未开启抓包代理VPN的韩国用户侧载高仿友利银行（Woori Bank）移动客户端后，应用按正规网银界面引导开启系统无障碍服务以完成“金融安全键盘保护”，实则借无障碍全程监听屏幕输入与网银交易活动。

## 1. 事件摘要与核心载体
Cyble移动威胁研究团队剖析针对韩国头部金融机构友利银行（Woori Bank）客户定制的高隐蔽性Android间谍木马：攻击者通过钓鱼短信分发外观与正版友利银行App高度一致的伪装安装包；为精准锁定韩国本土真实受害者并逃避海外安全实验室借助VPN/中间人代理抓包动态沙箱的分析，木马在初始化阶段专门内嵌两道前置环境门控——首先编程检测本机是否处于**VPN隧道或HTTP代理连接状态**，其次校验系统语言（Device Language）是否设置为**韩语（Korean）**；唯有同时满足“非VPN代理环境 + 韩语真机”条件时，才弹出引导界面诱骗用户在系统设置中开启Manifest声明的`AccessibilityService`无障碍服务，全面接管并监控整机屏幕上的金融凭据输入。

## 2. 端侧交互行为链（4 阶段）
1. 通过定向韩语金融业务短信诱导受害者下载安装像素级仿冒友利银行（Woori Bank）官方移动客户端的恶意APK → 2. 启动后静默运行双重反分析门控：调用网络接口排查本机活跃`VPN`与抓包代理，并核验系统区域语言是否为韩语 → 3. 确认处于真实韩国储户手机环境后展示网银初始化安全提示，诱导受害者跳转系统设置开启无障碍服务 → 4. 依托后台常驻的无障碍监听器实时截取屏幕UI树、网银转账口令与短信验证码并加密回传C2

## 3. 权威披露原话与界面诱骗信号
> Cyble样本逆向分析显示，仿冒韩国友利银行（Woori Bank）的间谍软件专门内嵌检测VPN与代理网络以及核验韩语系统语言的代码，通过环境校验后诱导用户开启Manifest注册的无障碍服务以全面拦截屏幕上的敏感金融操作。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG静态图谱审查中提取“反VPN/代理网络接口探测 + 特定语种区域硬门控 + `BIND_ACCESSIBILITY_SERVICE`”的三元组定向木马模板，并对未持有韩国金融结算院官方签名的银行同名APK在安装期直接阻断。

## 5. 权威一手信源
- [Sophisticated Android Spyware Posing as Woori Bank Korea Checking VPN/Proxies Before Accessibility Abuse - Cyble](https://cyble.com/blog/sophisticated-spyware-posing-as-a-banking-application-to-target-korean-users/)
