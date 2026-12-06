---
title: "[APT] Secret Blizzard劫持网络强制门户弹出伪装卡巴斯基证书安装向导诱导驻外使团点击提权案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "驻俄外交使团与东欧"
date: "2025-07"
hop: "Hop-78B"
ui_self_check: "驻外使团人员在本地网络弹出的浏览器强制门户校验页及伪装知名杀毒软件证书修复安装窗口中，被需安装安全证书方可恢复联网的界面提示诱导，下载运行安装器并批准管理员提权。"
---

# [APT] Secret Blizzard劫持网络强制门户弹出伪装卡巴斯基证书安装向导诱导驻外使团点击提权案

## 0. §四.4 界面诱骗一句话自检
> 驻外使团人员在本地网络弹出的浏览器强制门户校验页及伪装知名杀毒软件证书修复安装窗口中，被需安装安全证书方可恢复联网的界面提示诱导，下载运行安装器并批准管理员提权。

## 1. 事件摘要与核心载体
微软威胁情报披露俄罗斯关联组织Secret Blizzard针对驻外使团劫持本地联网探测并弹出强制门户重定向页，诱导外交人员下载运行伪装卡巴斯基软件的ApolloShadow安装窗口，骗取提权植入恶意根证书与后门。

## 2. 端侧交互行为链（4 阶段）
1. 在运营商链路劫持系统联网状态探测并弹出浏览器强制门户页 → 2. 页面提示网络加密验证受阻需下载安装安全证书修复组件 → 3. 诱导用户运行伪装知名杀毒软件外观的证书正在安装进度窗口 → 4. 骗取管理员提权后静默写入恶意根证书与隐藏管理账户维持监控

## 3. 权威披露原话与界面诱骗信号
> From here, ApolloShadow presents the user with a window showing that the certificates are being installed.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体拦截强制门户跳转下载的可执行程序，阻断未知安装向导静默导入系统受信任根证书与新建隐藏管理员账户。

## 5. 权威一手信源
- [Frozen in transit: Secret Blizzard's AiTM campaign against diplomats - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/07/31/frozen-in-transit-secret-blizzards-aitm-campaign-against-diplomats/)
- [Secret Blizzard Targets Moscow-Based Embassies in New Espionage Campaign - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/secret-blizzard-moscow-embassies/)
