# [事件] Apple官方ScreenCaptureKit与SCContentSharingPicker系统选择器（macOS 14+）：细粒度窗口共享UI对抗全屏录屏诱权

- **追踪批次**：`Hop-157B`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Apple开发者官方文档ScreenCaptureKit与SCContentSharingPicker明确macOS 14+由系统原生接管内容共享选择器UI实现单窗口/单显示器细粒度授权，直接反衬出恶意远控与假面试App刻意绕开细粒度选择器、强诱用户前往系统设置开启永久全局“屏幕录制”TCC权限的M1诱骗套路。

## 1. 机制与诱骗面综述

综合Apple Developer官方《ScreenCaptureKit》与《SCContentSharingPicker》规范：Apple推出高性能`ScreenCaptureKit`框架替代旧式录屏路径且无需构建独立广播扩展；自macOS 14 Sonoma起更引入`SCContentSharingPicker.shared`系统原生共享选择器UI，允许用户按需挑选单个窗口、单个应用或指定显示器与音频流，将内容暴露面收敛至最小必要范围。然而在野macOS间谍软件、假远程面试客户端与假客服远控木马刻意回避`SCContentSharingPicker`的细粒度临时共享，反而通过内置图文教程强迫用户进入“系统设置 > 隐私与安全性 > 屏幕与系统音频录制”永久勾选整机全屏录制权限，甚至配合辅助功能/输入监控权限实现长期静默全屏窃密与银行界面偷窥。

## 2. 端侧四阶段交互链

1. 攻击者以“线上技术面试/远程协作评审/客服排障”为由，诱导macOS用户下载并运行仿冒会议或共享客户端 → 2. 该客户端故意不调用系统原生`SCContentSharingPicker`单窗口选择界面，而是全屏弹出图文指引“当前版本需在系统设置中开启完整屏幕录制权限方可共享画面” → 3. 受害者在“系统设置 > 隐私与安全性 > 屏幕录制”中手动勾选该应用并按提示重启客户端，无意间授予了整机持续录屏能力 → 4. 会议结束后恶意进程常驻后台静默截屏/录屏，持续窃取受害者的聊天记录、代码仓库、验证码与网银操作画面

## 3. 核心要点提炼

> macOS 14+ `SCContentSharingPicker`已原生支持细粒度窗口共享，凡轻度协作/面试/演示类App却强迫用户赴系统设置永久开启全局屏幕录制TCC权限，均具备显著M1过度诱权特征。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态分析中区分调用`SCContentSharingPicker`细粒度接口与直接拉起全局录屏TCC引导的差异；HSDR需对非白名单新装应用在获取屏幕录制权限后于无活动会议窗口期间持续采集帧缓冲区的静默录屏行为触发阻断；page-tagger与3B Agent应识别“必须开启全局屏幕录制并重启应用”的图文诱导页并预警。

## 5. 一手验证来源

- [ScreenCaptureKit | Apple Developer Documentation](https://developer.apple.com/documentation/screencapturekit)
- [SCContentSharingPicker | Apple Developer Documentation](https://developer.apple.com/documentation/screencapturekit/sccontentsharingpicker)
