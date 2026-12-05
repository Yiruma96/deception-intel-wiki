---
title: "[APT] Lazarus Famous Chollima假视频面试报错弹窗诱装VCam后门"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "全球/开发者"
date: "2025-02"
ui_self_check: "受害者在假面试网页，被“摄像头故障需更新VCam”话术诱导下载运行恶意安装包植入持久化后门。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] Lazarus Famous Chollima假视频面试报错弹窗诱装VCam后门

## 0. §四.4 界面诱骗一句话自检
> 受害者在假面试网页，被“摄像头故障需更新VCam”话术诱导下载运行恶意安装包植入持久化后门。

## 1. 事件摘要与核心载体
SentinelOne 披露朝鲜 Lazarus / Famous Chollima 在线假面试行动：求职开发者点击假面试链接后网页刻意抛出摄像头故障报错，诱导下载安装伪装的 `VCam`/`CameraAccess` 或 `versus.pkg` 落地持久化后门。

## 2. 端侧交互行为链（4 阶段）
1. 假招聘官发送在线视频面试网页链接 → 2. 网页界面弹出摄像头或音频故障报错 → 3. 提示下载安装所需更新软件 `VCam` → 4. 运行后在 macOS/Windows 落盘持久化后门窃密。

## 3. 权威披露原话与界面诱骗信号
> install or update some required piece of software such as VCam or CameraAccess for virtual meetings

## 4. 3B Agent 端侧防御与检测要点
端侧识别视频面试网页抛出异常报错并引导下载外部 `.pkg`/`.dmg`/`.exe` 更新包的强诱骗特征。

## 5. 权威一手信源
- [SentinelOne: macOS FlexibleFerret & Fake VCam Interviews](https://www.sentinelone.com/blog/macos-flexibleferret-further-variants-of-dprk-malware-family-unearthed/)
