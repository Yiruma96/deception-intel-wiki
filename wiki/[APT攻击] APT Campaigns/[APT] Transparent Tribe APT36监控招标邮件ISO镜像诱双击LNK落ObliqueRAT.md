---
title: "[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "印度/政军防务"
date: "2025-06"
ui_self_check: "受害者在失陷政府邮箱邮件中，被“警方监控 RFI 招标”话术诱导挂载 ISO 并双击 LNK 释放远控木马。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT

## 0. §四.4 界面诱骗一句话自检
> 受害者在失陷政府邮箱邮件中，被“警方监控 RFI 招标”话术诱导挂载 ISO 并双击 LNK 释放远控木马。

## 1. 事件摘要与核心载体
Check Point 披露 2025 年初 APT36 利用被攻陷的印度政府邮箱发送“警方监控系统 RFI 招标”鱼叉邮件，诱骗目标下载挂载 ISO 镜像并双击内含伪装文档图标的 LNK 文件，批处理落地类 ObliqueRAT 窃密。

## 2. 端侧交互行为链（4 阶段）
1. 收到失陷政府邮箱发来的“警方监控招标”邮件 → 2. 下载并双击自动挂载 ISO 光盘镜像 → 3. 双击镜像内伪装招标文件的 LNK 快捷方式 → 4. 批处理脚本静默释放远控后门窃密。

## 3. 权威披露原话与界面诱骗信号
> leveraged ISO attachments containing malicious LNK files, which executed embedded batch scripts

## 4. 3B Agent 端侧防御与检测要点
企业终端禁用普通用户自动挂载外部 `.iso`/`.img` 镜像并拦截镜像内 LNK 启动批处理脚本。

## 5. 权威一手信源
- [Check Point Research: 2025 Untold Stories (APT36 ISO/LNK)](https://research.checkpoint.com/2026/2025-the-untold-stories-of-check-point-research/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202603_APT36_TransparentTribe_535MB_ExcelOOXML_HiddenZIPRAR5_OLE_CopyHere_26b8ea7b|Windows 2026-03 巴基斯坦 APT36（Transparent Tribe）5.35 MB 自包含武器化表格 .xls（xl/embeddings 内暗藏双 ZIP + 5.23 MB RAR5 + Shell.Application.CopyHere 离线释放实样）]]（`2026-03-07` | `Windows` | `26b8ea7bb37f`）
- [[samples/[sample] APT36_TransparentTribe_202602_CrimsonRAT_HiddenMinBat_LNK_94719581|巴基斯坦 APT36（Transparent Tribe）2026-02 CrimsonRAT 极简快捷方式 LNK（start /MIN ~\mycsd.bat + shell32 图标实样）]]（`94719581be16`，`Windows`，永久落盘验证）
- [[samples/[sample] APT_APT36_TransparentTribe_2025Oct_PakAfghanWarVBS_d35f88dc|[sample] APT_APT36_TransparentTribe_2025Oct_PakAfghanWarVBS_d35f88dc（2025-10-18 巴基斯坦APT36/TransparentTribe地缘军政鱼叉Pak_Afghan_War_Impact_on_Northern_Border_India.vbs：多语种随机词典散文注释混淆+伪Zoho域+Telegram）]]（`sha256:d35f88dce5dc` · 本地实样已落盘）
