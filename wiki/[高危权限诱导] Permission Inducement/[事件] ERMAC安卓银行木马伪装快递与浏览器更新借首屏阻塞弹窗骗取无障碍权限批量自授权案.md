---
title: "[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "波兰与欧美"
date: "2022-05"
hop: "Hop-83B"
ui_self_check: "受害者在运行伪装联邦快递或浏览器更新应用的安装后首屏界面时，被必须开启系统辅助服务以完成组件初始化或查看包裹状态的强阻断弹窗话术迫使，开启了无障碍服务权限并触发四十余项运行时权限的自动批准。"
---

# [事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行伪装联邦快递或浏览器更新应用的安装后首屏界面时，被必须开启系统辅助服务以完成组件初始化或查看包裹状态的强阻断弹窗话术迫使，开启了无障碍服务权限并触发四十余项运行时权限的自动批准。

## 1. 事件摘要与核心载体
安卓银行木马ERMAC伪装快递与浏览器更新应用，利用首屏阻塞式弹窗诱导开启无障碍服务，随后自动批量授权四十余项权限并向四百余款金融应用注入钓鱼覆盖层。

## 2. 端侧交互行为链（4 阶段）
1. 伪造快递物流与浏览器更新页面诱骗用户侧载恶意安卓应用 → 2. 首屏弹出强阻断提示诱导受害者跳转设置开启无障碍服务 → 3. 滥用无障碍接口自动启用悬浮窗并批量自授四十余项敏感权限 → 4. 隐藏桌面图标并针对四百余款网银与加密钱包弹出覆盖层窃取凭据

## 3. 权威披露原话与界面诱骗信号
> On installing the application, it prompts the user to turn on the Accessibility Service. When the victim grants this permission, it starts abusing services by auto-enabling overlay activity and auto-granting permissions.

## 4. 3B Agent 端侧防御与检测要点
安全智能体应监测无障碍服务开启后毫秒级自动点击系统权限弹窗的异常自动化序列，实时吊销其覆盖层绘制能力。

## 5. 权威一手信源
- [ERMAC Malware Back In Action: New Threats And Attack Methods - Cyble](https://cyble.com/blog/ermac-back-in-action/)
- [ERMAC - another Cerberus reborn - Threat Fabric](https://www.threatfabric.com/blogs/ermac-another-cerberus-reborn)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Ermac_GoogleUpdate_20Perms_AccesServiceTypo_51f9c37c|[sample] Android_Ermac_GoogleUpdate_20Perms_AccesServiceTypo_51f9c37c（Ermac银行木马仿Google Update：20权限+泄露AOSP密钥+无障碍类名拼写AccesService+设备管理与动态加载）]]（`sha256:51f9c37c3eec` · 本地实样已落盘）
- [[[sample] Ermac_HookAPP_d5ca7ba7]] — 经本地真机 UTG 完整复现的 Ermac 样本（`HookAPP`，2024-05），冷启动即弹全屏 Base64 解密 WebView 冒充 `Chrome Update Service`，伪造 `isAccessibilityTool=true` 并以 2s/3s 死循环重拉无障碍设置页叠加底部遮罩引导，同时内建 10 个大厂图标动态变脸别名。
- [[[sample] Ermac_HookAPP_AutoClickGrant_d2b5dd74]] — 2024 年真机 UTG 实测 Ermac 变体（`HookAPP`，`Chrome Update Service`），冷启动无界面直跳系统无障碍页并叠加远端 Base64 HTML 遮罩，每 3 秒死循环重拉、伪造 `isAccessibilityTool=true` 且据已装应用动态变脸成 10 款主流社交图标，更在授权瞬间借无障碍自点确认开关。
- [[[sample] Ermac_DataSensitiveNo_692e7b0f]] — 2024 年真机 UTG 实测 Ermac 样本（`HookAPP`），在无障碍配置中**同步伪造 `android:isAccessibilityTool="true"` 与 `accessibilityDataSensitive="no"`** 试图双重抹除 Android 13–14 系统“可查看敏感数据”警示，叠加远端 HTML 悬浮引导与 2s/3s `PendingIntent` 死循环。
- [[[sample] Ermac_SelfHideJSBridge_fe1be052]] — 2024 年真机 UTG 实测 Ermac 变体，冷启动零步调用 `setComponentEnabledSetting` 立即自禁用桌面入口并退出，随即在系统级全屏 WebView 悬浮窗中渲染 Base64 解密的 `Chrome Update Service` 页面经 JS 桥逼开伪造 `isAccessibilityTool=true` 的 `HookAPPService`。
