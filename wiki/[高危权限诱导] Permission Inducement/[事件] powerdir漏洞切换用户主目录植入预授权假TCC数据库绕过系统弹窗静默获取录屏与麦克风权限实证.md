---
title: "[事件] powerdir漏洞切换用户主目录植入预授权假TCC数据库绕过系统弹窗静默获取录屏与麦克风权限实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-01"
hop: "Hop-90A"
ui_self_check: "恶意应用在macOS终端运行后未弹出任何“想要录制此电脑屏幕”或“想要访问麦克风”的TCC隐私询问窗，却因后台替换了用户级TCC同意历史库而直接获得全套监控授权。"
---

# [事件] powerdir漏洞切换用户主目录植入预授权假TCC数据库绕过系统弹窗静默获取录屏与麦克风权限实证

## 0. §四.4 界面诱骗一句话自检
> 恶意应用在macOS终端运行后未弹出任何“想要录制此电脑屏幕”或“想要访问麦克风”的TCC隐私询问窗，却因后台替换了用户级TCC同意历史库而直接获得全套监控授权。

## 1. 事件摘要与核心载体
微软安全研究团队披露针对macOS透明度、同意与控制（TCC）框架的powerdir绕过技术（CVE-2021-30970）：正常情况下只有具备完全磁盘访问权限的应用才能修改用户TCC.db，但攻击者在诱导用户运行普通无特权程序后，可通过编程修改目标用户主目录配置并植入预先写入“已批准（Allowed）”记录的伪造TCC.db供tccd守护进程读取，从而零弹窗赋予任意恶意应用屏幕录制与麦克风监听权限。

## 2. 端侧交互行为链（4 阶段）
1. 诱导macOS终端用户运行伪装普通工具的无特权初始载荷 → 2. 修改本机用户配置目录指向并部署攻击者预先构造好授权记录的伪造TCC.db文件 → 3. 欺骗系统tccd守护进程加载该伪造隐私同意历史数据库跳过用户交互式授权弹窗 → 4. 恶意程序直接调用Screen Recording与麦克风API静默截取敏感桌面画面与私人对话录音

## 3. 权威披露原话与界面诱骗信号
> Identified as CVE-2021-30970 (powerdir), an attacker can programmatically change a target user's home directory and plant a fake TCC database storing pre-approved consent history to access the microphone or capture screenshots without user prompts.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR实时拦截用户态进程异常修改目录服务Home路径指向及伪造Library/Application Support/com.apple.TCC/TCC.db文件的越权行为。

## 5. 权威一手信源
- [New macOS Vulnerability 'powerdir' Plants Fake TCC Database to Bypass User Privacy Prompts](https://www.microsoft.com/en-us/security/blog/2022/01/10/new-macos-vulnerability-powerdir-could-lead-to-unauthorized-user-data-access/)
