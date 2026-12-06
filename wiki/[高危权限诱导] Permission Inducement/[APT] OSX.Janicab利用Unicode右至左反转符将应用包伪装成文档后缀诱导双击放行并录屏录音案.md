---
title: "[APT] OSX.Janicab利用Unicode右至左反转符将应用包伪装成文档后缀诱导双击放行并录屏录音案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2013-07"
hop: "Hop-86A"
ui_self_check: "受害者在下载目录看到文件名结尾显示为pdf或doc且带文档图标的文件，点击确认文字方向异常反转的隔离警告框后弹出新闻文档并遭后台持续截屏录音。"
---

# [APT] OSX.Janicab利用Unicode右至左反转符将应用包伪装成文档后缀诱导双击放行并录屏录音案

## 0. §四.4 界面诱骗一句话自检
> 受害者在下载目录看到文件名结尾显示为pdf或doc且带文档图标的文件，点击确认文字方向异常反转的隔离警告框后弹出新闻文档并遭后台持续截屏录音。

## 1. 事件摘要与核心载体
OSX.Janicab定向间谍木马使用有效Apple开发者ID签名以绕过默认等级Gatekeeper，并在文件名中插入Unicode右至左覆盖控制符（RLO）将真实app后缀反转为视觉上的fdp.pdf样式且配以PDF图标；目标双击并点击接受隔离提示框后，Python脚本立即打开真实诱饵PDF或办公文档掩护，同时在隐藏点目录创建定时任务每分钟执行屏幕截图与麦克风录音回传。

## 2. 端侧交互行为链（4 阶段）
1. 鱼叉投递携带开发者ID签名并植入Unicode RLO反转控制符伪装成PDF后缀的应用捆绑包 → 2. 受害者在下载目录看到逼真文档图标与后缀双击触发并点击通过首次打开隔离提示框 → 3. 内置脚本立即调用系统阅读器打开新闻或报表诱饵文档掩盖恶意程序运行 → 4. 在用户主目录创建隐藏.t文件夹并写入crontab定时任务持续截取桌面屏幕与录制环境音频

## 3. 权威披露原话与界面诱骗信号
> It uses an old trick that reverses the direction of text using a right-to-left override character in order to hide its true file-extension and appear as a PDF file rather than an APP file, signed with an Apple ID to bypass Gatekeeper.

## 4. 3B Agent 端侧防御与检测要点
在端侧文件管理器与隔离弹窗层结合SG检测文件名中的U+202E等双向Unicode控制字符，强制显式提示真实可执行应用包属性并拦截未授权录屏录音。

## 5. 权威一手信源
- [New Mac Malware Janicab Uses Old Trick To Hide](https://www.intego.com/mac-security-blog/new-mac-malware-janicab-uses-old-trick-to-hide/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_Janicab_UnicodeRTLOSigned_962b879e|[sample] macOS_Janicab_UnicodeRTLOSigned_962b879e（OSX.Janicab有效签名Gladys Brady+Unicode RTLO反转符伪装RecentNews.pdf录屏录音间谍件）]]（`sha256:962b879e9c5c` · 本地实样已落盘）
