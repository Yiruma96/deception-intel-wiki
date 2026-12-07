# Zimperium披露俄罗斯Fantasy Hub安卓远控MaaS（2025-11）：假Play页、默认短信角色劫持与WebRTC音视频监控链

- **追踪批次**：`Hop-198A`（Android 高危权限诱导专项）
- **涉及地区**：俄罗斯 / 俄语区
- **披露/更新时间**：2025-11-06
- **§0 准入自检**：具备完整App/界面诱骗环节（俄罗斯MaaS远控木马Fantasy Hub向租户提供搭建假Google Play页面与定制假App主题的视频教程，诱骗受害者授予默认SMS应用角色以截获2FA短信、拦截/回复/删除通知、弹出仿冒Alfa/PSB/Tbank/Sber假银行窗口并开启WebRTC实时音视频监控），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Zimperium zLabs于2025年11月曝光在俄语地下渠道以订阅制MaaS模式售卖的Android远控木马`Fantasy Hub`（卖家将受害者称为“mammoths”，并提供自动化机器人、定制主题假App视频教程及假Google Play页面生成指引）。该木马重点瞄准Alfa、PSB、Tbank与Sber等俄罗斯主流银行用户，除弹出高仿银行假窗口窃取登录凭据外，还专门滥用Android默认短信处理角色（Default SMS Handler Role）截获双因素验证码，支持拦截、自动回复及删除来信通知，批量窃取相册音视频、通话记录与通讯录，并借助WebRTC建立实时音视频串流与远程偷拍功能。

## 2. 端侧四阶段交互链

1. **假Google Play落地页与定制主题假App侧载**：租户按卖家视频教程生成仿冒Google Play页面与定制外观APK，诱骗目标侧载并绕过安装限制。
2. **诱导接管默认短信角色与通知/音视频权限**：恶意应用引导受害者将其设为默认短信应用（`ROLE_SMS`），并同步索取通知监听、摄像头、麦克风与相册存储权限。
3. **仿冒四大俄语银行假窗口收割凭据与2FA**：检测到受害者使用Alfa、PSB、Tbank或Sber等银行服务时弹出高仿窗口窃密，同时借默认短信与通知权限静默拦截并删除银行安全提醒。
4. **WebRTC实时音视频监控与全量隐私外泄**：后台开启WebRTC实时音视频流监控与远程拍照，批量外传短信、通话记录、通讯录及媒体文件。

## 3. 核心要点提炼

- 精准命中Android“默认短信角色劫持（A7）”与“通知监听/删除（A4）”两大高危权限诱导面，且直接以俄语MaaS视频教程实现低门槛规模化普及。
- 集成WebRTC实时音视频串流与远程偷拍，使其同时对个人金融账户与企业BYOD移动办公构成严重间谍威胁。
- 非系统短信类应用申请切换为默认SMS处理角色（`ROLE_SMS`）是极高置信度的端侧阻断锚点。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对非官方来源且声明具备默认SMS应用（`SMS_DELIVER`/`RESPOND_VIA_MESSAGE`）与通知监听能力的侧载APK实施强拦截。
- **HSDR（端侧行为检测）**：监控新装侧载应用请求接管默认短信角色、静默删除银行通知栏消息并建立后台WebRTC音视频外连通道的复合链。
- **page-tagger（界面语义识别）**：识别仿冒Google Play安装引导页、诱导将未知应用设为“默认短信应用”的欺诈提示框及仿冒Alfa/Sber/Tbank的假银行窗口。
- **3B Agent（端侧智能决策）**：在用户准备把非正规通信类的侧载应用设为系统默认短信应用时强制弹出红色防诈阻断卡片，明确提示其将接管全部银行验证码。

## 5. 一手验证来源

- [Fantasy Hub: Another Russian Based RAT as M-a-a-S - Zimperium](https://zimperium.com/blog/fantasy-hub-another-russian-based-rat-as-m-a-a-s)
