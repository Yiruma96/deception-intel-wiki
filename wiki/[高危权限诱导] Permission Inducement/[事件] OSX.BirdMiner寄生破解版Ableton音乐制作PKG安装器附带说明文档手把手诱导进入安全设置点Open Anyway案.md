---
title: "[事件] OSX.BirdMiner寄生破解版Ableton音乐制作PKG安装器附带说明文档手把手诱导进入安全设置点Open Anyway案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球数字音频制作群体"
date: "2019-06"
hop: "Hop-93B"
ui_self_check: "音乐制作人在VST插件破解站下载2.6GB的Ableton Live磁盘映像双击PKG被Gatekeeper阻断时，打开同卷附带的Instructions.txt按说明前往“系统偏好设置 → 安全性与隐私 → 仍要打开”并输入密码后，后台悄然跑起两个QEMU Linux挖矿虚拟机。"
---

# [事件] OSX.BirdMiner寄生破解版Ableton音乐制作PKG安装器附带说明文档手把手诱导进入安全设置点Open Anyway案

## 0. §四.4 界面诱骗一句话自检
> 音乐制作人在VST插件破解站下载2.6GB的Ableton Live磁盘映像双击PKG被Gatekeeper阻断时，打开同卷附带的Instructions.txt按说明前往“系统偏好设置 → 安全性与隐私 → 仍要打开”并输入密码后，后台悄然跑起两个QEMU Linux挖矿虚拟机。

## 1. 事件摘要与核心载体
Malwarebytes（Thomas Reed）与Objective-See披露专门针对高性能Mac音频工作站用户的虚拟化隐蔽木马OSX.BirdMiner（与LoudMiner同批爆发于近百款破解VST音频软件中）：攻击者将无签名的恶意Ableton Live Suite 10.1.pkg打包进大容量DMG映像（借大型音频软件本就数GB的体积完美掩护内部两个QEMU TinyCore Linux虚拟机镜像），并在DMG根目录贴心放置Instructions.txt文档，明确写明遇到“无法打开因为来自未识别开发者”弹窗时如何进入系统安全性与隐私面板点击“Open Anyway（仍要打开）”完成自拆防线与root守护安装。

## 2. 端侧交互行为链（4 阶段）
1. 在数字音频破解站发布近百款捆绑QEMU虚拟机镜像的大体积Mac音乐制作软件DMG（如Ableton Live） → 2. 用户双击无签名PKG触发Gatekeeper未知开发者拦截后查阅同目录附带的Instructions.txt安装说明 → 3. 按说明文字分步诱导进入“系统偏好设置 → 安全性与隐私 → 通用”点击“仍要打开”并输入安装器管理员密码 → 4. 注册LaunchDaemons在后台静默拉起两个QEMU模拟运行的Linux虚拟机长期满载CPU挖矿而借音频渲染高负载掩人耳目

## 3. 权威披露原话与界面诱骗信号
> Objective-See与Malwarebytes分析指出，寄生在破解版Ableton Live无签名PKG中的BirdMiner专门随盘附带Instructions.txt文本教程，手把手教用户在遭遇未识别开发者阻断时进入安全性与隐私面板点击Open Anyway手动绕过Gatekeeper，进而在后台运行QEMU Linux虚拟机。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger自动扫描DMG磁盘映像内附带的txt/rtf/pdf安装说明文件，凡命中引导用户手动点击`Open Anyway / 仍要打开`或执行`xattr`拆盾话术且PKG无合法签名者，在挂载阶段直接高危告警并拦截LaunchDaemon植入QEMU隐藏实例。

## 5. 权威一手信源
- [The Mac Malware of 2019: OSX.BirdMiner Cracked Ableton PKG & Instructions.txt Gatekeeper Bypass - Objective-See](https://objective-see.org/blog/blog_0x53.html)
- [LoudMiner & BirdMiner: Cross-Platform QEMU Virtual Machine Mining in Cracked macOS VST Software - ESET](https://www.eset.com/blog/en/research/loudminer-mining-cracked-vst-software/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_BirdMiner_AntiActivityMonitor_904ad9bc]] — 真实 Objective-See `BirdMiner.zip` 实测套件（`arachnoidal` `904ad9bc506a` + 守护脚本 `tonsillith`），借盗版音乐软件附带图文指导点击 `Open Anyway` 落地，内藏 QEMU 虚拟机挖矿并通过 `pgrep "Activity Monitor"` 在用户打开活动监视器瞬间自动 `launchctl unload` 隐身。
