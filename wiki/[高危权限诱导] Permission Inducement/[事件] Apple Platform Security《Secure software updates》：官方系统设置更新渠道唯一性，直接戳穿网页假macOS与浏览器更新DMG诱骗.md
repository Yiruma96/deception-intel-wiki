---
title: "[事件] Apple Platform Security《Secure software updates》：官方系统设置更新渠道唯一性，直接戳穿网页假macOS与浏览器更新DMG诱骗"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-02"
hop: "Hop-147B"
ui_self_check: "Apple官方安全软件更新文档明确macOS正规系统与安全更新仅通过“系统设置 > 通用 > 软件更新”无线分发校验，构成端侧识别网页弹窗假“macOS紧急安全更新/Safari更新.dmg”诱骗的最直接权威准则。"
---

# [事件] Apple Platform Security《Secure software updates》：官方系统设置更新渠道唯一性，直接戳穿网页假macOS与浏览器更新DMG诱骗

## 0. §四.4 界面诱骗一句话自检
> Apple官方安全软件更新文档明确macOS正规系统与安全更新仅通过“系统设置 > 通用 > 软件更新”无线分发校验，构成端侧识别网页弹窗假“macOS紧急安全更新/Safari更新.dmg”诱骗的最直接权威准则。

## 1. 事件摘要与核心载体
Apple官方《Secure software updates》明确了Apple全平台软件与安全更新的唯一官方分发与校验路径：Mac用户仅通过“系统设置（macOS 13+）”或“系统偏好设置（macOS 12及更早）”接收并验证经Apple签名的无线系统更新，绝不会通过第三方网页弹窗、广告位或下载站分发名为“macOS_Update.dmg / Safari_Security_Patch.pkg”的安装包。反观AMOS、ClearFake、ClickFix与假浏览器更新水坑攻击，最经久不衰的诱饵正是伪造“您的macOS/Safari/Chrome版本过低存在高危漏洞，请点击立即下载更新补丁”全屏弹窗，诱骗受害者下载执行恶意DMG或复制终端命令。

## 2. 端侧交互行为链（4 阶段）
1. 被入侵的合法网站或恶意SEO广告页弹出全屏仿系统通知：“检测到macOS/Safari关键安全更新，点击下载Update.dmg” → 2. 受害者未通过macOS“系统设置”核验，直接点击网页按钮下载伪装更新包并按页面图文指引右键打开绕过Gatekeeper，或复制假更新终端命令执行 → 3. 假更新器启动后随即弹出osascript假密码框盗取登录口令并批量窃取钥匙串、浏览器Cookie与加密货币钱包 → 4. 端侧page-tagger与3B Agent可直接依据“网页声称macOS/Safari系统更新并触发DMG/PKG下载或终端复制”这一高置信度逻辑背离实现零误报拦截

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方明确macOS系统更新仅经由系统设置分发校验，任何网页弹窗诱导下载DMG/PKG或粘贴终端命令安装“系统/Safari更新”均为确定性诱骗。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与HSDR应将浏览器网页展示“macOS/Safari/系统紧急更新”视觉模板并伴随下载.dmg/.pkg或复制剪贴板命令的行为直接判定为高危假更新木马阻断。

## 5. 权威一手信源
- [Secure software updates - Apple Support](https://support.apple.com/guide/security/secure-software-updates-secf683e0b36/web)
