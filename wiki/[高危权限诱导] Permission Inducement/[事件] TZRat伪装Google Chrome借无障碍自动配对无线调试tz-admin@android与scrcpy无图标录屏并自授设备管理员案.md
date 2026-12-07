---
title: "[事件] TZRat伪装Google Chrome借无障碍自动配对无线调试tz-admin@android与scrcpy无图标录屏并自授设备管理员案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "罗马尼亚与阿联酋"
date: "2026-12"
hop: "Hop-115A"
ui_self_check: "受害者误装伪装Google Chrome的APK并开启无障碍权限后，手机在无任何录屏确认弹窗、无状态栏投屏图标下被通过无线调试配对tz-admin@android及scrcpy实时直播屏幕，同时被自授设备管理员且后台以1%音量循环播音保活阻挠卸载。"
---

# [事件] TZRat伪装Google Chrome借无障碍自动配对无线调试tz-admin@android与scrcpy无图标录屏并自授设备管理员案

## 0. §四.4 界面诱骗一句话自检
> 受害者误装伪装Google Chrome的APK并开启无障碍权限后，手机在无任何录屏确认弹窗、无状态栏投屏图标下被通过无线调试配对tz-admin@android及scrcpy实时直播屏幕，同时被自授设备管理员且后台以1%音量循环播音保活阻挠卸载。

## 1. 事件摘要与核心载体
ESET披露并于2026年12月由eSecurity Planet与Security Affairs报道的新型安卓远控木马TZRat（主要活跃于罗马尼亚与阿联酋，样本与控台含中文字符串）：样本伪装为Google Chrome诱导侧载并请求开启无障碍服务；获权后TZRat组合滥用系统原生工具链——借无障碍自动操作开发者选项与无线调试完成ADB配对（在已配对设备中留痕tz-admin@android）以获取Shell级特权，随即调用scrcpy将受害者屏幕实时视频流回传攻击者，全程绕过Android标准MediaProjection录屏授权弹窗且不显示状态栏投屏图标；此外木马还会自授设备管理员权限、借无障碍阻拦卸载操作，并循环播放仅1%音量的音频伪装成活跃媒体应用防止被系统清理。

## 2. 端侧交互行为链（4 阶段）
1. 伪装Google Chrome诱导受害者侧载安装并在界面引导下开启无障碍服务权限 → 2. 借无障碍自动操控系统设置配对无线调试（tz-admin@android）谋取ADB Shell级执行特权 → 3. 通过scrcpy在不触发系统录屏确认窗且隐藏状态栏投屏图标下实时直播屏幕并远程操控 → 4. 自授设备管理员权限结合无障碍阻断卸载，并以1%极低音量循环播音维持后台常驻

## 3. 权威披露核心信号与界面诱骗机制
> TZRat通过无障碍链式调用无线调试配对tz-admin@android与scrcpy实现无授权弹窗、无投屏图标的隐蔽实时录屏，并叠加设备管理员防卸载与1%音量播音保活。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR严格禁止无障碍服务自动操作无线调试配对界面，重点监控异常新增ADB配对设备（如tz-admin@android）、后台极低音量循环媒体保活及无障碍阻断卸载行为。

## 5. 权威一手信源
- [TZRat Android Malware Streams Victims' Screens Without a Consent Prompt - eSecurity Planet](https://www.esecurityplanet.com/malware/news-tzrat-android-malware-screen-streaming/)
- [TZRat Bypasses Android Protections to Spy on Users - Security Affairs](https://securityaffairs.com/204523/malware/tzrat-bypasses-android-protections-to-spy-on-users.html)
