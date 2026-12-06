---
title: "[APT] OSX.KitM持有真实Apple开发者ID签名零警告穿透Gatekeeper在目标Mac后台定时抓拍屏幕截图案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "北欧与涉政目标群体"
date: "2013-04"
hop: "Hop-95B"
ui_self_check: "涉政活动人士在Mac上收到伪装应用文件双击打开时，因文件带有真实有效的Apple Developer ID数字签名而未弹出任何Gatekeeper拦截提示，后台随即创建MacApps目录持续定时抓拍桌面屏幕准备外传。"
---

# [APT] OSX.KitM持有真实Apple开发者ID签名零警告穿透Gatekeeper在目标Mac后台定时抓拍屏幕截图案

## 0. §四.4 界面诱骗一句话自检
> 涉政活动人士在Mac上收到伪装应用文件双击打开时，因文件带有真实有效的Apple Developer ID数字签名而未弹出任何Gatekeeper拦截提示，后台随即创建MacApps目录持续定时抓拍桌面屏幕准备外传。

## 1. 事件摘要与核心载体
卡巴斯基与Intego联合记录早期开创滥用Apple官方开发者证书穿透Gatekeeper实施定向监控的代表样本OSX/KitM.A：在苹果默认启用Gatekeeper拦截未签名外部程序后，攻击者专门注册或盗用真实有效的Apple Developer ID对监控程序签名；当特定政治目标被诱骗双击打开伪装包时，macOS默认放行零警告启动，木马立即在用户目录创建隐蔽文件夹周期性抓取高清全屏截图以窥探邮件与加密会话。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者使用真实有效的Apple Developer ID开发者证书对定制macOS监控二进制完成代码签名 → 2. 通过定向社工渠道诱导高风险目标在Mac上下载并双击打开该伪装应用程序 → 3. 凭借有效开发者签名直接满足macOS默认Gatekeeper信任策略，全程零安全阻断弹窗静默运行 → 4. 注册开机自启并在本地MacApps目录按固定时间间隔连续抓拍整个桌面屏幕内容打包回传

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基威胁中心记录指出，间谍软件OSX/KitM.A在针对政治活动人士的定向攻击中携带真实有效的Apple Developer ID签名直接穿过Gatekeeper防线，在受感染Mac后台自动抓取桌面屏幕截图。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层坚持“有效开发者签名不等于屏幕隐私豁免”原则，凡首次运行的第三方签名应用无前台窗口却周期性调用屏幕图像捕获API写入本地缓存目录均须强制触发TCC核验与异常告警。

## 5. 权威一手信源
- [Kaspersky Threat Center: OSX/KitM.A Valid Apple Developer ID Gatekeeper Bypass & Screen Capture](https://www.kaspersky.com/resource-center/threats/threats-mac-virus-protection)
- [Intego Analysis of Targeted Mac Espionage Attacks & Persistence Artifacts](https://www.intego.com/mac-security-blog/new-targeted-attack-against-uyghur-mac-users-hitting-the-news/)
