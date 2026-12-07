---
title: "[事件] Apple macOS Sequoia 15.0企业MDM强制管控Safari扩展常开与指定站点访问权限在恶意MDM诱导中的滥用面（HT121011）"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-07"
hop: "Hop-130B"
ui_self_check: "macOS Sequoia 15.0起MDM可直接配置哪些Safari扩展强制常开（Always On）及允许访问的网站清单，若用户被诱骗装入恶意MDM描述文件即可静默强制启用窃密扩展劫持全站凭据。"
---

# [事件] Apple macOS Sequoia 15.0企业MDM强制管控Safari扩展常开与指定站点访问权限在恶意MDM诱导中的滥用面（HT121011）

## 0. §四.4 界面诱骗一句话自检
> macOS Sequoia 15.0起MDM可直接配置哪些Safari扩展强制常开（Always On）及允许访问的网站清单，若用户被诱骗装入恶意MDM描述文件即可静默强制启用窃密扩展劫持全站凭据。

## 1. 事件摘要与核心载体
Apple官方企业特性说明文档HT121011（What's new for enterprise in macOS Sequoia）披露自macOS Sequoia 15.0起，设备管理（MDM）新增精细化Safari浏览器扩展管控能力与外置/网络存储磁盘挂载策略：MDM配置文件可直接规定哪些Safari扩展被允许、强制常开（always on）或常关，并直接授予其可访问的网站范围。在正常企业运维中该机制用于合规管理，但一旦黑产通过假IT支持、假VPN或假Wi-Fi证书页面诱导个人Mac用户安装恶意MDM配置描述文件，即可免浏览器二次确认弹窗强制常驻恶意Safari扩展，持续窃取网银、邮箱与Web3网页会话。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者伪装企业IT合规工具、安全证书或免费VPN页面诱导macOS用户下载恶意.mobileconfig / MDM注册描述文件 → 2. 引导用户前往系统设置“隐私与安全性→描述文件”输入本机管理员密码完成MDM注册 → 3. 恶意MDM下发Sequoia 15.0+ Safari扩展管控策略，将窃密扩展设为“始终开启（Always On）”并授予全站访问权 → 4. 受害者无感启用浏览器劫持扩展，所有网页登录凭据与Cookie均遭静默截获

## 3. 权威披露核心信号与界面诱骗机制
> Apple HT121011明确macOS Sequoia 15.0+ MDM可强制设定Safari扩展常开及可访问网站范围，构成恶意MDM描述文件诱导劫持浏览器的高危滥用面。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与3B Agent需严密拦截非企业受管个人Mac安装外部MDM描述文件，尤其对包含Safari扩展强制启用（Always On）或全站权限白名单的Payload弹出最高级别阻断警示。

## 5. 权威一手信源
- [What's new for enterprise in macOS Sequoia (HT121011) - Apple Support](https://support.apple.com/en-mk/121011)
