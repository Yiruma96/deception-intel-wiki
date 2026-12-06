---
title: "[事件] Infiniti Stealer借假人机验证诱导终端拉取Nuitka原生载荷剥离隔离属性并调AppleScript关窗灭迹案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-98B"
ui_self_check: "Mac用户遇到假冒Cloudflare“手动人机验证”网页按指引打开Spotlight启动终端粘贴命令回车后，终端窗口在一秒内被AppleScript自动关闭看似无事发生，后台8.6MB的Nuitka编译原生窃密器已剥离隔离标志搬空钥匙串与.env密钥。"
---

# [事件] Infiniti Stealer借假人机验证诱导终端拉取Nuitka原生载荷剥离隔离属性并调AppleScript关窗灭迹案

## 0. §四.4 界面诱骗一句话自检
> Mac用户遇到假冒Cloudflare“手动人机验证”网页按指引打开Spotlight启动终端粘贴命令回车后，终端窗口在一秒内被AppleScript自动关闭看似无事发生，后台8.6MB的Nuitka编译原生窃密器已剥离隔离标志搬空钥匙串与.env密钥。

## 1. 事件摘要与核心载体
Malwarebytes于2026年3月披露首款将虚假人机验证终端诱导（ClickFix）与Nuitka C级编译Python 3.11原生Mach-O载荷结合的macOS窃密活动Infiniti Stealer：受害者在网页勾选“我不是机器人”后被要求按“手动验证步骤”唤起Spotlight打开Terminal粘贴执行Base64解码的`curl`脚本；一阶段Bash加载器将约8.6 MB（运行时解压达35 MB）经Nuitka `--onefile`编译为原生Apple Silicon代码的`UpdateHelper.bin`写入`/tmp`，主动执行`xattr -dr com.apple.quarantine`剥离隔离属性并以`nohup`后台拉起，紧接着调用AppleScript自动关闭用户的Terminal窗口擦除视觉犯罪现场，静默窃取浏览器凭据、macOS钥匙串、开发者`.env`明文密钥及实时屏幕截图。

## 2. 端侧交互行为链（4 阶段）
1. 网页弹出紧急更新与仿冒Cloudflare人机验证框，勾选后引导Mac用户打开Spotlight搜索启动Terminal粘贴单行验证脚本 → 2. 一阶段Bash脚本向`/tmp`释放经Nuitka编译为C原生Apple Silicon二进制的`UpdateHelper.bin`，规避常规Python脚本查杀 → 3. 执行`xattr -dr com.apple.quarantine`清除Gatekeeper隔离标志并通过环境变量传入C2令牌以`nohup`脱离终端后台运行 → 4. 立即调用AppleScript自动关闭前台Terminal窗口掩盖痕迹，反沙箱延迟后批量窃取钥匙串、钱包、开发者`.env`文件与屏幕截图

## 3. 权威披露原话与界面诱骗信号
> Malwarebytes威胁情报指出，2026年3月现身的Infiniti Stealer借假Cloudflare验证诱导用户在终端粘贴命令后，向/tmp落地Nuitka编译的原生Mach-O载荷UpdateHelper.bin，执行xattr移除quarantine隔离标志并调用AppleScript自动关闭终端窗口，隐蔽窃取钥匙串、.env密钥及屏幕截图。

## 4. 3B Agent 端侧防御与检测要点
结合HSDR监测由Terminal子进程向`/tmp`落地带Nuitka `KAY(`魔数头的Mach-O文件、连贯调用`xattr -dr com.apple.quarantine`并通过`osascript`主动关闭Terminal宿主窗口的灭迹行为链。

## 5. 权威一手信源
- [Infiniti Stealer: New macOS Infostealer Using Fake CAPTCHA, Nuitka Binary, xattr & AppleScript Terminal Close - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/03/infiniti-stealer-a-new-macos-infostealer-using-clickfix-and-python-nuitka)
