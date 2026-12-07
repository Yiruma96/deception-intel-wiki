---
title: "[事件] Godfather Tech 2026安卓欺诈套件借设备管理员防卸载、14家支付商假PIN盘、通知监听截OTP与相册OCR活体录像案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-115A"
ui_self_check: "受害者侧载伪装应用并开启无障碍、设备管理员与通知监听权限后，应用立即隐藏桌面图标并申请各大国产及三星OEM自启白名单，随即按机内银行列表投射14家支付机构假PIN键盘、截获短信与推送OTP，并扫描相册证件及偷录前置活体视频。"
---

# [事件] Godfather Tech 2026安卓欺诈套件借设备管理员防卸载、14家支付商假PIN盘、通知监听截OTP与相册OCR活体录像案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装应用并开启无障碍、设备管理员与通知监听权限后，应用立即隐藏桌面图标并申请各大国产及三星OEM自启白名单，随即按机内银行列表投射14家支付机构假PIN键盘、截获短信与推送OTP，并扫描相册证件及偷录前置活体视频。

## 1. 事件摘要与核心载体
Spectrum Security于2026年11月披露Godfather Tech安卓金融欺诈工具套件的完整遥测与攻防特征：样本在获取设备管理员权限后通过setComponentEnabledSetting隐藏桌面图标并启用防卸载保护，同步适配小米、华为、荣耀、OPPO、vivo与三星的自启动及电池优化白名单；获权后利用QUERY_ALL_PACKAGES枚举全机应用并激活匹配覆盖层（含14家主流支付品牌的高仿假PIN键盘以套取卡号、支付密码与钱包助记词），叠加基于LiveKeysStrok谱系的无障碍键盘记录捕获锁屏PIN/图案、绑定NotificationListenerService与SMS广播双通道截获OTP，并批量扫描MediaStore相册执行OCR识别银行卡与身份证件及调用前置摄像头偷录活体校验视频供人脸重放。

## 2. 端侧交互行为链（4 阶段）
1. 诱导受害者侧载恶意APK并连贯批准无障碍、设备管理员、通知使用权与OEM电池白名单 → 2. 隐藏启动器图标并启用防卸载机制，同时枚举机内银行与钱包包名上报操作面板 → 3. 在目标金融应用启动时弹出14家支付机构高仿假PIN盘，并借无障碍捕获锁屏PIN与通知栏OTP → 4. 后台批量读取相册执行OCR提取证件卡号并驱动前置摄像头录制活体视频供远端刷脸盗刷

## 3. 权威披露核心信号与界面诱骗机制
> Godfather Tech将设备管理员防卸载、六大OEM白名单、14家支付机构假PIN盘、NotificationListenerService截码与相册OCR及前置活体录像整合为全链路端侧接管套件。

## 4. 3B Agent 端侧防御与检测要点
依托SG + HSDR对非系统应用同时触发设备管理员激活、隐藏图标、NotificationListenerService监听金融通知以及非相册类应用批量MediaStore OCR扫描与静默前置录像的行为实施联防阻断。

## 5. 权威一手信源
- [Godfather Tech Android fraud toolkit threat: detection, logs and IOCs - Spectrum Security](https://www.spectrum.security/threats/godfather-tech-android-fraud-toolkit)
