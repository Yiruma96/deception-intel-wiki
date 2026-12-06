---
title: "[事件] Joker变种Enjoy SMS上架官方商店诱导设为默认短信应用及通知监听暗订增值业务案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-07"
hop: "Hop-96A"
ui_self_check: "用户从Google Play下载个性化美化短信应用Enjoy SMS，按首屏提示将其设为“系统默认短信应用”并放行通知监听后，每月话费账单莫名多出多笔从未手动确认过的海外WAP增值订阅扣费。"
---

# [事件] Joker变种Enjoy SMS上架官方商店诱导设为默认短信应用及通知监听暗订增值业务案

## 0. §四.4 界面诱骗一句话自检
> 用户从Google Play下载个性化美化短信应用Enjoy SMS，按首屏提示将其设为“系统默认短信应用”并放行通知监听后，每月话费账单莫名多出多笔从未手动确认过的海外WAP增值订阅扣费。

## 1. 事件摘要与核心载体
Zscaler ThreatLabz与趋势科技披露持续潜入Google Play官方商店的Joker（Bread）家族演进样本（如Enjoy SMS美化短信工具）：为绕过商店静态查杀，开发者将加密载荷深藏于伪装成Google电话号码格式库（`libphonenumber`）的资源路径内，并在应用上架后利用个性化短信收发功能自然地请求切换为系统默认短信应用（ROLE_SMS）及开启NotificationListenerService通知监听；获权后动态解密二阶段DEX，在后台隐蔽打开运营商WAP计费订购页面，自动截取确认短信或通知中的一次性PIN码填入网页按钮，全程零感知完成高额话费代扣订阅。

## 2. 端侧交互行为链（4 阶段）
1. 将恶意载荷伪装成libphonenumber静态数据文件混入美化短信应用Enjoy SMS通过Google Play审核 → 2. 用户启动应用体验主题短信功能时，顺理成章弹出系统ROLE_SMS对话框诱导设为默认短信客户端并开启通知监听 → 3. 运行时利用自身包名派生密钥解密隐藏载荷，切至移动数据网络在后台静默访问WAP付费订阅落地页 → 4. 通过默认短信接管权与NotificationListenerService直接拦截运营商下发的确认码自动填入网页点击订购

## 3. 权威披露原话与界面诱骗信号
> Zscaler与趋势科技研究指出，潜入Google Play的Joker变种Enjoy SMS将载荷隐藏在伪造的libphonenumber资源目录中，诱导用户将其设为系统默认短信应用并借助NotificationListenerService静默读取验证码自动点击完成WAP增值服务订阅。

## 4. 3B Agent 端侧防御与检测要点
结合SG深度扫描assets目录内伪装开源库路径的高熵加密DEX载荷，并由HSDR拦截新晋默认短信或通知监听应用在无用户触控交互窗口下并发加载运营商计费WebView及自动注入脚本的行为。

## 5. 权威一手信源
- [On Google Play: Joker (Enjoy SMS), Facestealer, & Coper Malware Requesting Default SMS App - Zscaler](https://www.zscaler.com/tw/blogs/security-research/joker-facestealer-and-coper-banking-malwares-google-play-store)
- [Joker Malware Abuses NotificationListenerService to Auto-Subscribe Premium WAP Services - Trend Micro](https://blog.trendmicro.com.tw/?p=67563)
