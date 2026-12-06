---
title: "[事件] 逾六万款伪装免费VPN与破解软件的安卓无启动器木马借安装完成打开按钮弹出区域不可用假卸载框潜伏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-06"
hop: "Hop-108A"
ui_self_check: "搜索下载的免费VPN或去广告破解软件在安装完成点击“打开”后，立即弹出“Application is unavailable in your region... Tap OK to uninstall”提示框，点击OK后图标消失但木马并未卸载而是沉入应用列表最底部潜伏。"
---

# [事件] 逾六万款伪装免费VPN与破解软件的安卓无启动器木马借安装完成打开按钮弹出区域不可用假卸载框潜伏案

## 0. §四.4 界面诱骗一句话自检
> 搜索下载的免费VPN或去广告破解软件在安装完成点击“打开”后，立即弹出“Application is unavailable in your region... Tap OK to uninstall”提示框，点击OK后图标消失但木马并未卸载而是沉入应用列表最底部潜伏。

## 1. 事件摘要与核心载体
Bitdefender 异常检测团队披露一起波及全球逾 `60,000` 个独立样本的自动化安卓恶意伪装行动。针对 Android 11（`API 30`）起禁止注册桌面启动器（Launcher）后动态隐藏图标的系统限制，攻击者将木马伪装成免费 VPN、YouTube/TikTok 去广告版、破解工具与假安全软件通过第三方搜索重定向分发，且在清单中完全不注册任何 `CATEGORY_LAUNCHER` 入口；木马仅依赖系统安装器最后一屏的“打开（`Open`）”按钮完成首次自启，随即弹出伪造区域不可用报错框诱骗点击“OK 卸载”，实则利用特殊 UTF-8 字符应用名沉底潜伏，静默休眠后周期性唤醒投送全屏欺诈广告与凭证钓鱼页。

## 2. 端侧交互行为链（4 阶段）
1. **L0 热门免费VPN与破解词搜索劫持**：用户搜索免费 VPN、解锁版工具或去广告客户端时经广告重定向下载伪装 APK。
2. **L1 零启动器规避API 30图标强显**：APK 不声明桌面图标入口，完全借用安卓原生安装成功页底部的“打开（`Open`）”按钮诱导用户触发首次执行。
3. **L2 假区域不可用卸载弹窗欺骗**：首屏弹出 `"Application is unavailable in your region from where the app serves. Tap OK to uninstall"`，用户点击 `OK` 后窗口关闭且桌面无图标，误以为已自动清理。
4. **L3–L4 UTF-8沉底隐身与解锁唤醒**：利用高码位 UTF-8 字符命名排在“已安装应用”列表最末端逃避排查，休眠 2 小时后监听开机与手机解锁广播持续弹窗获利。

## 3. 权威披露原话与界面诱骗信号
> 逆向分析揭示，攻击者巧妙利用不注册任何 Launcher Activity 绕过 API 30 图标隐藏禁令，配合系统安装末屏 Open 按钮与伪造区域不可用卸载提示完成心理欺骗，并以特殊 UTF-8 标签将自身藏匿于应用列表末尾。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：重点标记无 `CATEGORY_LAUNCHER` 却包含开机/解锁广播接收器、定时唤醒与首字节高码位 UTF-8 `android:label` 的非系统插件包。
- **page-tagger（页面打标）**：识别首次启动即展示“当前地区不可用/版本不兼容，点击确定卸载”却未调用真实系统卸载 Intent `ACTION_DELETE` 的欺骗弹窗。
- **HSDR + 3B Agent**：对安装后首启 5 秒内即自退且无桌面图标的侧载应用主动在状态栏弹出“发现无图标驻留应用，一键彻底卸载”守护卡片。

## 5. 权威一手信源
- [Tens of Thousands of Compromised Free VPN & Modded Android Apps Hiding via Launcherless Fake Uninstall Prompts - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/tens-of-thousands-of-compromised-android-apps-found-by-bitdefender-anomaly-detection-technology)
