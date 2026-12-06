---
title: "[事件] OSX.Mokes伪装Dropbox与Firefox后台辅助组件每三十秒自动截屏并录制麦克风与击键案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-09"
hop: "Hop-86A"
ui_self_check: "受害者受诱骗运行初始程序后无可见窗口弹出，但在用户库目录与活动监视器中出现伪装成DropboxCache或Firefox辅助组件的高频截屏录音进程。"
---

# [事件] OSX.Mokes伪装Dropbox与Firefox后台辅助组件每三十秒自动截屏并录制麦克风与击键案

## 0. §四.4 界面诱骗一句话自检
> 受害者受诱骗运行初始程序后无可见窗口弹出，但在用户库目录与活动监视器中出现伪装成DropboxCache或Firefox辅助组件的高频截屏录音进程。

## 1. 事件摘要与核心载体
卡巴斯基披露跨平台间谍后门Backdoor.OSX.Mokes在macOS端诱导执行后，按预设列表将自身复制到Library目录伪装成storeuserd、SpotlightHelper、DropboxCache、SkypeHelper或Firefox组件并写入LaunchAgents自启，建立AES-256加密通道后每30秒自动截取桌面屏幕画面，同步开启麦克风录音、摄像头抓拍与全局击键监听。

## 2. 端侧交互行为链（4 阶段）
1. 经钓鱼或捆绑软件诱导用户在macOS终端首次双击运行初始伪装可执行文件 → 2. 复制自身伪装成Dropbox、Skype或Spotlight辅助进程路径并注册用户级LaunchAgent → 3. 发送伪装正常浏览器的HTTP心跳握手包并升级为AES-256-CBC加密控制通道 → 4. 后台每30秒轮询截取全屏画面并持续执行麦克风环境录音、键盘记录与Office文档窃取

## 3. 权威披露原话与界面诱骗信号
> This malware family is able to steal various types of data from the victim's machine including Screenshots, Audio-/Video-Captures, Office-Documents, and Keystrokes, establishing an encrypted connection on TCP port 443 using the AES-256-CBC algorithm.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR审计用户Library目录下仿冒知名云盘与浏览器命名的无签名LaunchAgents进程，拦截未授权的周期性Screen Recording截屏与麦克风调用。

## 5. 权威一手信源
- [The Missing Piece – Sophisticated OS X Backdoor Discovered](https://securelist.com/the-missing-piece-sophisticated-os-x-backdoor-discovered/75990/)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] Mokes_CGEventPost_M4-03_8642c201.md`](./samples/%5Bsample%5D%20Mokes_CGEventPost_M4-03_8642c201.md) — 未签名 C++/Qt 跨平台后门双变体（`CGEventPost` 输入合成 + `CGDisplayCreateImage` 30 秒截屏 + `LSUIElement` + `Mnemonic` 助记词靶点）
