---
title: "[事件] SlemBunk全球模块化银行木马伪装Flash播放器诱导默认短信与管理员权限覆盖三十余家网银案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "北美与欧洲及亚太"
date: "2016-01"
hop: "Hop-87A"
ui_self_check: "受害者访问流媒体与成人网页时被驱动下载伪装Adobe Flash播放器的应用包，启动后按提示授予管理员与短信接管权，打开网银时被定制登录覆盖层劫持。"
---

# [事件] SlemBunk全球模块化银行木马伪装Flash播放器诱导默认短信与管理员权限覆盖三十余家网银案

## 0. §四.4 界面诱骗一句话自检
> 受害者访问流媒体与成人网页时被驱动下载伪装Adobe Flash播放器的应用包，启动后按提示授予管理员与短信接管权，打开网银时被定制登录覆盖层劫持。

## 1. 事件摘要与核心载体
FireEye披露全球活跃的SlemBunk三阶段移动银行木马战役（发现逾170个样本），在网页端伪装成高清视频必备的Adobe Flash Player或系统清理应用诱骗侧载；二阶段下载器拉取核心载荷后诱导用户激活设备管理器与短信接管权限，实时监控前台进程并在检测到北美、欧洲及亚太33款银行与支付应用启动时瞬间叠加定制钓鱼覆盖层。

## 2. 端侧交互行为链（4 阶段）
1. 流媒体网页弹出视频播放需安装Adobe Flash更新提示诱导侧载加壳投放器 → 2. 投放器解包运行下载组件从C2拉取最终网银窃密模块完成应用内静默部署 → 3. 弹出系统授权框诱导用户激活设备管理器防止卸载并授予短信收发控制权拦截OTP → 4. 轮询前台运行进程精准识别33家跨国金融机构应用叠加像素级克隆登录页窃取账密

## 3. 权威披露原话与界面诱骗信号
> The apps hiding the SlemBunk Trojan are distributed via malicious websites disguised as legitimate applications such as Adobe Flash Player, monitoring running processes to display a customized phishing overlay targeting 33 financial institutions worldwide.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR拦截伪装已淘汰Flash插件的多阶段应用内动态加载器，并阻断非系统应用结合设备管理器与窗口栈监听投射网银登录覆盖层。

## 5. 权威一手信源
- [Android Banking Trojan 'SlemBunk' Targets Users Worldwide](https://www.securityweek.com/android-banking-trojan-slembunk-targets-users-worldwide/)
