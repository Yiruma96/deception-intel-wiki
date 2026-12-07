---
title: "[事件] Apple Platform Security《Firewall security in macOS》：系统防火墙配置路径与恶意描述文件与社工诱导放行后门入站风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-02"
hop: "Hop-144B"
ui_self_check: "Apple官方macOS防火墙安全文档明确系统防火墙既可在“系统设置 > 隐私与安全性”手动配置，也可经由.mobileconfig或MDM的Firewall载荷下发，揭示攻击者诱骗关闭防火墙或下发恶意白名单载荷放行远控入站的风险面。"
---

# [事件] Apple Platform Security《Firewall security in macOS》：系统防火墙配置路径与恶意描述文件与社工诱导放行后门入站风险

## 0. §四.4 界面诱骗一句话自检
> Apple官方macOS防火墙安全文档明确系统防火墙既可在“系统设置 > 隐私与安全性”手动配置，也可经由.mobileconfig或MDM的Firewall载荷下发，揭示攻击者诱骗关闭防火墙或下发恶意白名单载荷放行远控入站的风险面。

## 1. 事件摘要与核心载体
Apple官方《Firewall security in macOS》阐明了macOS内置应用层防火墙的配置与控制机制：用户可通过“系统设置 > 隐私与安全性”（macOS 13+）或“系统偏好设置 > 安全性与隐私”（macOS 12及更早）启用防火墙及“阻止所有传入连接”，同时支持通过手动安装或MDM推送含Firewall载荷的.mobileconfig配置描述文件统一管控。在远控木马与假远程协助诈骗中，攻击者既可能直接诱导受害者在系统弹窗中点击“允许传入网络连接”或手动关闭防火墙，也可能借助诱导安装的恶意配置描述文件静默修改防火墙规则，为本地后门或VNC/SSH隧道打开入站通道。

## 2. 端侧交互行为链（4 阶段）
1. 恶意远控工具或假技术支持软件在macOS启动本地监听服务，触发系统防火墙弹窗询问“是否允许该应用接受传入网络连接” → 2. 攻击者通过语音或引导弹窗诱骗受害者点击“允许”，或指使受害者进入“系统设置 > 网络/隐私与安全性”临时关闭防火墙 → 3. 更隐蔽的变种则通过诱导安装携带Firewall载荷的.mobileconfig描述文件直接覆盖本机防火墙规则并放行恶意二进制 → 4. 端侧防线需监控非知名协作软件触发传入连接放行及外部.mobileconfig修改Firewall配置的行为

## 3. 权威披露核心信号与界面诱骗机制
> macOS内置防火墙支持系统设置手动配置与描述文件Firewall载荷下发，恶意软件常借社工话术或恶意配置载荷诱骗放行后门入站连接。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应检查落地.mobileconfig中是否包含关闭Firewall或添加未知二进制白名单的载荷；HSDR需对新装低信誉应用触发传入网络放行审批进行高危风险提示。

## 5. 权威一手信源
- [Firewall security in macOS - Apple Support](https://support.apple.com/guide/security/firewall-security-in-macos-seca0e83763f/web)
