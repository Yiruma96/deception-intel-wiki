---
title: "[事件] LongKong银行远控木马伪装马来西亚货到付款与兼职PDF应用诱开无障碍自授设备管理员防卸载并窃取DuitNow设备绑定PIN案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "马来西亚（针对DuitNow与Secure TAC本机审批体系）"
date: "2026-10"
hop: "Hop-102A"
ui_self_check: "马来西亚受害者点击社媒广告或WhatsApp发来的货到付款快递、兼职或PDF阅读器APK并开启无障碍服务后，应用自动隐藏图标、激活设备管理员阻止卸载，并在黑屏遮罩下绕过网银防截屏保护实时串流屏幕，直接在本机盗用6位安全PIN码秒转DuitNow资金。"
---

# [事件] LongKong银行远控木马伪装马来西亚货到付款与兼职PDF应用诱开无障碍自授设备管理员防卸载并窃取DuitNow设备绑定PIN案

## 0. §四.4 界面诱骗一句话自检
> 马来西亚受害者点击社媒广告或WhatsApp发来的货到付款快递、兼职或PDF阅读器APK并开启无障碍服务后，应用自动隐藏图标、激活设备管理员阻止卸载，并在黑屏遮罩下绕过网银防截屏保护实时串流屏幕，直接在本机盗用6位安全PIN码秒转DuitNow资金。

## 1. 事件摘要与核心载体
马来西亚国家计算机应急响应中心（MyCERT）在`MA-1482.102026`紧急安全公告中拆解专门针对“废除短信OTP、全面切换本机应用内审批（Secure TAC + 6位设备绑定PIN）”新金融风控体系定制的活跃远控木马`LongKong`：攻击者通过社媒广告与WhatsApp以货到付款（COD）、快递（`Delivery4U`）、兼职（`KerjaExpress`）、促销及PDF/更新工具为饵诱导侧载；应用伪装成系统组件诱导用户开启无障碍服务后，立即将自身设为**设备管理员（Device Administrator）**抵抗卸载、隐藏桌面图标，并在用户手动撤销权限时自动重新授权；当受害者打开本机手机银行时弹出高仿登录与6位PIN覆盖层，随后开启黑屏模式并通过绕过银行`FLAG_SECURE`防截屏标志的H.264实时投屏直接在受害者已绑定的授信真机上发起`DuitNow`即时转账，数分钟内经多层钱骡账户洗空存款。

## 2. 端侧交互行为链（4 阶段）
1. 借社媒广告与WhatsApp投放伪装货到付款快递、兼职招聘及PDF阅读器的侧载APK，启动后冒充系统或商店组件诱导开启无障碍服务 → 2. 无障碍联动自动激活`Device Administrator`设备管理员防卸载特权、隐藏或伪装桌面图标，并持续监控自动重授任何被用户手动关闭的权限 → 3. 在真机网银上方绘制高仿覆盖层捕获账号与6位交易审批PIN码（突破短信OTP退役后的设备绑定认证防线） → 4. 拉起黑屏遮罩掩人耳目，借绕过`FLAG_SECURE`的H.264实时屏幕流在受害者授信手机本机静默操控网银通过`DuitNow`秒级转走资金

## 3. 权威披露原话与界面诱骗信号
> MyCERT安全公告（MA-1482.102026）指出，活跃于马来西亚的LongKong远控木马针对银行淘汰短信OTP转向设备绑定审批的机制，借快递兼职与PDF诱饵骗取无障碍权限后自设设备管理员抗卸载、自动重授被撤权限，并绕过secure-flag实施H.264黑屏实时控屏盗刷DuitNow。

## 4. 3B Agent 端侧防御与检测要点
针对已实施本机App内审批（Secure TAC）的移动银行体系，端侧3B Agent须在交易签名瞬间联合核验“非商店侧载应用持有无障碍 + 激活Device Admin + 并发黑屏遮罩与H.264屏幕流采集”特征并立即冻结`DuitNow`等即时转账会话。

## 5. 权威一手信源
- [MyCERT Advisory MA-1482.102026: Active LongKong Android Banking Trojan Campaign Targeting Malaysians via Sideloaded Apps](https://mycert.org.my/portal/advisory?id=MA-1482.102026)
