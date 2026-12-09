# [sample] APT_ModularSpyware_SMSDeleteFramework_Suite_03ce636f（模块化苹果生态监控套件 SMSDelete.framework 实样）

* **攻击类型**：APT / 商业间谍软件模块化组件 · iOS 动态框架组件（`SMSDelete.framework`，带 `_CodeSignature` 封装结构的模块化扩展载荷）
* **活跃时间与地区**：归档采集时间未详 · 地区与受害数量/感染规模原文未披露
* **涉事软件与样本**：伪装占位包名 `com.example.SMSDelete` · 可执行文件 `SMSDelete` · 恶意家族归类 `Modular-Apple-Spyware` · 平台 `iOS`（`DTPlatformName=iphoneos`、`CFBundleSupportedPlatforms=iPhoneOS`、`arm64`、编译环境 Xcode 12.1 / iPhoneOS 14.3） · 归档体积 `80,203` 字节（ZIP 容器，magic `504b0304`，共 30 个成员，全部位于 `SMSDelete.framework/` 下，含 `SMSDelete.framework/_CodeSignature/CodeResources`、`Headers/SMSDelete.h` 与 `CocoaLumberjack` 头文件） · 样本 SHA-256：`03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036` · 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/Modular-Apple-Spyware_03ce636fa5e4_03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/Modular-Apple-Spyware_03ce636fa5e4be6e.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：核心植入体前置入侵与模块化分工

* **行为序列与强迫交互**：
  1. 该样本为植入后阶段（Post-Compromise）的独立 iOS `.framework` 动态插件，不含面向用户的前端引导界面。
  2. 原报告将其与同结构封装的 `WifiList.framework`（`a933b89e`）及 `PushMessage.framework`（`a838217a`）并列归类为插拔式苹果生态监控模块，按任务需求由核心植入体动态下发装载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：带签名目录动态框架装载

* **行为序列与强迫交互**：
  1. 模块以 ZIP 容器形式分发，解包生成完整的 `SMSDelete.framework/` 目录，内部包含 `_CodeSignature/CodeResources` 代码签名清单目录、`Headers/SMSDelete.h`、`Info.plist` 以及第三方 `CocoaLumberjack` 日志库头文件。
  2. `Info.plist` 使用占位开发包名 `com.example.SMSDelete`，标明构建目标为 `iPhoneOS` / `arm64`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：短消息灭迹功能定位（报告归类边界）

* **行为序列与强迫交互**：
  1. 依据原档案分析，该模块定位为针对运营商或银行安全告警短信的静默删除与灭迹组件，防止受害者察觉异常接管。
  2. 本地磁盘静态元数据提取仅覆盖 `Info.plist` 与框架成员目录结构，主二进制未输出明文短信删除行为字符串，且当前 ZIP 压缩包内仅包含 `SMSDelete.framework` 自身（未打包前述配套框架）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 容器与成员结构**：
  * 磁盘实测体积 `80,203` 字节（magic `504b0304`），SHA-256 `03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036`，解包共 `30` 个成员，全部位于 `SMSDelete.framework/` 目录层级下。
  * 包含 `SMSDelete.framework/_CodeSignature/CodeResources`、`Headers/SMSDelete.h` 与 `CocoaLumberjack` 头文件。
* **`Info.plist`（`bplist00`）实测字段**：
  * `CFBundleIdentifier`: `com.example.SMSDelete`
  * `CFBundleExecutable`: `SMSDelete`
  * `DTPlatformName`: `iphoneos`
  * `CFBundleSupportedPlatforms`: `iPhoneOS`
  * 架构与编译环境：`arm64`，Xcode 12.1 / iPhoneOS 14.3。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原旧档案未附外链权威网页，归属父级事件档案：`wiki/[APT攻击] APT Campaigns/[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马.md`
* **真实下载样本**：
  * 完整 SHA-256：`03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/Modular-Apple-Spyware_03ce636fa5e4_03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/Modular-Apple-Spyware_03ce636fa5e4be6e.zip`
  * 其他本地留存路径：[03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/03ce636fa5e4be6e/03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip) · [datasets归档](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip)
