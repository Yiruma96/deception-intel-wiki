---
title: "[事件] Copybara假冒银行令牌App弹出Token与Sicuro提示诱授无障碍VNC盗刷"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "英意西/EMEA"
date: "2024-06"
ui_self_check: "受害者在短信钓鱼及仿冒银行令牌 App 界面，被假反欺诈提示诱授无障碍与默认短信权限，遭 VNC 静默盗刷。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Copybara假冒银行令牌App弹出Token与Sicuro提示诱授无障碍VNC盗刷

## 0. §四.4 界面诱骗一句话自检
> 受害者在短信钓鱼及仿冒银行令牌 App 界面，被假反欺诈提示诱授无障碍与默认短信权限，遭 VNC 静默盗刷。

## 1. 事件摘要与核心载体
Cleafy 与 Zimperium 披露 Copybara 覆盖 446 款银行应用，伪装银行安全令牌（名称含 Token/Sicuro/Seguro），诱导开启无障碍与默认短信权限后推送假通知诱使登录并 Silent Connect 转账。

## 2. 端侧交互行为链（4 阶段）
1. 短信/语音诱装仿冒银行令牌 App → 2. 弹窗索取无障碍与默认短信权限 → 3. 推送虚假通知诱导打开网银 → 4. Silent Connect 静默发起即时转账。

## 3. 权威披露原话与界面诱骗信号
> names and icons resembling... Italian and Spanish banks... 'Token' and 'Sicuro/Seguro'.

## 4. 3B Agent 端侧防御与检测要点
警惕非官方商店下载、名称含“安全令牌/Token”却索要无障碍与默认短信权限的应用。

## 5. 权威一手信源
- [Cleafy Labs: Exposing a Copybara On-Device Fraud Campaign](https://www.cleafy.com/cleafy-labs/on-device-fraud-on-the-rise-exposing-a-recent-copybara-fraud-campaign)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] Copybara_WidibaDynamicBrand8Lang_57c6896e]] — 2025 年 Pool-02 实测 **Copybara** 银行木马（`Widiba Token`），内置 8 国欧洲语言本地 HTML 模板并在 `_create_ui2` 运行期用 `Application.getLabelName()` 动态把 `Chrome Update` 替换成自身包名与图标，因含模拟器检测绕过了动态 UTG 自动触发，并靠延迟通知 `Important/Activate Permission` 持续回拉。
