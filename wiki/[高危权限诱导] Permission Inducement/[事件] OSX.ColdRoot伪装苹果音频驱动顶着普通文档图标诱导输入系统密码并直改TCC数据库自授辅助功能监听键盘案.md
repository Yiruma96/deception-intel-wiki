---
title: "[事件] OSX.ColdRoot伪装苹果音频驱动顶着普通文档图标诱导输入系统密码并直改TCC数据库自授辅助功能监听键盘案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-02"
hop: "Hop-91B"
ui_self_check: "受害者在访达双击看似普通文本文档图标的文件（实为com.apple.audio.driver.app）后，屏幕弹出标准macOS身份验证密码框且输完密码后无任何文档打开，后台却改写TCC.db自授辅助功能全量记录网银按键。"
---

# [事件] OSX.ColdRoot伪装苹果音频驱动顶着普通文档图标诱导输入系统密码并直改TCC数据库自授辅助功能监听键盘案

## 0. §四.4 界面诱骗一句话自检
> 受害者在访达双击看似普通文本文档图标的文件（实为com.apple.audio.driver.app）后，屏幕弹出标准macOS身份验证密码框且输完密码后无任何文档打开，后台却改写TCC.db自授辅助功能全量记录网银按键。

## 1. 事件摘要与核心载体
Objective-See揭露长期零检出的跨平台远控木马OSX/ColdRoot：攻击者将UPX加壳的Pascal编译二进制封装为名为com.apple.audio.driver.app的无签名应用包，刻意选用macOS标准空白文档图标诱骗用户双击；运行瞬间直接弹出标准系统身份验证密码窗索取管理员凭据，一旦用户输入密码，前台不展示任何界面，后台立即注册root级LaunchDaemon驻留并直接修改系统隐私数据库TCC.db将自身加入辅助功能（Accessibility）白名单，静默开启全局键盘记录与远程桌面控制。

## 2. 端侧交互行为链（4 阶段）
1. 将伪装苹果音频驱动包名的无签名应用赋予标准macOS文档图标诱骗受害者双击打开 → 2. 启动即刻弹出标准系统权限认证窗口诱导用户输入本机账号与管理员密码而无后续前台反馈 → 3. 借窃得的管理员权限向/Library/LaunchDaemons写入plist实现开机root级持久化自启动 → 4. 直接篡改系统隐私库TCC.db为自身授予辅助功能（Accessibility）权限实时记录网银密码按键并开启远控

## 3. 权威披露原话与界面诱骗信号
> Masquerading with macOS's standard document icon as 'com.apple.audio.driver.app', ColdRoot displays an authentication prompt requesting user credentials, persists as a root LaunchDaemon, and modifies TCC.db to add itself as an Accessibility application for keylogging and remote desktop control.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截顶着文档图标却冒用com.apple.*包名的无签名应用包，严禁任何非tccd系统进程利用提权句柄直接执行SQL篡改TCC.db辅助功能授权表。

## 5. 权威一手信源
- [Tearing Apart the Undetected (OSX)Coldroot RAT - Objective-See](https://objective-see.org/blog/blog_0x2A.html)
- [macOS Malware Encyclopedia: Coldroot Document Icon Lure and TCC.db Modification](https://macos.checkpoint.com/category/Trojan.html)
