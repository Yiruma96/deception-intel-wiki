---
title: "[APT] FinSpy FinFisher 仿冒Adobe Flash跨平台监控木马投放"
schema_version: "2.2"
hop: "Hop-32A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "埃及/全球"
date: "2020-09"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] FinSpy FinFisher 仿冒Adobe Flash跨平台监控木马投放

## 1. 事件摘要与核心载体
商业监控套件 FinSpy（FinFisher）在 NilePhish 等行动中通过仿冒 Adobe Flash Player 下载页及定向钓鱼投递，覆盖 Windows、macOS、Linux 与 Android 端侧，诱导用户手动安装伪装安装包实现深度监控。

## 2. 端侧交互行为链（4 阶段）
1. 通过定向钓鱼或中间人劫持将目标引导至伪造 Adobe Flash 更新页面 → 2. 诱导用户下载并运行高仿安装包（移动端则引导侧载假应用） → 3. 载荷采用多层混淆规避安全检测并建立持久化驻留 → 4. 窃取音频、截屏、键盘输入及加密通讯应用内容。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字页面提示原文（以假冒 Flash 更新/插件缺失弹窗为主）。

## 4. 3B Agent 端侧防御与检测要点
拒绝非官方渠道的插件更新提示；3B Agent 识别“已停服软件（如 Flash）强制更新”话术并直接拦截下载执行。

## 5. 权威一手信源
- [Amnesty Security Lab: FinSpy Found in Egypt (Mac & Linux Revealed)](https://securitylab.amnesty.org/latest/2020/09/german-made-finspy-spyware-found-in-egypt-and-mac-and-linux-versions-revealed/)
