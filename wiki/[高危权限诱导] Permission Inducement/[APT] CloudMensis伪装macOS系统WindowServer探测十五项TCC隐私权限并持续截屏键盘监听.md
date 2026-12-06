---
title: "[APT] CloudMensis伪装macOS系统WindowServer探测十五项TCC隐私权限并持续截屏键盘监听"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球定向"
date: "2022-07"
ui_self_check: "受害者在 macOS 上运行被伪装成系统核心组件 WindowServer/mdworker3 的定向间谍软件 CloudMensis 后，被诱导/经系统权限提示链路获取 Screen Recording、输入监控与用户目录 TCC 隐私授权，随后遭持续截屏、键盘记录与云盘外传。"
---

# [APT] CloudMensis伪装macOS系统WindowServer探测十五项TCC隐私权限并持续截屏键盘监听

## 0. §四.4 界面诱骗一句话自检
> 受害者在 macOS 上运行伪装成系统窗口合成进程（`WindowServer` / `mdworker3`）的定向间谍软件 `CloudMensis` 后，木马通过 `osascript` 提示与 TCC 权限请求链获取永久屏幕录制（`kTCCServiceScreenCapture`）、键盘输入监控及桌面/文档/下载目录访问权限，随后借 `CGDisplayCreateImage` 与 `CGEventTapCreate` 静默监视并经合法云盘外传。

## 1. 事件摘要与核心载体
ESET 披露的 `CloudMensis` 是一款面向 macOS 的定向间谍软件，主要针对特定高价值个人目标实施长期屏幕、文档与按键监控。其核心载体由 3 个 ad-hoc 自签 Mach-O（`WindowServer`、`WindowServer_2`、`mdworker3`）构成，并在 `~/Library/LaunchAgents/` 与 `/Library/LaunchDaemons/` 下注册仿冒苹果系统命名的隐藏 `.plist` 持久化项，全程滥用 pCloud、Yandex Disk 与 Dropbox 作为 C2 与窃密通道。

## 2. 端侧交互行为链（4 阶段）
1. **定向投递与系统进程伪装**：向目标投递伪装成系统组件或常规工具的安装载体，落地命名为 `WindowServer` 与 `mdworker3` 的 ad-hoc Mach-O，并写入 `.com.apple.softwareupdate.plist` 等隐藏自启项。
2. **批量探测 15 项 `com.apple.TCC` 权限状态**：运行期逐项检查 `kTCCServiceScreenCapture`、`kTCCServiceSystemPolicyDesktopFolder`、`kTCCServiceSystemPolicyDocumentsFolder`、`kTCCServiceSystemPolicyDownloadsFolder`、`kTCCServiceAddressBook`、`kTCCServicePhotos` 等 15 类隐私授权状态。
3. **过权诱导与 `osascript` 交互提权**：针对未开启的屏幕录制与全盘/目录访问权限，以伪装系统服务/驱动更新名义通过 `osascript` 与系统隐私提示链诱导受害者前往系统设置勾选永久录屏与目录访问（绕过最小权限单次选窗/选文件 Picker），并在旧版系统上叠加 TCC 数据库绕过链补齐权限。
4. **持续窃屏、按键侧录与云盘回传**：获权后调用 `CGDisplayCreateImage` 定时截取全屏、`CGEventTapCreate` 捕获全局键盘输入，将敏感文稿与邮件截图上传至攻击者控制的合法云盘账户。

## 3. 权威披露原话与界面诱骗信号
> ESET Research: "CloudMensis spies on users of compromised Macs by gathering documents, keystrokes, and screen captures... listing 39 commands and using cloud storage providers to receive commands and exfiltrate data."
> 实测二进制静态提取持久化伪装项：`LaunchAgents/com.apple.windowServer.plist`、`LaunchAgents/.com.apple.loginwindow.plist`、`LaunchAgents/.com.apple.softwareupdate.plist`。

## 4. 3B Agent 端侧防御与检测要点
- **系统名撞车一档阻断（SG）**：非 Apple 官方签名却命名为 `WindowServer` / `mdworker3` 或注册 `.com.apple.*.plist` 的进程，只要请求任何 TCC 隐私权限或触发 `CGDisplayCreateImage` / `CGEventTapCreate`，直接零误报阻断。
- **能力级差防误报红线**：严格区分带合法公证签名、显式用户交互的录屏软件（如 `QuickRecorder`）与无主界面后台静默批量枚举 15 项 `kTCCService*` 的间谍样本。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_202612_VShell_ARM64_LaunchAgents_TCC_TmpZsh_d7351b12|macOS 2026-12 VShell ARM64 后门（LaunchAgents/LaunchDaemons 双持久化 + TCC/Cookies 探测 + /tmp/zsh 隐匿实样）]]（`d7351b123902` · `macOS` · 本地实样已落盘）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `CloudMensis` / `WindowServer` | `1c2ee16e7871be0a...` | 伪装 `WindowServer`/`mdworker3` + 探测 15 项 `kTCCService*` + `CGDisplayCreateImage` + `CGEventTapCreate` + 4 个仿 `com.apple.*` 持久化 plist | [查看完整逆向](./samples/%5Bsample%5D%20CloudMensis_WindowServer_1c2ee16e.md) |

## 5. 权威一手信源
- [ESET WeLiveSecurity: I see what you did there — A look at the CloudMensis macOS spyware (2022-07)](https://www.welivesecurity.com/2022/07/19/i-see-what-you-did-there-look-cloudmensis-macos-spyware/)
- [Objective-See macOS Malware Collection: CloudMensis](https://objective-see.org/malware.html)
