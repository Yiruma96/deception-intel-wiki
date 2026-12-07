# CYFIRMA剖析俄罗斯TaxiSpy银行远控木马（2026-03）：Firebase指令驱动无障碍与MediaProjection实时VNC控屏链

- **追踪批次**：`Hop-192A`（Android 高危权限诱导专项）
- **涉及地区**：俄罗斯 / 独联体
- **披露/更新时间**：2026-03-06
- **§0 准入自检**：具备完整App/界面诱骗环节（面向俄罗斯银行用户的Android远控木马TaxiSpy RAT，诱导侧载后同时索取无障碍服务与MediaProjection录屏授权，借Firebase推送指令与WebSocket建立类VNC实时画面流与远程操控），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

CYFIRMA于2026年3月披露面向俄罗斯金融用户的全功能Android银行远控木马`TaxiSpy RAT`。该家族通过仿冒常见出行/生活或金融服务App诱导受害者侧载，并引导开启Android无障碍服务（Accessibility Service）与屏幕录制（`MediaProjection`）双高危权限。攻击者以Firebase云消息推送作为唤醒与持久化指令通道，依托WebSocket构建低延迟类VNC实时远程访问会话，既可实时回传受害者手机屏幕画面，又能远程注入手势与点击操作完成网银资金划转。

## 2. 端侧四阶段交互链

1. **伪装应用侧载与诱导启动**：受害者通过钓鱼链接或即时通讯群组下载安装伪装成日常服务App的`TaxiSpy RAT`恶意APK。
2. **双高危权限连续诱导（无障碍+录屏）**：应用以“实名校验/远程协助”为借口，依次引导用户授予无障碍服务权限与`MediaProjection`实时屏幕捕获授权。
3. **Firebase推送唤醒与WebSocket实时VNC**：利用Firebase推送指令维持静默保活并按需唤醒远控会话，经WebSocket持续回传实时屏幕画面。
4. **端侧实时控屏与网银盗刷**：操作员借助无障碍手势注入能力在受害者设备上远程操作银行App、读取验证码并完成未授权转账。

## 3. 核心要点提炼

- 将“Firebase推送持久化指令 + `MediaProjection`实时录屏 + Accessibility远程手势注入”组合成完整的类VNC移动控屏链路。
- 相比单纯静态覆盖页，实时VNC控屏可动态应对俄罗斯主流银行App的生物识别提示、反自动化风控与界面改版。
- 端侧对非官方会议/投屏类侧载App同时申请`AccessibilityService`与`MediaProjection`的组合应实施最高级别阻断。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对非官方应用商店下载且同时声明无障碍服务与`FOREGROUND_SERVICE_MEDIA_PROJECTION`权限的APK触发高危侧载拦截。
- **HSDR（端侧行为检测）**：建立“Firebase消息唤醒 -> 后台拉起`MediaProjection`录屏 -> 经WebSocket高频上行视频流 -> 同步调用无障碍手势API操作银行App”的跨阶段控屏告警。
- **page-tagger（界面语义识别）**：识别诱导用户同意“立即开始录制或投射”系统录屏弹窗的伪装引导页与话术遮罩。
- **3B Agent（端侧智能决策）**：在用户准备为未知来源侧载App授予屏幕共享/录屏权限且该App已持有无障碍权限时，强制阻断并提示正在发生远程控屏盗刷。

## 5. 一手验证来源

- [Analysis of TaxiSpy RAT - Russian Banking - Focused Android Malware with Full Remote Control - CYFIRMA](https://www.cyfirma.com/research/taxispy-rat-analysis-of-taxispy-rat-russian-banking-focused-android-malware-with-full-remote-control/)
