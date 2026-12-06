---
title: "[事件] Premium Deception近二百五十款仿冒游戏社交应用滥用谷歌SMS Retriever接口免权限暗扣话费案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "马来西亚与泰国及东欧"
date: "2026-05"
hop: "Hop-99A"
ui_self_check: "青少年或普通用户下载仿冒Minecraft、GTA、TikTok或Instagram图标的应用后，系统全程未弹出“允许读取短信（READ_SMS）”高危权限框，但应用却借Google官方SMS Retriever接口静默截走运营商确认码完成高额话费增值订阅。"
---

# [事件] Premium Deception近二百五十款仿冒游戏社交应用滥用谷歌SMS Retriever接口免权限暗扣话费案

## 0. §四.4 界面诱骗一句话自检
> 青少年或普通用户下载仿冒Minecraft、GTA、TikTok或Instagram图标的应用后，系统全程未弹出“允许读取短信（READ_SMS）”高危权限框，但应用却借Google官方SMS Retriever接口静默截走运营商确认码完成高额话费增值订阅。

## 1. 事件摘要与核心载体
Zimperium zLabs于2026年5月揭露横跨马来西亚、泰国、罗马尼亚与克罗地亚持续运作十个月的大型运营商代计费欺诈战役`Premium Deception`（累计捕获近250款恶意应用）：攻击者批量仿冒Minecraft、GTA、Facebook、Instagram与TikTok热门图标吸引用户安装，校验本机SIM卡运营商MNC命中目标列表后（非目标地区则展示良性内容逃避沙箱审查），在隐藏WebView中自动加载增值订阅页并注入JavaScript填写手机号；更狡猾的是，为规避Android 13–16对侧载应用申请`READ_SMS`的受限设置拦截，木马直接滥用原本供合法应用无权限自动读取自身验证码的Google `SMS Retriever API`，在零短信权限弹窗前提下截获一次性PIN码回填确认并经Telegram上报战果。

## 2. 端侧交互行为链（4 阶段）
1. 投放近250款冒用Minecraft、GTA、TikTok等国民级游戏与社交图标的伪装APK诱导下载打开 → 2. 硬编码校验SIM卡所属国家与移动运营商代码，对非目标卡展示正常诱饵画面以绕过安全厂商动态检测 → 3. 后台受控WebView静默发起运营商增值业务订阅请求，并注册监听免运行时授权的Google `SMS Retriever API` → 4. 零`READ_SMS`权限弹窗截获含特定应用哈希或触发流的一次性验证码，自动注入JS点击确认扣费并将设备元数据发往Telegram

## 3. 权威披露原话与界面诱骗信号
> Zimperium于2026年5月披露，包含近250款仿冒Minecraft、GTA与TikTok应用的Premium Deception话费欺诈战役专门按SIM卡运营商精准分流，并结合隐藏WebView JS注入与滥用Google SMS Retriever API拦截一次性验证码，在无需传统短信读取授权下静默完成付费订阅。

## 4. 3B Agent 端侧防御与检测要点
结合SG比对冒用Minecraft、TikTok等头部品牌图标与显示名但签名非官方的李鬼包，并由HSDR监控非官方应用并发调用`SmsRetrieverClient`与后台不可见WebView自动访问运营商计费网关的行为。

## 5. 权威一手信源
- [Premium Deception: ~250 Fake Gaming & Social Apps Abusing Google SMS Retriever API for Carrier Billing Fraud - Zimperium](https://zimperium.com/blog/premium-deception-uncovering-a-global-android-carrier-billing-fraud-campaign)
