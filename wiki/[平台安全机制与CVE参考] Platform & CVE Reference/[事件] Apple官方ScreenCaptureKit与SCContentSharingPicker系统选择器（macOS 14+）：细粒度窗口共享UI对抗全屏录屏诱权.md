# [事件] Apple官方ScreenCaptureKit与SCContentSharingPicker系统选择器（macOS 14+）：细粒度窗口共享UI对抗全屏录屏诱权

* **攻击类型**：高危权限诱导 / 绕开系统原生细粒度共享选择器（`SCContentSharingPicker`）强迫用户在系统设置开启永久全局“屏幕录制”TCC 权限实现后台静默全屏窃密
* **活跃时间与地区**：2026-12（档案更新）· 全球 · `ScreenCaptureKit` 支持 macOS 12.3+、Mac Catalyst 18.2+（以及 iOS/iPadOS/tvOS/visionOS 27.0+）；`SCContentSharingPicker` 自 macOS 14.0+ 起可用（原文未披露具体在野感染量或涉案金额）
* **涉事软件与样本**：
  * 官方屏幕采集与系统选择器框架：`ScreenCaptureKit`（核心类与协议：`SCContentSharingPicker`、`SCContentSharingPickerConfiguration`、`SCContentSharingPickerMode`、`SCContentSharingPickerObserver`、`SCShareableContent`、`SCShareableContentInfo`、`SCShareableContentStyle`、`SCDisplay`、`SCRunningApplication`、`SCWindow`、`SCStream`、`SCStreamConfiguration`、`SCContentFilter`、`SCStreamDelegate`、`SCScreenshotManager`、`SCStreamOutput`）
  * 授权与能力配置项：`NSScreenCaptureUsageDescription`（`Info.plist` 用途说明键）、`com.apple.developer.persistent-content-capture`（Persistent Content Capture 权限，用于 VNC 类应用持久访问屏幕采集）
  * 恶意伪装载体：在野 macOS 间谍软件、假远程技术面试客户端、假协作评审/客服远控木马
  * 样本哈希与域名：原文未披露具体涉案样本 SHA-256 哈希、签名 TeamID 或 C2 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以线上技术面试或远程排障名义诱导下载假客户端

* **行为序列与强迫交互**：
  1. 攻击者以“线上技术面试”、“远程协作评审”或“客服远程排障”为由，诱导 macOS 受害者下载并运行仿冒的会议或屏幕共享客户端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：故意规避 `SCContentSharingPicker` 细粒度共享并弹出全局录屏引导

* **行为序列与强迫交互**：
  1. 依据 Apple 官方 `ScreenCaptureKit` 规范，自 macOS 14.0 起开发者应优先调用 `SCContentSharingPicker.shared` 系统原生共享选择器 UI（官方明确强调避免自建共享选择器），允许用户按需仅挑选单个窗口、单个应用或指定显示器与音频流，将屏幕内容暴露面收敛至最小必要范围。
  2. 恶意客户端故意不调用 `SCContentSharingPicker` 单窗口/单应用细粒度共享接口，反而在全屏界面弹出自定义图文教程，强行要求用户开启整机永久全局屏幕录制权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意客户端图文诱导文案：「当前版本需在系统设置中开启完整屏幕录制权限方可共享画面」
> * 诱导重启提示：「必须开启全局屏幕录制并重启应用」

#### 阶段 3：强诱前往“系统设置”手动勾选屏幕录制并重启生效

* **行为序列与强迫交互**：
  1. 受害者在恶意图文指引下打开“系统设置 > 隐私与安全性 > 屏幕与系统音频录制”（或“屏幕录制”），手动勾选该恶意应用并按提示重启客户端，无意间授予了整机持续录屏的全局 TCC 权限。
  2. 部分变体还会进一步联动诱骗用户开启“辅助功能”或“输入监控”等高危系统权限，扩大本地监控与控制面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：会议结束后常驻后台静默全屏截屏与录屏窃密

* **行为序列与强迫交互**：
  1. 表面上的面试、演示或排障结束后，恶意进程并未停止屏幕采集，而是继续常驻后台（利用后台执行模式）在无活动会议窗口期间持续捕获整机屏幕帧缓冲区或音频流。
  2. 攻击者借此长期静默窃取受害者的即时聊天记录、代码仓库内容、动态验证码以及网银操作画面等敏感信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **官方 `ScreenCaptureKit` 与 `SCContentSharingPicker` 细粒度共享接口**：
  * **全局单例系统选择器**：`class SCContentSharingPicker`（macOS 14.0+），通过静态属性获取系统托管选择器实例：
    ```swift
    class var shared: SCContentSharingPicker
    ```
  * **核心呈现与配置方法**：
    * `var isActive: Bool`、`var isAvailable: Bool`
    * `var configuration: SCContentSharingPickerConfiguration?`、`var defaultConfiguration: SCContentSharingPickerConfiguration`、`var maximumStreamCount: Int?`
    * `func setConfiguration(SCContentSharingPickerConfiguration?, for: SCStream)`
    * `func present()`、`func present(for: SCStream)`、`func present(using: SCShareableContentStyle)`、`func present(for: SCStream, using: SCShareableContentStyle)`、`func presentForCurrentApplication()`
    * 观察者协议注册：`func add(any SCContentSharingPickerObserver)` 与 `func remove(any SCContentSharingPickerObserver)`
  * **权限与后台采集配置键**：
    * `NSScreenCaptureUsageDescription`：必须在 Xcode 目标 `Info` 中声明用途描述以向用户请求屏幕录制权限。
    * `com.apple.developer.persistent-content-capture`（Persistent Content Capture）：专用于表明 VNC 类远程桌面应用是否需要持久屏幕采集访问权的受控 Entitlement。
* **对抗逻辑差异**：
  * 正规轻度协作、面试与演示类应用通过 `SCContentSharingPicker.shared` 即可在系统层完成受控单窗口/单显示器内容过滤（`SCContentFilter`）与 `CMSampleBuffer` 帧流交付，无需也无需反复引导用户绕过细粒度选择去授予整机永久全局屏幕录制 TCC 权限并重启。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ScreenCaptureKit | Apple Developer Documentation](https://developer.apple.com/documentation/screencapturekit)
  * [SCContentSharingPicker | Apple Developer Documentation](https://developer.apple.com/documentation/screencapturekit/sccontentsharingpicker)
