---
title: "[事件] Bitdefender深度溯源Midnight Mimosa固件级预装轮换包名借天气与OCR掩护应用运行不可见广告窗与住宅代理案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-115A"
ui_self_check: "用户购入低价联发科平台多品牌Android手机首次开机前固件即已染毒且无法卸载，系统级恶意核心静默下发看似正常的天气、应用锁、笔记与OCR掩护应用，在屏幕顶层铺开不可见窗口刷广告并兼任住宅代理与DDoS肉鸡。"
---

# [事件] Bitdefender深度溯源Midnight Mimosa固件级预装轮换包名借天气与OCR掩护应用运行不可见广告窗与住宅代理案

## 0. §四.4 界面诱骗一句话自检
> 用户购入低价联发科平台多品牌Android手机首次开机前固件即已染毒且无法卸载，系统级恶意核心静默下发看似正常的天气、应用锁、笔记与OCR掩护应用，在屏幕顶层铺开不可见窗口刷广告并兼任住宅代理与DDoS肉鸡。

## 1. 事件摘要与核心载体
Bitdefender Labs于2026年10月发布Midnight Mimosa一手深度逆向报告：该恶意软件直接预装于多品牌低价MediaTek平台Android设备固件中，在机主首次开机前即具备系统级特权且无法常规卸载；其核心以轮换的系统风格包名（包括com.android.system.lite、com.android.sys.prot、com.android.sys.gmsprot、com.android.sys.bcprot等不同签名与构建版本）潜伏，自身不直接刷量，而是静默安装并调度外观逼真的天气、应用锁、笔记与OCR等掩护应用加载正版广告SDK，通过在其他应用上方渲染不可见悬浮窗口（Invisible Window）伪造真实广告展示与点击，同时将终端变为住宅代理中继节点与DDoS僵尸网络成员。

## 2. 端侧交互行为链（4 阶段）
1. 固件供应链阶段在多品牌低价联发科Android手机系统分区预植轮换包名的核心载荷（如com.android.sys.gmsprot） → 2. 系统特权核心在用户无交互下静默安装外观正常的天气、笔记、应用锁或OCR掩护应用 → 3. 掩护应用调用合法广告SDK并在其他前台应用顶层叠加不可见透明窗口伪造广告曝光与点击 → 4. 同步开放住宅代理中继与僵尸网络DDoS能力，且因位于系统分区令普通用户无法卸载

## 3. 权威披露核心信号与界面诱骗机制
> Midnight Mimosa以轮换系统风格包名驻留固件，借天气、笔记与OCR等掩护应用叠加不可见顶层广告窗牟利，并同步将设备纳入住宅代理与DDoS僵尸网络。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG校验系统分区未认证预装特权包与签名谱系，并由HSDR拦截任何后台掩护应用叠加全透明/不可见顶层窗口刷取广告SDK及建立非声明住宅代理隧道的行为。

## 5. 权威一手信源
- [The phone was compromised before the user turned it on: the rise of Midnight Mimosa - Bitdefender Labs](https://www.bitdefender.com/en-gb/blog/labs/midnight-mimosa-malware)
