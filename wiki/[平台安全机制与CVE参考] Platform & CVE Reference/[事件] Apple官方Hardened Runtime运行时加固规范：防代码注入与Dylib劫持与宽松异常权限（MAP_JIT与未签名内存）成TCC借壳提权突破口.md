# [事件] Apple官方Hardened Runtime运行时加固规范：防代码注入与Dylib劫持与宽松异常权限（MAP_JIT与未签名内存）成TCC借壳提权突破口

* **攻击类型**：高危权限诱导 · macOS 宽松 Hardened Runtime 异常权限借壳注入与 TCC 隐私权限继承
* **活跃时间与地区**：2026-06（规范梳理归档） · 全球（适用于 macOS 公证应用及系统运行时安全机制）
* **涉事软件与样本**：Apple `Hardened Runtime` 与系统完整性保护（SIP）运行时机制；六类核心运行时异常权限（`Runtime Exceptions`）：`com.apple.security.cs.allow-jit`、`com.apple.security.cs.allow-unsigned-executable-memory`、`com.apple.security.cs.allow-dyld-environment-variables`、`com.apple.security.cs.disable-library-validation`、`com.apple.security.cs.disable-executable-page-protection`、`com.apple.security.cs.debugger`；七类资源访问权限（`Resource Access`）：`com.apple.security.device.audio-input`、`com.apple.security.device.camera`、`com.apple.security.personal-information.location`、`com.apple.security.personal-information.addressbook`、`com.apple.security.personal-information.calendars`、`com.apple.security.personal-information.photos-library`、`com.apple.security.automation.apple-events`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法应用为兼容性开启 Hardened Runtime 宽松异常并获批 TCC 权限

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《Hardened Runtime》规范，macOS 应用提交公证（Notarization）时必须启用 `Hardened Runtime`（在 Xcode 目标的 `Signing & Capabilities` 中通过 `+ Capability` 添加），其与系统完整性保护（SIP）协同防御代码注入、动态链接库（DLL/dylib）劫持与进程内存空间篡改。
  2. 为兼容即时编译（JIT）引擎或第三方插件生态，部分合法已公证应用在签名中勾选了宽松的 `Runtime Exceptions` 授权（默认值为 `false`，仅当设为 `true` 时写入签名 Entitlements），例如允许动态链接器环境变量（`com.apple.security.cs.allow-dyld-environment-variables`）、禁用库签名校验以加载未签名插件或框架（`com.apple.security.cs.disable-library-validation`）、允许使用 `MAP_JIT` 创建可写可执行内存（`com.apple.security.cs.allow-jit`）或允许无 `MAP_JIT` 限制的未签名可执行内存（`com.apple.security.cs.allow-unsigned-executable-memory`）。
  3. 受害者在日常正常使用该合法应用时，已预先在系统弹窗中为其授予了摄像头、麦克风、位置、通讯录、日历、照片图库或 Apple Events 自动化等敏感资源与 TCC 隐私权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Xcode Signing & Capabilities 标签页中点击 + Capability 启用 Hardened Runtime](../assets/report_screenshots/p1_perm/developer-apple-com-e19e983bb6_bde38160.png)

#### 阶段 2：无权恶意载荷定位高权宿主并实施动态注入

* **行为序列与强迫交互**：
  1. 落地到目标 Mac 的无权恶意软件或脚本不直接向系统申请敏感 TCC 权限，从而彻底避免触发容易引起用户警觉的 macOS 系统权限授权弹窗。
  2. 攻击者扫描并定位本机已获得高危 TCC 权限、且签名中携带宽松 `Runtime Exceptions`（尤其是 `Allow DYLD Environment Variables` 或 `Disable Library Validation`）的合法公证应用作为宿主。
  3. 攻击者通过设置 `DYLD` 环境变量、替换或加载未签名动态库/进程内插件（in-process plug-ins）的方式，将恶意 dylib 或代码载荷注入该合法应用的进程上下文中（若宿主声明了 `Disable Executable Memory Protection` 或未签名可执行内存权限，代码签名防护在启动及运行期被进一步削弱）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Xcode Hardened Runtime 配置下的 Runtime Exceptions 宽松异常权限列表（含 MAP_JIT、未签名可执行内存及 DYLD 环境变量）](../assets/report_screenshots/p1_perm/developer-apple-com-e19e983bb6_6e2f9ef9.png)

#### 阶段 3：借壳继承宿主 TCC 权限完成静默窃密

* **行为序列与强迫交互**：
  1. Apple 官方规范明确指出：权限（Entitlements）仅添加到可执行文件本身，共享库（shared libraries）、框架（frameworks）和进程内插件（in-process plug-ins）会直接继承其宿主可执行文件的全部权限。
  2. 注入成功的恶意代码在合法宿主进程身份下运行，瞬间合法继承宿主已获批的全部 TCC 隐私与资源访问权限，无需任何用户交互即可静默调用麦克风录音、摄像头采集、照片图库/通讯录读取或跨应用 Apple Events 自动化操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Hardened Runtime 宽松异常权限标识（`Runtime Exceptions` Entitlements）**：
  * `com.apple.security.cs.allow-jit`：允许使用 `MAP_JIT` 标志创建可写且可执行的内存页（注：非 DEXT 系统扩展中唯一被允许的 Hardened Runtime 异常权限）。
  * `com.apple.security.cs.allow-unsigned-executable-memory`：允许创建不受 `MAP_JIT` 限制的可写可执行未签名内存。
  * `com.apple.security.cs.allow-dyld-environment-variables`：允许应用受动态链接器环境变量影响，可被利用向应用进程注入代码。
  * `com.apple.security.cs.disable-library-validation`：允许应用加载任意未经代码签名的插件或框架。
  * `com.apple.security.cs.disable-executable-page-protection`：在应用启动与运行期间禁用全部代码签名保护。
  * `com.apple.security.cs.debugger`：允许应用作为调试器附加到其他进程或获取任务端口（task ports）。
* **关联资源访问权限标识（`Resource Access` Entitlements）**：
  * `com.apple.security.device.audio-input`（麦克风录音与 Core Audio 输入）
  * `com.apple.security.device.camera`（内置及外置摄像头音视频采集）
  * `com.apple.security.personal-information.location`（定位服务访问）
  * `com.apple.security.personal-information.addressbook`（通讯录读写）
  * `com.apple.security.personal-information.calendars`（日历读写）
  * `com.apple.security.personal-information.photos-library`（照片图库读写）
  * `com.apple.security.automation.apple-events`（向其他应用发送 Apple Events）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hardened Runtime | Apple Developer Documentation](https://developer.apple.com/documentation/security/hardened-runtime)
