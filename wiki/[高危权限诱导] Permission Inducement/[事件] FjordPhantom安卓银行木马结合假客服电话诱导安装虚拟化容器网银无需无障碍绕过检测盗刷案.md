---
title: "[事件] FjordPhantom安卓银行木马结合假客服电话诱导安装虚拟化容器网银无需无障碍绕过检测盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "东南亚（泰国、印尼、新加坡、马来西亚）"
date: "2023-11"
hop: "Hop-81B"
ui_self_check: "受害者在假客服电话指引与高仿官方银行应用安装界面中，被卸载旧版升级安全银行客户端的话术诱导，侧载运行内置虚拟化容器的宿主安装包并在容器内输入网银凭据。"
---

# [事件] FjordPhantom安卓银行木马结合假客服电话诱导安装虚拟化容器网银无需无障碍绕过检测盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在假客服电话指引与高仿官方银行应用安装界面中，被卸载旧版升级安全银行客户端的话术诱导，侧载运行内置虚拟化容器的宿主安装包并在容器内输入网银凭据。

## 1. 事件摘要与核心载体
Promon披露东南亚FjordPhantom木马结合电话社工诱导用户安装内嵌正版网银与虚拟化引擎的宿主包，免无障碍直接在容器内存挂钩窃密并劫持交易。

## 2. 端侧交互行为链（4 阶段）
1. 通过短信与聊天链接配合假冒银行客服来电引导受害者卸载正版并侧载升级版网银安装包 → 2. 受害者授予未知来源安装与基础运行权限后启动宿主内的虚拟化容器环境 → 3. 容器加载真实官方网银界面麻痹用户并绕过针对恶意无障碍服务的风控检测 → 4. 宿主层直接挂钩容器内网银进程界面输入与交易参数盗刷巨额存款

## 3. 权威披露原话与界面诱骗信号
> A user is prompted to download an app that looks like their bank's own app. In reality, the downloaded app contains the real bank's Android app, but it is run in a virtual environment with additional components that enable attacks on the app.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体需检测非官方签名应用内嵌移动虚拟化引擎沙箱托管运行正版金融客户端包名的寄生劫持行为。

## 5. 权威一手信源
- [Promon discovers new Android banking malware, FjordPhantom - Promon](https://promon.io/security-news/fjordphantom-android-malware)
