---
title: "[APT] MirrorFace借2025大阪世博会与选举主题云盘压缩包诱导双击伪装文档LNK投递ANEL"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "日本政界智库与中欧外交机构"
date: "2025-03"
ui_self_check: "受害者在解压云存储下载的2025大阪世博会或外交主题压缩包窗口，被伪装成Word参展公文图标的恶意LNK快捷方式诱导双击打开，前台展示掩护文档同时后台侧载ANEL与LODEINFO后门。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] MirrorFace借2025大阪世博会与选举主题云盘压缩包诱导双击伪装文档LNK投递ANEL

## 0. §四.4 界面诱骗一句话自检
> 受害者在解压云存储下载的2025大阪世博会或外交主题压缩包窗口，被伪装成Word参展公文图标的恶意LNK快捷方式诱导双击打开，前台展示掩护文档同时后台侧载ANEL与LODEINFO后门。

## 1. 事件摘要与核心载体
ESET 披露 MirrorFace（Earth Kasha）发起的 Operation AkaiRyū 与 LiberalFace 行动：围绕 2025 大阪世博会及政界选举议题向日本智库与欧洲外交机构发送联络邮件，通过云存储链接投递主题归档包，诱使收件人双击包内伪装成 Word 文档的恶意 `.lnk` 快捷方式或启用宏，复活部署 ANEL 与 LODEINFO 后门。

## 2. 端侧交互行为链（4 阶段）
1. 围绕大阪世博会参展与外交议题向目标机构发送无害前导邮件 → 2. 待建立联系后发送承载世博主题压缩包的云盘下载链接 → 3. 解压界面展示伪装成办公文档图标的恶意 LNK 快捷方式诱导双击 → 4. 前台弹出正常世博公文掩护，后台触发白加黑侧加载驻留 ANEL 后门。

## 3. 权威披露原话与界面诱骗信号
> MirrorFace relied on the target to run a malicious LNK file that deploys ANEL.

## 4. 3B Agent 端侧防御与检测要点
端侧在压缩包解压与资源管理器视图中直接标红拦截“使用 Word/PDF 图标但真实后缀为 `.lnk` 且命令行调用脚本/侧载组件”的障眼法文件。

## 5. 权威一手信源
- [ESET Research: Operation AkaiRyū MirrorFace Expo 2025 & ANEL Backdoor](https://www.welivesecurity.com/en/eset-research/operation-akairyu-mirrorface-invites-europe-expo-2025-revives-anel-backdoor/)
