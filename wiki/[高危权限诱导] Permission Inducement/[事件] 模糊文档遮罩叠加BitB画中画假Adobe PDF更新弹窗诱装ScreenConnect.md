---
title: "[事件] 模糊文档遮罩叠加BitB画中画假Adobe PDF更新弹窗诱装ScreenConnect"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/企业终端"
date: "2026-09"
ui_self_check: "受害者在模糊文档遮罩页及假 `get.adobe.com` 画中画弹窗，被“更新 PDF Reader 以查看文件”话术诱导运行 MSI，致 ScreenConnect 驻留。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 模糊文档遮罩叠加BitB画中画假Adobe PDF更新弹窗诱装ScreenConnect

## 0. §四.4 界面诱骗一句话自检
> 受害者在模糊文档遮罩页及假 `get.adobe.com` 画中画弹窗，被“更新 PDF Reader 以查看文件”话术诱导运行 MSI，致 ScreenConnect 驻留。

## 1. 事件摘要与核心载体
Huntress SOC 2026 年 8–9 月实网捕获：邮件点击进入带模糊文件背景的假安全检查页，点击 "View Files" 竟在浏览器内弹出画中画（BitB）高仿 `get.adobe.com` 更新窗口诱导运行恶意 MSI 部署 ScreenConnect。

## 2. 端侧交互行为链（4 阶段）
1. 邮件链接进入假 "Safe access" 检查页 → 2. 见模糊文档与需更新 PDF Reader 提示 → 3. 弹出 BitB 画中画假 `get.adobe.com` 窗口 → 4. 下载运行 MSI 部署 ScreenConnect 持久化。

## 3. 权威披露原话与界面诱骗信号
> confirm your browser to continue securely

## 4. 3B Agent 端侧防御与检测要点
画中画（BitB）伪造地址栏无法拖出浏览器主窗体边界；端侧拦截浏览器内下载安装未审批 RMM 工具的行为。

## 5. 权威一手信源
- [Huntress: Phishing Serves Browser-in-the-Browser Pages & Rogue RMM](https://www.huntress.com/blog/phishing-bitb-rmm-attacks)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202611_ConnectWise_FUDLoader_DualCloudflareTunnelWorkers_PreLandingDefenderExcl_BAT_10a39f74|Windows 2026-11 ConnectWise 商业 FUD 级加载器 Install_Adobe_PDF_loader.bat（显式 FUD_SESSION_ESCAPE 开关 + TryCloudflare/仿币安 Workers 双备 + 落盘前抢先加 Defender 排除实样）]]（`2026-11-24` | `Windows` | `10a39f744793`）
