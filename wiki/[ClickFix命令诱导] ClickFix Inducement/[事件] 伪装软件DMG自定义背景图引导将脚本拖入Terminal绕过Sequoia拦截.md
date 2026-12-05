---
title: "[事件] 伪装软件DMG自定义背景图引导将脚本拖入Terminal绕过Sequoia拦截"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球macOS用户"
date: "2024-10"
ui_self_check: "受害者在挂载仿冒Arc或Chrome等软件DMG后的Finder窗口自定义背景向导界面，被“Drag to Terminal（将图标拖入终端窗口并回车）”图文箭头话术诱导，手动在Terminal中执行无签名窃密脚本。"
tags:
  - "Hop-53B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 伪装软件DMG自定义背景图引导将脚本拖入Terminal绕过Sequoia拦截

## 0. §四.4 界面诱骗一句话自检
> 受害者在挂载仿冒Arc或Chrome等软件DMG后的Finder窗口自定义背景向导界面，被“Drag to Terminal（将图标拖入终端窗口并回车）”图文箭头话术诱导，手动在Terminal中执行无签名窃密脚本。

## 1. 事件摘要与核心载体
Huntress 等披露针对 macOS Sequoia 移除右键快速绕过 Gatekeeper 后的新型视觉诱导安装器：挂载 `.dmg` 后 Finder 窗口不再提示拖入 Applications，而是利用隐藏 `.background` 渲染定制箭头背景图（或直接将文件命名为 `Drag to Terminal` 并放置终端替身），诱骗用户把恶意脚本拖进 Terminal 自动填充绝对路径回车执行。

## 2. 端侧交互行为链（4 阶段）
1. 搜索下载仿冒知名软件的 `.dmg` 镜像并双击挂载至 `/Volumes` 虚拟卷 → 2. Finder 窗口加载隐藏 `.background` 定制图文展示“Drag to Terminal”箭头指引 → 3. 受害者按图示将卷内未签名脚本拖入 `Terminal.app` 并亲自按回车键 → 4. 借终端父进程绕过 Gatekeeper 硬拦截，闪电窃取钥匙串、Cookie 与加密钱包。

## 3. 权威披露原话与界面诱骗信号
> Another pattern using a similar 'Background image' instruction will tell the user to 'Drag to Terminal'. When the user opens their Terminal and drags the file into it, the Terminal populates the absolute path to the infostealer.

## 4. 3B Agent 端侧防御与检测要点
监听虚拟磁盘挂载事件（`ES_EVENT_TYPE_NOTIFY_MOUNT`），对 `/Volumes/*/.background` 执行端侧视觉 OCR 识别 `Drag to Terminal` 等诱导短语并在拖拽前提前卸载恶意卷。

## 5. 权威一手信源
- [Huntress: Deceptive Installers Targeting macOS Users](https://www.huntress.com/blog/deceptive-installers-macos-infostealers)
- [9to5Mac: Hackers Directing Users to Terminal to Bypass Sequoia Gatekeeper](https://9to5mac.com/2024/10/17/security-bite-hackers-are-now-directing-users-to-terminal-to-bypass-gatekeeper-in-macos-sequoia/)
