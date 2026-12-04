---
title: "[事件] VSCode插件市场仿冒Prettier等恶意扩展窃取开发者环境变量与凭证"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-38A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/开发者IDE"
date: "2025-11"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-38A"
  - "RealWorldCase"
---

# [事件] VSCode插件市场仿冒Prettier等恶意扩展窃取开发者环境变量与凭证

## 1. 事件摘要与核心载体
Checkmarx Zero 2025 年 11 月拦截仿冒热门代码格式化工具 Prettier 的恶意 VSCode 扩展 `prettier-vscode-plus`，攻击者在官方插件市场复刻知名品牌图标与描述诱导安装，启动后即在用户权限下内存解密载荷运行窃密或远控木马盗取开发凭证。

## 2. 端侧交互行为链（4 阶段）
1. 在官方 IDE 插件市场注册高仿热门工具名称、图标与介绍的恶意扩展 → 2. 开发者搜索安装后扩展自动继承当前操作系统用户完整权限 → 3. 打开项目时静默激活并内存解密多阶段载荷规避落盘查杀 → 4. 窃取本地环境变量、SSH 密钥与云凭证或开放远控通道。

## 3. 权威披露原话与诱骗信号
> The name, content, and overall style of the extension suggest the intention to use the recognition of the well-known “Prettier” brand to trick developers into installing this malicious alternative.

## 4. 3B Agent 端侧防御与检测要点
安装 IDE 插件务必核对官方认证发布者徽章与下载量，企业研发终端应对 VSCode 扩展实行白名单审批并监控插件子进程异常外联。

## 5. 权威一手信源
- [Checkmarx Zero: Malicious Prettier Alternative in VSCode Marketplace](https://checkmarx.com/zero-post/checkmarx-zero-takes-down-malicious-prettier-alternative-found-in-vscode-marketplace/)
