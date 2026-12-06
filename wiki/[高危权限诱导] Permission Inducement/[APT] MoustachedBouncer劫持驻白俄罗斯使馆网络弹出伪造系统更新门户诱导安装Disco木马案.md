---
title: "[APT] MoustachedBouncer劫持驻白俄罗斯使馆网络弹出伪造系统更新门户诱导安装Disco木马案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "白俄罗斯（外国驻白外交使团）"
date: "2023-08"
hop: "Hop-72B"
ui_self_check: "外国驻白俄罗斯使馆外交人员在接入互联网自动弹出的强制门户浏览器窗口中，看到伪造的Windows官方系统安全更新紧急提示页，被诱导点击获取更新按钮并手动下载运行伪装安装包。"
---

# [APT] MoustachedBouncer劫持驻白俄罗斯使馆网络弹出伪造系统更新门户诱导安装Disco木马案

## 0. §四.4 界面诱骗一句话自检
> 外国驻白俄罗斯使馆外交人员在接入互联网自动弹出的强制门户浏览器窗口中，看到伪造的Windows官方系统安全更新紧急提示页，被诱导点击获取更新按钮并手动下载运行伪装安装包。

## 1. 事件摘要与核心载体
ESET披露MoustachedBouncer针对驻白俄罗斯外国使馆实施ISP级流量劫持，篡改Windows联网探测响应使系统误判处于Captive Portal强制门户后方，自动弹出高仿系统更新网页诱导外交官下载运行NightClub与Disco间谍木马。

## 2. 端侧交互行为链（4 阶段）
1. 在网络链路劫持使馆终端联网探测请求触发系统强制门户浏览器弹窗 → 2. 自动重定向呈现伪造的系统安全更新紧急提示页与获取更新按钮 → 3. 诱导外交人员点击下载压缩包并手动双击运行伪装更新安装程序 → 4. 驻留Disco与NightClub间谍插件实施截屏、录音与近源文档窃取

## 3. 权威披露原话与界面诱骗信号
> MoustachedBouncer operators tamper with their victims' internet access, probably at the ISP level, to make Windows believe it's behind a captive portal.

## 4. 3B Agent 端侧防御与检测要点
涉外机构终端应强制启用端到端VPN隧道并阻断由Captive Portal登录弹窗触发的任何独立可执行更新包下载与运行。

## 5. 权威一手信源
- [MoustachedBouncer: Espionage against foreign diplomats in Belarus - ESET Research](https://www.eset.com/blog/en/research/moustachedbouncer-espionage-against-foreign-diplomats-in-belarus/)
