---
title: "[事件] Apple官方ServiceManagementManagedLoginItems（macOS 13+）MDM规范揭示恶意MDM自动启用并锁定登录项无感持久化滥用面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-137B"
ui_self_check: "macOS 13+新增的ServiceManagementManagedLoginItems MDM描述文件可自动启用并放行匹配的后台登录项（auto-enables and auto-allows），一旦个人Mac被诱导注册恶意MDM即可无弹窗锁定恶意常驻后台进程。"
---

# [事件] Apple官方ServiceManagementManagedLoginItems（macOS 13+）MDM规范揭示恶意MDM自动启用并锁定登录项无感持久化滥用面

## 0. §四.4 界面诱骗一句话自检
> macOS 13+新增的ServiceManagementManagedLoginItems MDM描述文件可自动启用并放行匹配的后台登录项（auto-enables and auto-allows），一旦个人Mac被诱导注册恶意MDM即可无弹窗锁定恶意常驻后台进程。

## 1. 事件摘要与核心载体
Apple Developer官方设备管理规范《ServiceManagementManagedLoginItems》（macOS 13.0+）定义了企业托管后台登录项（Managed Login Items）的策略Payload：正常情况下macOS 13+（Ventura及后续版本）在应用添加LaunchAgent/LaunchDaemon持久化登录项时会向用户弹出“后台项目已添加”系统通知并允许用户在系统设置中一键关闭；而通过ServiceManagementManagedLoginItems配置，MDM可直接自动启用并自动批准匹配的后台项（auto-enables and auto-allows），若攻击者诱骗受害者注册恶意MDM即可借此合法压制用户关闭开关实现高强度持久化。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者诱导非受管macOS 13+用户安装伪装企业安全接入或VPN的恶意MDM配置描述文件 → 2. 受害者输入管理员口令完成MDM绑定后，恶意MDM下发ServiceManagementManagedLoginItems策略 → 3. 匹配恶意窃密器或远控后门的后台登录项被系统自动启用与放行，规避常规用户拒绝 → 4. 受害者即使打开“系统设置→登录项”也难以直接关闭受MDM托管锁定的恶意后台进程

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方规范明确macOS 13+ ServiceManagementManagedLoginItems可自动启用并自动批准匹配登录项，构成恶意MDM压制用户关闭后台木马的高危持久化面。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需审计所有由MDM下发的ServiceManagementManagedLoginItems规则，一旦发现非企业受管Mac存在将未知Team ID或临时路径二进制锁定为托管登录项立即告警。

## 5. 权威一手信源
- [ServiceManagementManagedLoginItems | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/servicemanagementmanagedloginitems)
