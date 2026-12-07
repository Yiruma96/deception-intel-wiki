---
title: "[事件] Apple macOS Sequoia 15.3.1安全公告（HT122900）紧急修补Messages处理iCloud共享媒体链接逻辑漏洞并确认遭极高复杂度定向利用"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-06"
hop: "Hop-130B"
ui_self_check: "Apple在macOS Sequoia 15.3.1紧急修补Messages处理恶意构造的iCloud链接共享照片/视频时的逻辑漏洞，并明确确认该漏洞可能已被用于针对特定个人的极高复杂度定向攻击。"
---

# [事件] Apple macOS Sequoia 15.3.1安全公告（HT122900）紧急修补Messages处理iCloud共享媒体链接逻辑漏洞并确认遭极高复杂度定向利用

## 0. §四.4 界面诱骗一句话自检
> Apple在macOS Sequoia 15.3.1紧急修补Messages处理恶意构造的iCloud链接共享照片/视频时的逻辑漏洞，并明确确认该漏洞可能已被用于针对特定个人的极高复杂度定向攻击。

## 1. 事件摘要与核心载体
Apple官方安全公告HT122900（macOS Sequoia 15.3.1，2025年6月更新）针对Messages（信息）组件发布紧急安全修复：当系统处理经iCloud链接共享的恶意构造照片或视频时存在逻辑校验漏洞，Apple明确披露已获悉该漏洞可能被用于针对特定目标个人的“极为巧妙的定向攻击（extremely sophisticated attack against specific targeted individuals）”，遂通过强化校验机制予以紧急修补，凸显基于可信云端分享链接与原生信息客户端的社工/零点击融合入口持续威胁高价值macOS终端。

## 2. 端侧交互行为链（4 阶段）
1. 定向攻击者向高价值macOS目标发送包含恶意构造照片或视频的iCloud共享链接信息 → 2. 利用iCloud官方域名与原生Messages预览形态消除受害者对陌生附件的戒心 → 3. Messages在解析处理该共享媒体时触发逻辑校验漏洞突破预期安全边界 → 4. 衔接后续持久化或高敏数据窃取阶段完成定向终端入侵

## 3. 权威披露核心信号与界面诱骗机制
> Apple HT122900紧急修复macOS Sequoia Messages处理iCloud共享媒体逻辑漏洞，并确认存在针对特定个人的极高复杂度定向利用报告。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需对Messages/IMAgent子进程突发异常文件落地、脚本解释器拉起或外联行为实施零信任拦截，并推动macOS Sequoia终端保持最新安全更新。

## 5. 权威一手信源
- [About the security content of macOS Sequoia 15.3.1 (HT122900) - Apple Support](https://support.apple.com/ja-jp/122900)
