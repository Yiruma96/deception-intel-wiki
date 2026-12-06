---
title: "[事件] macOS 26受监管终端遭诱导批准恶意MDM描述文件后借configuration.package免开发者签名绕过Gatekeeper案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-98B"
ui_self_check: "Mac用户在“系统设置 → 通用 → 设备管理”中被诱导手动点击批准下载的MDM注册描述文件及私有根证书后，在macOS 26系统上攻击者无需持有苹果Developer ID开发者签名即可直接下发系统级安装包彻底绕过Gatekeeper。"
---

# [事件] macOS 26受监管终端遭诱导批准恶意MDM描述文件后借configuration.package免开发者签名绕过Gatekeeper案

## 0. §四.4 界面诱骗一句话自检
> Mac用户在“系统设置 → 通用 → 设备管理”中被诱导手动点击批准下载的MDM注册描述文件及私有根证书后，在macOS 26系统上攻击者无需持有苹果Developer ID开发者签名即可直接下发系统级安装包彻底绕过Gatekeeper。

## 1. 事件摘要与核心载体
现代macOS（涵盖macOS 15 Sequoia至macOS 26 Tahoe）设备管理攻防架构研究揭示了恶意`.mobileconfig`描述文件诱导链在macOS 26上的高危放大效应：当前系统已彻底封死仅靠root权限PKG或ZIP静默完成MDM纳管的旧路，攻击者必须通过假企业入网、安全合规或插件配置话术诱导用户亲自进入“系统设置 → 通用 → 设备管理（Device Management）”手动批准下载的MDM Enrollment `.mobileconfig`（并同步在描述文件中附带攻击者私有CA根证书与中间证书）；一旦完成受监管（Supervised）或受控MDM纳管，在macOS 26及更高版本上，受控MDM可直接推送系统作用域的`com.apple.configuration.package`声明——只要安装包具备受该私有CA验证的签名，macOS Gatekeeper对设备管理通道安装的应用完全豁免Apple Developer ID签名与公证检查。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼页面伪装远程办公入网或合规检查提示下载`.mobileconfig`，分步引导用户打开“系统设置 → 通用 → 设备管理”手动点击批准并输密 → 2. 描述文件在完成流氓MDM服务器注册的同时，将攻击者自签发的私有CA根证书与中间证书一并注入系统信任锚 → 3. 在受监管的macOS 26+终端上，攻击者控制的MDM下发系统级`com.apple.configuration.package`声明式软件包安装指令 → 4. 借设备管理通道特权直接跳过Gatekeeper常规防线，使完全没有Apple官方Developer ID签名的恶意App合法静默落地运行

## 3. 权威披露原话与界面诱骗信号
> macOS安全架构实证分析指出，下载的MDM注册mobileconfig一旦诱骗用户在“系统设置 → 通用 → 设备管理”中手动批准并植入私有CA信任链，在受监管的macOS 26及更新系统上即可通过com.apple.configuration.package声明直接部署应用，且Gatekeeper不会检查通过设备管理安装的应用是否具备苹果Developer ID签名。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent必须在用户打开“系统设置 → 通用 → 设备管理”准备批准外部`.mobileconfig`时介入预审：凡同时捆绑`PayloadType=com.apple.mdm`与自定义`com.apple.security.root`私有CA证书且域名不在知名企业MDM白名单者，立即弹出“整机托管与Gatekeeper免检夺权”最高危拦截提示。

## 5. 权威一手信源
- [macOS 26 MDM Enrollment Profile Approval & com.apple.configuration.package Gatekeeper Exemption - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-red-teaming/index.html)
