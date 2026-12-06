---
title: "[事件] TaxiSpy安卓间谍木马诱导激活设备管理员与无障碍及MediaProjection构建WebSocket实时控屏窃密链案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-108A"
ui_self_check: "伪装实用工具安装后连续索要设备管理员、无障碍与屏幕录制投影确认框，借助FCM推送唤醒后台WebSocket实时投屏并在网银与锁屏激活时截获PIN码。"
---

# [事件] TaxiSpy安卓间谍木马诱导激活设备管理员与无障碍及MediaProjection构建WebSocket实时控屏窃密链案

## 0. §四.4 界面诱骗一句话自检
> 伪装实用工具安装后连续索要设备管理员、无障碍与屏幕录制投影确认框，借助FCM推送唤醒后台WebSocket实时投屏并在网银与锁屏激活时截获PIN码。

## 1. 事件摘要与核心载体
CYFIRMA 披露的移动威胁分析拆解了集被动窃密与主动实时控屏于一体的安卓木马框架 `TaxiSpy`。该木马通过钓鱼渠道诱导安装后，首先索取 `Device Administrator`（`T1626.001`）与常驻前台服务权限阻止用户卸载，继而引导受害者开启无障碍服务并点击放行 `MediaProjection` 录屏授权弹窗；一旦获权，木马通过 WebSocket 建立类 VNC 实时屏幕流传输，配合加密目标包名清单在网银、政务、电商与加密钱包激活时精准记录按键、锁屏 PIN 及通知栏/短信中的一次性密码（OTP）。

## 2. 端侧交互行为链（4 阶段）
1. **L0 钓鱼投递与防卸载锚定**：经钓鱼链接诱导侧载安装，首轮弹窗诱骗用户激活设备管理员权限并拉起常驻前台服务阻断常规卸载路径。
2. **L1–L2 无障碍与录屏双授权诱导**：引导进入系统设置开启无障碍辅助，并弹出系统 `MediaProjection` 屏幕捕获确认框诱导点击“立即开始”。
3. **L3 FCM唤醒与WebSocket类VNC投屏**：集成 Firebase Cloud Messaging（FCM）作为辅助唤醒通道，按需在后台建立 WebSocket 实时推流屏幕画面并监听用户交互。
4. **L4 金融包名匹配与PIN/OTP收割**：解密内置高价值包名列表，在锁屏或网银前台运行时截获按键流、剪贴板及短信/通知栏 OTP 批量回传 C2。

## 3. 权威披露原话与界面诱骗信号
> 技术剖析表明，TaxiSpy 将设备管理员防卸载、无障碍输入捕获、MediaProjection WebSocket 实时画面流与 FCM 远端唤醒深度耦合，形成针对网银、政务与加密钱包的闭环端侧接管框架。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：识别同时声明 `BIND_DEVICE_ADMIN`、`BIND_ACCESSIBILITY_SERVICE`、前台 `mediaProjection` 服务及 FCM 指令接收器的高危组合。
- **page-tagger（页面打标）**：标记非会议/非投屏类应用连续请求设备管理员与 `MediaProjection` 屏幕共享的异常引导页。
- **HSDR + 3B Agent**：当后台存在活动 `MediaProjection` 会话且前台切入金融支付或锁屏输入态时，强制遮蔽敏感图层并弹出端侧风险阻断卡。

## 5. 权威一手信源
- [CYFIRMA Weekly Intelligence Report: TaxiSpy Device Administrator, Accessibility & MediaProjection WebSocket VNC Framework](https://www.cyfirma.com/news/weekly-intelligence-report-05-march-2026/)
