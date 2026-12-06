---
sha256: 1c2ee16e7871be0ada7f12289d337e1305f86dd053312ecf1d5fe745787fd9ba
family: "CloudMensis"
package: "com.apple.windowServer (spoofed)"
app_name: "WindowServer / mdworker3"
track: 高危权限诱导
source: Objective-See / ESET
first_seen: "2022-07"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者在 macOS 端遭定向投递伪装成系统组件的 CloudMensis 后，被诱导或借助引导弹窗开启 Screen Recording（屏幕录制）、全盘/文档目录访问及输入监控等 TCC 高危隐私权限，随后遭 CGDisplayCreateImage 持续截屏与 CGEventTapCreate 键盘记录。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CloudMensis.zip"
sample_on_disk: true
---

# [深度样本剖析] CloudMensis / WindowServer（`1c2ee16e7871` · macOS TCC 15 项隐私权限探测与过权录屏/键盘监听实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[CloudMensis.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/CloudMensis.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CloudMensis.zip`)

> **§4.4 界面诱骗一句话自检**：受害者在 macOS 上运行被伪装成系统进程（`WindowServer` / `mdworker3`）的定向间谍木马 `CloudMensis` 后，木马检测 15 项 `com.apple.TCC` 权限状态并通过提示引导/权限链路获取永久屏幕录制、全局输入监控及用户桌面/文档/下载目录访问权限，随后借 `CGDisplayCreateImage` 与 `CGEventTapCreate` 静默窃屏并经云盘（pCloud / Yandex / Dropbox）回传。

## 一、基础身份与系统伪装指纹（实测 Objective-See 标杆样本 `M2A-02`）

- **归档 SHA-256**：`1c2ee16e7871be0ada7f12289d337e1305f86dd053312ecf1d5fe745787fd9ba`（[Objective-See](https://objective-see.org/malware.html) / [ESET Research](https://www.welivesecurity.com/2022/07/19/i-see-what-you-did-there-look-cloudmensis-macos-spyware/)）
- **载荷组成（3 份 ad-hoc 自签名 Mach-O）**：
  - `CloudMensis/WindowServer`（`1,425,456` B）
  - `CloudMensis/WindowServer_2`（`1,392,512` B）
  - `CloudMensis/mdworker3`（`157,392` B）
- **伪装系统级持久化 LaunchAgents / LaunchDaemons**：
  - `LaunchAgents/com.apple.windowServer.plist`
  - `LaunchAgents/.com.apple.loginwindow.plist`
  - `LaunchAgents/.com.apple.softwareupdate.plist`
  - `LaunchDaemons/.com.apple.WindowServer.plist`

## 二、实测提取的 15 项 macOS TCC 权限探测面与核心监控 API

从 Mach-O 静态逆向中直接提取出 `CloudMensis` 完整探测与索取的 **`com.apple.TCC` 服务键清单**（覆盖几乎全部高敏隐私目录与屏幕/输入面）：
1. **永久录屏与全局键盘窃听（对应鸿蒙 `CUSTOM_SCREEN_RECORDING` + `HOOK_KEY_EVENT`）**：
   - `kTCCServiceScreenCapture` + **`CGDisplayCreateImage`**（持续截取全屏内容，绕过单次选窗 Picker）
   - **`CGEventTapCreate`**（系统级底层键盘与鼠标事件钩子）
   - `osascript %@`（辅助界面交互与权限提示触发）
2. **全盘与敏感用户目录 TCC 探测清单（14 项）**：
   - `kTCCServiceSystemPolicyDesktopFolder`、`kTCCServiceSystemPolicyDocumentsFolder`、`kTCCServiceSystemPolicyDownloadsFolder`
   - `kTCCServiceSystemPolicyRemovableVolumes`、`kTCCServiceSystemPolicyNetworkVolumes`、`kTCCServiceSystemPolicyDeveloperFiles`
   - `kTCCServiceAddressBook`、`kTCCServiceCalendar`、`kTCCServicePhotos`、`kTCCServiceReminders`、`kTCCServiceLocation`、`kTCCServiceUbiquity`、`kTCCServiceMediaLibrary`

## 三、端侧行为链与鸿蒙 PC 迁移映射

1. **系统身份冒充驻留**：利用与系统窗口合成进程同名的 `WindowServer` 及隐藏点文件 `.com.apple.softwareupdate.plist` 迷惑用户与管理员。
2. **TCC 权限盘点与过权索取**：读取/试探 `com.apple.TCC` 授权位，对缺失的永久录屏与目录访问权限通过系统授权链及前导提示诱导放行（或结合历史 TCC 绕过链补齐权限）。
3. **持续窃屏 + 击键侧录 + 合法云盘外传**：启用 `CGDisplayCreateImage` 与 `CGEventTapCreate` 持续采集敏感文稿与聊天画面，通过合法云存储 API 回传以混迹正常流量。

## 四、端侧检测智能体落地判据与防误报红线

- **系统进程名撞车检测（SG 强锚点）**：任何非 Apple / 非系统签名的 ad-hoc Mach-O 却命名为 `WindowServer`、`mdworker3` 或注册 `com.apple.*` LaunchAgent，一旦触发 TCC 录屏或目录授权请求，直接高置信拦截。
- **防误报红线（对照 `QuickRecorder` / `Pearcleaner` 等良性白样本）**：合规专业录屏或清理工具具备公开可信签名、显式主界面及清晰按需触发路径；绝不会以隐藏点文件 `.com.apple.*.plist` 伪装系统更新/窗口服务去批量探测 15 项 `kTCCService*` 键。
