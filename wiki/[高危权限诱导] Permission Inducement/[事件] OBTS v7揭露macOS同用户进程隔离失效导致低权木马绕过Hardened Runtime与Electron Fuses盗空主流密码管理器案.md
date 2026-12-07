---
title: "[事件] OBTS v7揭露macOS同用户进程隔离失效导致低权木马绕过Hardened Runtime与Electron Fuses盗空主流密码管理器案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-10"
hop: "Hop-124B"
ui_self_check: "在macOS同用户进程隔离薄弱环境下，低权限恶意软件无需Root即可利用未禁用高危Electron Fuses、宽松Hardened Runtime例外或第三方XPC缺陷向主流macOS密码管理器注入逻辑，免密码弹窗直接抽空全部已存账密。"
---

# [事件] OBTS v7揭露macOS同用户进程隔离失效导致低权木马绕过Hardened Runtime与Electron Fuses盗空主流密码管理器案

## 0. §四.4 界面诱骗一句话自检
> 在macOS同用户进程隔离薄弱环境下，低权限恶意软件无需Root即可利用未禁用高危Electron Fuses、宽松Hardened Runtime例外或第三方XPC缺陷向主流macOS密码管理器注入逻辑，免密码弹窗直接抽空全部已存账密。

## 1. 事件摘要与核心载体
Objective by the Sea v7演讲《Broken isolation - draining your credentials from popular macOS password managers》（Wojciech Reguła）深入揭示macOS同用户进程隔离边界失效的严重后果：尽管现代分发软件理论上均需公证并开启Hardened Runtime与App Protection（仅同签名证书或特定TCC权限可改写首次启动后的应用目录），但实战中多款采用不同技术栈的主流macOS密码管理器因保留过宽Hardened Runtime例外、未开启沙箱或未禁用高危Electron Fuses，导致同用户低权限恶意软件可直接注入进程继承其TCC隐私权限或绕过隔离，在无须用户二次输入主密码下抽干全部托管凭据。

## 2. 端侧交互行为链（4 阶段）
1. 低权限恶意软件经社工诱导在macOS终端普通用户上下文落地 → 2. 扫描本机已安装的主流macOS密码管理器及其Hardened Runtime例外与Electron Fuses配置缺口 → 3. 利用未封闭的同用户进程边界或弱校验XPC向密码管理器注入恶意逻辑 → 4. 绕过App Protection与TCC隔离静默窃取密码管理器内全量托管凭据与密钥

## 3. 权威披露核心信号与界面诱骗机制
> 若同用户进程隔离因宽松Hardened Runtime例外或未禁用危险Electron Fuses而失效，低权限macOS恶意软件可直接注入主流密码管理器抽干全部凭据。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应审计高频高敏桌面应用（密码管理器/加密钱包）的Hardened Runtime例外与Electron Fuses配置状态，并由HSDR拦截任何非同Team ID进程向其注入环境变量、调试参数或动态库。

## 5. 权威一手信源
- [Broken isolation - draining your credentials from popular macOS password managers - OBTS v7](https://objectivebythesea.org/v7/talks/OBTS_v7_wRegula.pdf)
