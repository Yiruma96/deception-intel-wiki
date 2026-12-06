---
title: "[事件] Ghimob安卓银行木马录制锁屏图案并以全屏黑屏遮罩掩护后台操作真网银盗刷"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-57-Daily"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "巴西/葡萄牙/德国/拉美"
date: "2020-11"
ui_self_check: "受害者在感染Tétrade系Ghimob木马并授予无障碍权限后，解锁手机时被后台静默录下图案锁轨迹，随后屏幕突然被插入全屏黑屏或正常网页遮罩，掩护攻击者直接在本机真金融App发起转账。"
tags:
  - "Hop-57-Daily"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Ghimob安卓银行木马录制锁屏图案并以全屏黑屏遮罩掩护后台操作真网银盗刷

## 0. §四.4 界面诱骗一句话自检
> 受害者在感染Tétrade系Ghimob木马并授予无障碍权限后，解锁手机时被后台静默录下图案锁轨迹，随后屏幕突然被插入全屏黑屏或正常网页遮罩，掩护攻击者直接在本机真金融App发起转账。

## 1. 事件摘要与核心载体
Kaspersky Securelist 披露拉美知名 Tétrade 银行木马团伙（Guildma）打造的移动端旗舰木马 Ghimob：覆盖巴西、葡萄牙、德国等 7 国金融、金融科技与加密交易所应用，不仅能录制并重放受害者的锁屏解锁图案，在发起盗刷时更在屏幕最上层插入全屏黑屏遮罩或全屏网页转移视线，后台操控已登录的真银行 App 绕过反欺诈风控。

## 2. 端侧交互行为链（4 阶段）
1. 通过钓鱼邮件与仿冒链接诱导安卓用户侧载伪装工具应用并授予无障碍权限 → 2. 静默记录受害者解锁屏幕的手势图案并回传供攻击者远程解锁设备 → 3. 监测受害者登录真实银行或加密应用，伺机在屏幕顶层插入全屏黑屏或网页遮罩 → 4. 在用户以为手机死机或浏览遮罩页期间，后台直接操作本机真金融 App 完成转账。

## 3. 权威披露原话与界面诱骗信号
> they can insert a black screen as an overlay or open some website in full screen, so while the user looks at that screen, the criminal performs the transaction in the background by using the financial app running on the victim's smartphone.

## 4. 3B Agent 端侧防御与检测要点
HSDR 监测金融应用切至前台或处于活跃会话时，非系统进程突然叠加全屏黑屏/不透明网页覆盖层且同时通过无障碍向底层金融进程派发点击手势的典型同机欺诈链。

## 5. 权威一手信源
- [Kaspersky Securelist: Ghimob Tétrade Mobile Banking Trojan](https://securelist.com/ghimob-tetrade-threat-mobile-devices/99228/)
