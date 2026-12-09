# [sample] LightSpy APT iOS 模块化推送消息组件 PushMessage.framework.zip（含 _CodeSignature 资源清单与开源依赖封装实样）

* **攻击类型**：APT 模块化间谍插件（水坑/漏洞利用失陷后按需下发的二阶段 iOS `.framework` 动态监控插件）
* **活跃时间与地区**：2025-02-18（MalwareBazaar 捕获登记日期，与 `ShellCommand.framework.zip` 同日入库） · 归属 `LightSpy` APT 跨平台模块化监控行动（本单包归档样本未披露具体受害地区、感染规模与目标群体）
* **涉事软件与样本**：核心插件压缩包 `PushMessage.framework.zip`（200,200 字节，SHA-256：`a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a`，标注归档校验 `c126ee0b2a98b0ad8f1d57a88a0f59b527e6a6deeec97cb09c526a0d27c527f6`）；内部结构共 31 个成员，含 `PushMessage.framework/PushMessage`、`Info.plist`（747 字节）、`_CodeSignature/CodeResources`、`Headers/PushMessage.h`、15 个 `CocoaLumberjack` 开源头文件及 `Documentation.html`（1,865 字节 `CocoaAsyncSocket` 文档）；Bundle ID：`com.PushMessage`（平台 `iPhoneOS`、`arm64`、`MinimumOSVersion 11.0`）；MalwareBazaar 标签：`iOS`、`LightSpy`、`zip`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy-APT_a838217a35a4_a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy-APT_a838217a35a4393d.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WebKit 水坑/前置失陷后的模块化阶段投递

* **行为序列与强迫交互**：
  1. 在 `LightSpy` 模块化间谍套件架构中，终端先经由前置漏洞利用（如 WebKit 水坑攻击）或主调度引擎（`light.framework`）失陷，随后由控制端按需下发专项功能 `.framework` 压缩包。
  2. `PushMessage.framework.zip`（200,200 字节）即属于该序列中的后渗透阶段插件包，面向运行 `iOS 11.0` 及以上版本的 `arm64` 架构 iPhone/iPad 设备，本身不包含面向用户的诱导界面或交互弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：框架解包、签名资源清单呈现与动态加载准备

* **行为序列与强迫交互**：
  1. 压缩包解包后形成标准 iOS Framework 目录结构（共 31 个成员），内部包含 `Info.plist`（`CFBundlePackageType=FMWK`、`CFBundleIdentifier=com.PushMessage`）、主二进制 `PushMessage.framework/PushMessage` 与 `_CodeSignature/CodeResources` 资源校验清单。
  2. 包内同时捆绑开源网络与日志库组件（`CocoaAsyncSocket` 说明文档与 `CocoaLumberjack` 头文件），使框架目录结构与常规 iOS 第三方 SDK 高度一致，降低静态目录指纹识别的区分度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：推送消息数据窃听能力定位（情报归属与静态边界）

* **行为序列与强迫交互**：
  1. 根据 MalwareBazaar `LightSpy` 家族标签及同日捕获插件矩阵（与 `light.framework`、`ShellCommand.framework`、`SMSDelete.framework`、`WifiList.framework` 配套），`PushMessage.framework` 在套件中的职责定位为窃取失陷设备上的系统及第三方应用推送消息通知（含锁屏预览与验证提醒）。
  2. 需要说明的是，本次本地归档仅完成压缩包结构、`Info.plist` 与文档/头文件静态取证，主二进制 `PushMessage.framework/PushMessage` 未经反汇编提取出具体的通知劫持 API 调用序列或硬编码 C2 地址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Info.plist` 与内部成员静态解析（`PushMessage.framework.zip`，200,200 字节）**：
  * `Info.plist`（二进制 plist，747 字节）关键编译元数据精确还原如下：

```text
CFBundleIdentifier          : com.PushMessage
CFBundleExecutable          : PushMessage
CFBundlePackageType         : FMWK
CFBundleSupportedPlatforms  : ['iPhoneOS']
DTPlatformName              : iphoneos
DTPlatformVersion           : 14.3
DTSDKName                   : iphoneos14.3
DTXcode                     : 1230 (12C33)
BuildMachineOSBuild         : 19H15
MinimumOSVersion            : 11.0
UIDeviceFamily              : [1, 2]
UIRequiredDeviceCapabilities: ['arm64']
```

* **开源组件混杂与目录结构特征**：
  * 压缩包共 31 个成员，除 `PushMessage` 可执行主体与 `_CodeSignature/CodeResources` 外，内含 `Headers/PushMessage.h`、15 个 `CocoaLumberjack` 开源日志库头文件以及 `Documentation.html`（1,865 字节，仅含 `CocoaAsyncSocket` 官方 GitHub 与 Google Groups 文档链接，无恶意 C2 地址）。
  * 与同日入库的 `ShellCommand.framework.zip`（`59d1a108...`）在 `BuildMachineOSBuild`（`19H15`）、`DTSDKName`（`iphoneos14.3`）、`DTXcode`（`1230`）与 `MinimumOSVersion`（`11.0`）上完全一致，证实二者出自同一套 iOS 14.3 / Xcode 12.3 交叉构建环境。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 情报归档与本地解包静态取证整理，关联父级事件档案：`[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md`）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a/`
  * 完整 SHA-256：`a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy-APT_a838217a35a4_a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy-APT_a838217a35a4393d.zip`
  * 语料库离线归档路径：[a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a838217a35a4393d/a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip)
