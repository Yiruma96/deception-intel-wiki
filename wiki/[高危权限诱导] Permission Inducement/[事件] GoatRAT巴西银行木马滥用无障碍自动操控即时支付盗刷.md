---
title: "[事件] GoatRAT巴西银行木马滥用无障碍自动操控即时支付盗刷"
schema_version: "2.2"
hop: "Hop-33A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "巴西"
date: "2024-09"
tactics: ["Privilege Escalation", "Impact"]
tags:
  - "Hop-33A"
  - "RealWorldCase"
---

# [事件] GoatRAT巴西银行木马滥用无障碍自动操控即时支付盗刷

## 1. 事件摘要与核心载体
Cyble 披露定向针对巴西多家主流数字银行（Nubank、Inter、PagBank 等）的安卓木马 GoatRAT，借无障碍服务读取屏幕余额与联系人信息，并在设备端自动执行即时支付（PIX）划款。

## 2. 端侧交互行为链（4 阶段）
1. 通过钓鱼链接或第三方渠道诱导受害者安装仿冒实用工具或更新包 → 2. 反复弹窗施压诱使受害者授予无障碍与悬浮窗权限 → 3. 监控目标数字银行登录状态并实时截取屏幕与余额数据 → 4. 趁受害者不备自动填充攻击者 PIX 密钥完成资金盗转。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字弹窗话术（以系统兼容与安全验证名义索取无障碍权限）。

## 4. 3B Agent 端侧防御与检测要点
开启系统“受限设置”阻止侧载应用启用无障碍服务；端侧 Agent 对无障碍模拟点击进入银行转账确认页的行为实施强制人工二次拦截。

## 5. 权威一手信源
- [Cyble: GoatRAT Android Banking Trojan Targeting Brazilian Banks](https://cyble.com/blog/goatrat-android-banking-trojan-variant-targeting-brazilian-banks/)

### 实测在野样本逆向剖析（直接挂载）
- [GoatRAT (`com.tgt.mmt` / `1b38f612`) — 28.8MB重型Android 13极简7权限巴西PIX自动化转账木马实测逆向](samples/[sample]%20GoatRAT_com.tgt.mmt_1b38f612.md)
