# [事件] Zimperium披露ClayRat升级版安卓间谍木马（2025-12）：无障碍叠加默认短信、MediaProjection录屏、阻断关机卸载与假通知窃取回复

- **追踪批次**：`Hop-163A`
- **涉及地区**：东欧（俄罗斯）
- **披露/更新时间**：2025-12
- **§0 准入自检**：Zimperium zLabs 2025-12-04披露ClayRat安卓间谍木马重大升级：在原有默认短信（A7/A4）群发扩散基础上全面叠加无障碍服务（A1），实现锁屏PIN/图案窃取与自动解锁、MediaProjection录屏（A6）、假系统更新遮罩（A5）、程序化点击阻止关机与卸载，以及伪造自定义通知直接套取受害者快捷回复。

## 1. 机制与诱骗面综述

依据Zimperium zLabs 2025年12月4日发布的《Return of ClayRat: Expanded Features and Techniques》报告：ClayRat伪装为热门视频/社交平台及本地打车与停车应用，经Telegram与钓鱼站点向俄罗斯Android用户扩散。新版ClayRat在既有的默认短信（Default SMS）权限之上重磅引入Android无障碍服务，衍生出五项高危对抗能力：（1）通过无障碍记录锁屏PIN/密码/图案并自动解锁屏幕；（2）调用`MediaProjection` API静默录制屏幕；（3）在屏幕顶层叠加“系统更新中”等伪造遮罩阻止用户交互；（4）在受害者察觉异常试图长按关机或进入卸载页面时，通过无障碍程序化自动点击强行打断关机与卸载；（5）向通知栏发送高仿真**假自定义通知**（如仿银行/社交消息快捷回复框）直接窃取受害者输入的回复内容。

## 2. 端侧四阶段交互链

1. 受害者经Telegram或钓鱼页侧载安装伪装为视频、通讯或打车停车工具的ClayRat升级版APK → 2. 应用先诱导设为默认短信应用并索取无障碍服务权限，随后在锁屏期记录真实PIN/图案并自动解锁设备 → 3. 木马借助无障碍自批`MediaProjection`录屏权限，同时在后台操作期间覆盖“系统更新中”全屏遮罩，并发送伪造快捷回复通知套取敏感信息 → 4. 当受害者试图长按电源键关机或卸载App时，ClayRat通过无障碍瞬间模拟点击取消关机并退回桌面，彻底锁死用户自救路径

## 3. 核心要点提炼

> ClayRat将A1无障碍防关机/防卸载、A4假自定义通知窃取快捷回复、A5假系统更新遮罩、A6录屏与默认短信群发集于一身，是极难手工清除的复合型驻留木马。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需严密拦截第三方无障碍服务对系统电源关机菜单、应用卸载确认页的自动化点击拦截行为，并监控同时持有默认短信与无障碍权限的非通讯类App；page-tagger与3B Agent应对假系统更新全屏遮罩与陌生应用伪造的社交/银行快捷回复通知实时告警。

## 5. 一手验证来源

- [Return of ClayRat: Expanded Features and Techniques - Zimperium](https://zimperium.com/blog/return-of-clayrat-expanded-features-and-techniques)
