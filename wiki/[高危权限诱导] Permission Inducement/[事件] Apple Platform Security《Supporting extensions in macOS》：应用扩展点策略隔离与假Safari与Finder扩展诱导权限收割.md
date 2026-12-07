---
title: "[事件] Apple Platform Security《Supporting extensions in macOS》：应用扩展点策略隔离与假Safari与Finder扩展诱导权限收割"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-145B"
ui_self_check: "Apple官方应用扩展安全文档明确扩展为打包在宿主App内的签名可执行二进制，经系统匹配注册至指定扩展点并受扩展点策略约束，揭示恶意App诱导用户在系统设置勾选开启Safari/Finder/Share扩展的攻击面。"
---

# [事件] Apple Platform Security《Supporting extensions in macOS》：应用扩展点策略隔离与假Safari与Finder扩展诱导权限收割

## 0. §四.4 界面诱骗一句话自检
> Apple官方应用扩展安全文档明确扩展为打包在宿主App内的签名可执行二进制，经系统匹配注册至指定扩展点并受扩展点策略约束，揭示恶意App诱导用户在系统设置勾选开启Safari/Finder/Share扩展的攻击面。

## 1. 事件摘要与核心载体
Apple官方《Supporting extensions in iOS, iPadOS, macOS, and visionOS》详述了macOS应用扩展（App Extensions）的打包、自动发现与扩展点策略强制机制：每个扩展均为宿主App内嵌的独立签名可执行二进制，系统在安装时自动探测并依据各扩展点（Extension Point）的API与安全策略控制其可访问的数据边界。黑产常将恶意Safari浏览器扩展、Finder同步扩展或共享扩展打包在看似无害的免费工具DMG中，应用首次启动即弹出强引导窗诱骗用户前往Safari设置或“系统设置 > 扩展”手动勾选开启，从而实现网页表单/Cookie窃取、搜索劫持或文件目录监控。

## 2. 端侧交互行为链（4 阶段）
1. 伪装为免费PDF转换器、视频下载器或AI划词助手的macOS应用在App包内嵌恶意Safari或Finder扩展二进制 → 2. 安装后系统自动发现该扩展但默认处于未启用状态，宿主App随即弹出全屏图文引导诱骗用户前往“Safari设置 > 扩展”或“系统设置 > 扩展”勾选启用并授予“所有网站”访问权 → 3. 受害者勾选放行后，恶意扩展在浏览器与文件交互链中持久化运行，窃取登录会话、篡改网页交易或注入广告劫持搜索 → 4. 端侧防线需对新装低信誉App引导开启具备全网站权限的Safari扩展或Finder扩展进行高危阻断

## 3. 权威披露核心信号与界面诱骗机制
> macOS应用扩展虽受各扩展点策略隔离，但恶意宿主App常以工具功能为饵诱导用户手动勾选开启Safari全网站扩展实现持久化网页窃密。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应监测新装非App Store应用注册的Safari/Finder扩展被用户启用并授予全域名权限的事件，并结合宿主签名信誉触发风险警示。

## 5. 权威一手信源
- [Supporting extensions in iOS, iPadOS, macOS, and visionOS - Apple Support](https://support.apple.com/guide/security-pdf/supporting-extensions-secabd3504cd/web)
