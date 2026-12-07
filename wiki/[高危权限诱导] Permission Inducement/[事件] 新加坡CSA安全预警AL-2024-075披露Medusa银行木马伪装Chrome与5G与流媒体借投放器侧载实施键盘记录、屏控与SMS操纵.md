---
title: "[事件] 新加坡CSA安全预警AL-2024-075披露Medusa银行木马伪装Chrome与5G与流媒体借投放器侧载实施键盘记录、屏控与SMS操纵"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "新加坡与全球"
date: "2024-06"
hop: "Hop-134A"
ui_self_check: "新加坡CSA官方预警AL-2024-075指出复出的Medusa银行木马借短信钓鱼经投放器侧载，伪装Google Chrome、5G提速工具或流媒体App诱导放权，具备键盘记录、实时屏控与SMS操纵能力。"
---

# [事件] 新加坡CSA安全预警AL-2024-075披露Medusa银行木马伪装Chrome与5G与流媒体借投放器侧载实施键盘记录、屏控与SMS操纵

## 0. §四.4 界面诱骗一句话自检
> 新加坡CSA官方预警AL-2024-075指出复出的Medusa银行木马借短信钓鱼经投放器侧载，伪装Google Chrome、5G提速工具或流媒体App诱导放权，具备键盘记录、实时屏控与SMS操纵能力。

## 1. 事件摘要与核心载体
新加坡网络安全局（CSA / SingCERT）于2024年6月26日发布高危安全警报AL-2024-075《Ongoing Medusa Campaign Targeting Android Device Users》，针对沉寂后再度大规模活跃的Medusa Android银行木马发出官方预警：该活动依托短信钓鱼（Smishing）引导用户下载投放器（Dropper）侧载恶意载荷，前台伪装为Google Chrome浏览器、5G网络连接工具或热门流媒体播放器以消解警惕，获无障碍等权限后全面激活键盘记录、远程屏幕控制（Screen Control）与SMS拦截操纵功能窃取网银资产。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者向Android用户发送钓鱼短信（Smishing）诱导下载伪装Chrome浏览器、5G工具或流媒体的投放器APK → 2. 投放器在侧载安装后释放Medusa银行木马核心载荷 → 3. 借“浏览器升级/网络加速”话术诱导受害者授予无障碍服务与短信控制权限 → 4. 后台执行键盘记录、远程屏幕控制与SMS验证码拦截操纵完成账户盗刷

## 3. 权威披露核心信号与界面诱骗机制
> 新加坡CSA预警AL-2024-075确认Medusa银行木马借Smishing投放器侧载并伪装Chrome/5G/流媒体App，集键盘记录、屏控与SMS操纵于一体。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应识别非官方签名但图标/名称仿冒Chrome、5G工具或流媒体播放器的侧载投放器，HSDR需拦截其释放二阶段APK及索取无障碍/SMS权限的联动行为。

## 5. 权威一手信源
- [Ongoing Medusa Campaign Targeting Android Device Users (AL-2024-075) - CSA Singapore](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2024-075/)
