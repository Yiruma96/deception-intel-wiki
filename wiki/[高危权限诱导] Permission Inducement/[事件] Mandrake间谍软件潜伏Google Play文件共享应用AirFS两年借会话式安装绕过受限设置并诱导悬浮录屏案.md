---
title: "[事件] Mandrake间谍软件潜伏Google Play文件共享应用AirFS两年借会话式安装绕过受限设置并诱导悬浮录屏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美与拉美"
date: "2024-07"
hop: "Hop-91A"
ui_self_check: "用户从Google Play安装上线两年、下载逾三万次的文件共享工具AirFS后，应用通过会话式包安装器释放核心组件绕过Android 13受限设置，接连弹出通知诱导开启悬浮窗覆盖与屏幕录制。"
---

# [事件] Mandrake间谍软件潜伏Google Play文件共享应用AirFS两年借会话式安装绕过受限设置并诱导悬浮录屏案

## 0. §四.4 界面诱骗一句话自检
> 用户从Google Play安装上线两年、下载逾三万次的文件共享工具AirFS后，应用通过会话式包安装器释放核心组件绕过Android 13受限设置，接连弹出通知诱导开启悬浮窗覆盖与屏幕录制。

## 1. 事件摘要与核心载体
卡巴斯基披露老牌高级安卓间谍平台Mandrake重返Google Play潜伏长达两年（累计逾3.2万次下载，代表应用为文件快传工具AirFS）：第一阶段商店外壳将恶意逻辑深藏于高强度混淆Native库中躲过零检出审查，运行后解密加载器并使用Session-based会话式包安装器绕过Android 13“受限设置”封锁，随后弹出通知诱导用户批准SYSTEM_ALERT_WINDOW悬浮窗覆盖与屏幕录制权限，进而投放定制WebView钓鱼层窃密并隐藏自身图标。

## 2. 端侧交互行为链（4 阶段）
1. 伪装Wi-Fi文件共享工具AirFS等五款实用软件上架Google Play潜伏两年吸纳逾三万真实用户 → 2. Native层解密资产目录加载器并调用Session-based会话式安装器绕过Android 13受限设置限制 → 3. 发送状态栏通知并弹窗诱导用户授予悬浮窗绘制（Draw Overlays）及屏幕捕获等核心监控特权 → 4. 隐藏应用图标后按指令在目标金融社交应用上方覆盖交互式钓鱼WebView窃密并全程录屏控机

## 3. 权威披露原话与界面诱骗信号
> Remaining undetected on Google Play for two years in apps like AirFS with over 32,000 downloads, the new Mandrake spyware processes secondary installation with a session-based package installer to bypass Android 13's Restricted Settings before requesting overlay and screen recording permissions.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR审计官方商店应用从加密Assets释放未上架子APK并调用Session安装接口的动态热加载链，阻断其后续连续索取悬浮窗与录屏权限。

## 5. 权威一手信源
- [New Mandrake Android Spyware Version Discovered on Google Play - Kaspersky Securelist](https://securelist.com/mandrake-apps-return-to-google-play/113147/)
- [New Mandrake Spyware Found in Google Play Store Apps After Two Years](https://thehackernews.com/2024/07/new-mandrake-spyware-found-in-google.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Unattr2026_TikTok18_SDK36_ZeroA11y_50Aliases_a1416a25|[sample] Android_Unattr2026_TikTok18_SDK36_ZeroA11y_50Aliases_a1416a25（2026 Android 16 SDK 36 零无障碍投放器TikTok18+：4类零宽字符+50个良性Activity别名+Session安装+VPN+SVLT加密载荷）]]（`sha256:a1416a250bf7` · 本地实样已落盘）
