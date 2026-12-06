---
title: "[APT] OSX.Crisis商业监控木马伪装AdobeFlashPlayer跨平台Java小程序弹出安装授权框植入隐藏Rootkit案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2012-07"
hop: "Hop-90B"
ui_self_check: "受害者访问水坑或定向网页时弹出名为adobe或AdobeFlashPlayer的Java小程序运行授权警告框，点击允许运行后程序识别macOS环境静默释放间谍后门抓取Skype与聊天隐私。"
---

# [APT] OSX.Crisis商业监控木马伪装AdobeFlashPlayer跨平台Java小程序弹出安装授权框植入隐藏Rootkit案

## 0. §四.4 界面诱骗一句话自检
> 受害者访问水坑或定向网页时弹出名为adobe或AdobeFlashPlayer的Java小程序运行授权警告框，点击允许运行后程序识别macOS环境静默释放间谍后门抓取Skype与聊天隐私。

## 1. 事件摘要与核心载体
Intego与卡巴斯基剖析关联HackingTeam商业监控武器库的高级跨平台间谍木马OSX/Crisis（又名Morcut）：攻击者将其封装为命名为adobe.jar或AdobeFlashPlayer.jar的自签名Java小程序，依赖社会工程弹出“请求允许运行Adobe安装程序”授权确认窗；一旦Mac用户误信点击运行，程序自动识别OS X系统释放多组件后门（高权限下加载内核Rootkit隐藏自身目录），全方位截取屏幕快照、监听Skype语音及读取邮件聊天记录。

## 2. 端侧交互行为链（4 阶段）
1. 定向网页向目标投递命名为AdobeFlashPlayer的跨平台伪装Java安装小程序 → 2. 屏幕弹出请求用户批准运行Adobe组件的安全确认对话框实施品牌信任欺骗 → 3. 用户点击运行后小程序检测当前系统为macOS并静默释放隐藏目录持久化服务 → 4. 开启周期性屏幕截图、剪贴板监听、麦克风与Skype通话截获并加密回传控制服务器

## 3. 权威披露原话与界面诱骗信号
> OSX/Crisis arrives as a Java applet named adobe.jar or AdobeFlashPlayer.jar relying on social engineering to trick Mac users into approving the permission alert to run the installer, opening a stealthy spyware backdoor.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger拦截网页端冒用Adobe Flash命名的可执行Applet与安装包授权弹窗，并由HSDR监控跨平台运行环境向用户Library目录释放隐藏监听进程。

## 5. 权威一手信源
- [More on OSX/Crisis Advanced Spy Tool: Fake Adobe Flash Installer Alert](https://www.intego.com/mac-security-blog/more-on-osxcrisis-advanced-spy-tool/)
