---
title: "[事件] Lazarus Stealer伪装实用工具GiftFlipSoft诱导授予默认短信角色与使用情况访问及悬浮层权限隐身窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄罗斯及周边地区（扩展关联46份样本）"
date: "2025-08"
hop: "Hop-105A"
ui_self_check: "受害者下载安装名为GiftFlipSoft的常规实用工具并按首次启动提示同意设为默认短信应用、开启使用情况访问（Usage Access）与悬浮窗权限后，应用图标立即从桌面和最近任务列表中彻底隐身，每当打开真网银即被动态加载的WebView钓鱼层劫持。"
---

# [事件] Lazarus Stealer伪装实用工具GiftFlipSoft诱导授予默认短信角色与使用情况访问及悬浮层权限隐身窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载安装名为GiftFlipSoft的常规实用工具并按首次启动提示同意设为默认短信应用、开启使用情况访问（Usage Access）与悬浮窗权限后，应用图标立即从桌面和最近任务列表中彻底隐身，每当打开真网银即被动态加载的WebView钓鱼层劫持。

## 1. 事件摘要与核心载体
CYFIRMA与Zimperium联合披露伪装成合法实用软件`GiftFlipSoft`（后续扩展捕获46个同源样本）的Android银行窃密木马`Lazarus Stealer`（与朝鲜Lazarus集团同名但系独立金融犯罪家族）：木马摒弃过度依赖单一无障碍服务的套路，转而诱导受害者组合授予三项关键系统权限——**默认短信应用角色（Default SMS role）**、**应用使用情况访问权限（`PACKAGE_USAGE_STATS` / Usage Access）**与**悬浮窗覆盖权限（Overlay）**；获权后立即将自身从桌面启动器与最近任务列表中彻底抹除隐身，后台通过Usage Access精准侦测真手机银行切入前台的瞬间，动态加载远端WebView钓鱼页面并利用默认短信角色静默截留银行一次性验证码。

## 2. 端侧交互行为链（4 阶段）
1. 将银行木马包装为看似正常的礼品或效率工具`GiftFlipSoft`诱导目标用户下载侧载启动 → 2. 首屏集中诱导用户批准设为系统默认短信角色（`ROLE_SMS`）、授予应用使用情况访问（Usage Access）及悬浮窗权限 → 3. 立即隐藏桌面启动图标并从系统最近任务卡片列表中隐身，转为纯后台持久化服务运行 → 4. 借Usage Access监听前台应用切换动态投射真银行WebView覆盖层，并由默认短信通道独占窃取交易OTP

## 3. 权威披露原话与界面诱骗信号
> Zimperium与CYFIRMA联合通报指出，伪装成GiftFlipSoft的Lazarus Stealer（关联逾46份样本）通过诱导获取默认短信角色、应用使用情况访问与悬浮覆盖层权限，从启动器与最近任务列表中彻底隐身并动态加载银行钓鱼WebView拦截OTP。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层补充针对“非无障碍型”组合拳的拦截规则：凡第三方工具类APK同时索取`ROLE_SMS` + `PACKAGE_USAGE_STATS` + `SYSTEM_ALERT_WINDOW`并在获权后禁用Launcher入口隐藏图标者，直接按高隐蔽银行木马处置。

## 5. 权威一手信源
- [Rapid Response: Zimperium Detects GiftFlipSoft / Lazarus Stealer Abusing Default SMS Role, Usage Access & Overlays](https://zimperium.com/blog/rapid-response-zimperium-detects-lazarus-stealer-campaign-with-full-coverage-and-additional-samples)
