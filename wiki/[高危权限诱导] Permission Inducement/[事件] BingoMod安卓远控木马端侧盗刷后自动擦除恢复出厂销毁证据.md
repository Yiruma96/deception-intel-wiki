---
title: "[事件] BingoMod安卓远控木马端侧盗刷后自动擦除恢复出厂销毁证据"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "意大利/欧洲"
date: "2024-07"
tactics: ["Impact", "Defense Evasion"]
tags:
  - "Hop-37A"
  - "RealWorldCase"
---

# [事件] BingoMod安卓远控木马端侧盗刷后自动擦除恢复出厂销毁证据

## 1. 事件摘要与核心载体
Cleafy 2024 年 7 月披露的 BingoMod 伪装为杀毒清理或浏览器更新应用，结合无障碍服务与 MediaProjection 实时投屏实施端侧即时转账（单笔高达 1.5 万欧元），得手后利用设备管理员权限与远控操作执行擦除及恢复出厂设置以毁灭取证痕迹。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼短信诱导侧载伪装为安全清理工具或 Chrome 更新的恶意 APK → 2. 首启诱导授予无障碍权限并解包核心远控载荷 → 3. 窃取网银凭据与短信验证码，自动点击同意录屏并远程操控本机发起大额即时转账 → 4. 盗刷成功后触发数据擦除与系统恢复出厂设置抹除踪迹。

## 3. 权威披露原话与诱骗信号
> BingoMod's most notable security measure is its ability to wipe the device remotely with a dedicated command.

## 4. 3B Agent 端侧防御与检测要点
审慎授予第三方应用设备管理员与无障碍权限；端侧安全代理对非官方清理应用同时申请无障碍、录屏与设备管理员的组合实施强阻断。

## 5. 权威一手信源
- [Cleafy Labs: BingoMod Android RAT That Steals Money and Wipes Data](https://www.cleafy.com/cleafy-labs/bingomod-the-new-android-rat-that-steals-money-and-wipes-data)
