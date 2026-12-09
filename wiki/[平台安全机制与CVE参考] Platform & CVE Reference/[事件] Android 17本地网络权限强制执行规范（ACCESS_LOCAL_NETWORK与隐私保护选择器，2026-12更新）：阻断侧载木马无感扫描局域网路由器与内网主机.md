# [事件] Android 17本地网络权限强制执行规范（ACCESS_LOCAL_NETWORK与隐私保护选择器，2026-12更新）：阻断侧载木马无感扫描局域网路由器与内网主机

* **攻击类型**：高危权限诱导与局域网横向侦察防护 · 滥用普通 `INTERNET` 权限静默访问局域网（LAN）设备、生成设备指纹与推断位置信息的对抗防线
* **活跃时间与地区**：2026-12（Android Developers 官方指南更新；自 Android 17 / API 级别 37 起正式强制执行，全面取代 Android 16 Beta 3 起提供的可选配置）· 全球 Android 生态 · 覆盖所有以 Android 17（API 级别 37）及更高版本为目标平台的应用（目标 SDK < 37 的旧版应用暂保留由 `INTERNET` 权限隐式授予的临时访问能力）
* **涉事软件与样本**：平台级本地网络保护（LNP）规范（非单一恶意样本事件），涉及核心权限与 API：`ACCESS_LOCAL_NETWORK`（归属 `NEARBY_DEVICES` 权限组）、Android 16 已废弃过渡机制（`RESTRICT_LOCAL_NETWORK` Appcompat 开关与 `NEARBY_WIFI_DEVICES` 权限）、`NsdManager`、`DiscoveryRequest.Builder`（`FLAG_SHOW_PICKER`）、`NsdManager.registerServiceInfoCallback` / `NsdManager.resolveService`、`Activity.requestPermissions()`、`ActivityResultContracts.RequestPermission`、NDK 接口 `android_getnetworkblockedreason(int sockFd)`（返回 `ANDROID_NETWORK_BLOCKED_REASON_LNP`）及错误码 `EPERM`，受控网络层涵盖原始套接字、Cronet、OkHttp、Android WebView 及 mDNS（`.local`）/ SSDP 发现流量。无独立恶意 APK 样本与哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传统 `INTERNET` 权限下的局域网无感探测风险

* **行为序列与强迫交互**：
  1. 在本地网络保护项目落地前，任何声明普通 `INTERNET` 权限的 Android 应用均可直接访问用户所处局域网（LAN）内的各类设备，无需额外运行时授权。
  2. 潜在恶意应用或追踪 SDK 可借此在后台直接或通过 Cronet、OkHttp、Android WebView 及原始套接字建立传出/传入 TCP 连接，收发 UDP 单播、多播与广播数据包，或利用 Multicast DNS（mDNS，含 `.local` 后缀服务解析）和简单服务发现协议（SSDP）扫描本地设备，借此生成用户设备指纹并推断用户所处物理位置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 17 网络栈深层拦截与双路径准入机制

* **行为序列与强迫交互**：
  1. 自 **Android 17（API 级别 37）** 开始，系统对所有以 SDK 37 及更高版本为目标平台的应用强制执行本地网络保护（Local Network Protection, LNP），默认屏蔽一切本地网络通信，同时正式废弃 Android 16 时期通过 `adb shell am compat enable RESTRICT_LOCAL_NETWORK` 与 `NEARBY_WIFI_DEVICES` 临时试行的选择启用配置。
  2. 该拦截机制在网络栈深处实现，覆盖所有平台与托管代码套接字、Cronet/OkHttp 网络库及继承宿主应用权限状态的 Android WebView 流量（仅发往本地 DNS 服务器端口 53 的流量以及使用输出切换器作为应用内选择器的媒体投射场景属于例外）。
  3. 更新目标 SDK 至 37+ 的应用必须通过以下两条合规路径之一管理本地网络访问：
     - **路径 A（使用可保护隐私的系统选择器）**：针对媒体流式传输采用 Google Cast 输出切换器；针对常规 mDNS 设备发现调用 `NsdManager` 并设置 `DiscoveryRequest.FLAG_SHOW_PICKER`，由系统弹窗让用户手动点选单一授权设备，避免应用获取扫描整个局域网的广泛权限。
     - **路径 B（请求运行时广泛访问权限）**：针对家居自动化或 IoT 设备管理等确需广泛、持续访问 LAN 的应用，必须在 `AndroidManifest.xml` 中显式声明 `ACCESS_LOCAL_NETWORK` 并在访问前通过 `Activity.requestPermissions()` 弹出标准系统授权提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`NEARBY_DEVICES` 权限组预授机制与重置计数器二次诱导面

* **行为序列与强迫交互**：
  1. 由于 `ACCESS_LOCAL_NETWORK` 被纳入既有的 **`NEARBY_DEVICES`（附近的设备）** 权限组，若用户此前已向某应用授予该组中的其他权限（例如蓝牙相关权限），系统将直接预先授予本地网络访问权限，而不会再次向用户弹出新的确认提示框。
  2. 若用户拒绝授权或后续在系统设置中撤销权限，应用的所有本地网络出站与入站流量均会被立即拦截（互联网与移动蜂窝网络流量不受影响）。
  3. 为应对用户此前拒绝 `NEARBY_DEVICES` 权限组后应用无法再次弹窗说明理由的情况，Android 17 实施了**权限请求重置计数器策略（Permission request reset counter policy）**，实质上重置 `ACCESS_LOCAL_NETWORK` 的拒绝计数，为应用提供再次调用 `requestPermissions()` 引导用户授权的机会；该机制在方便合规 IoT 应用解释必要性的同时，也成为诱导类应用反复包装理由索取广泛局域网权限的关键交互节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：拆分权限迁移边界与网络层阻断错误识别

* **行为序列与强迫交互**：
  1. Android 17 采用拆分权限迁移模型（Split permission model）对新旧目标 SDK 实施差异化处理：目标 SDK < 37 的旧版应用凭 `INTERNET` 权限仍会获得 `ACCESS_LOCAL_NETWORK` 的临时隐式授予（官方禁止这些低目标 SDK 应用在清单中提前声明或运行时请求该权限）；一旦目标 SDK 提升至 37+，本地网络即默认完全封闭。
  2. 当应用因未获授权而被 LNP 阻断时，不同传输协议会收到明确的拦截错误信号：UDP 错误与一般权限拒绝通常返回 `EPERM` 错误代码；TCP 连接通常表现为超时错误，浏览器等原生层应用可通过调用 NDK 接口 `android_getnetworkblockedreason(int sockFd)` 检出 `ANDROID_NETWORK_BLOCKED_REASON_LNP` 以确认流量系被本地网络保护机制拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 路径 A：免权限 mDNS 隐私保护选择器调用代码（Kotlin）**：
```kotlin
val discoveryRequest = DiscoveryRequest.Builder("_http._tcp")
    .setFlags(DiscoveryRequest.FLAG_SHOW_PICKER)
    .build()
nsdManager.registerServiceInfoCallback(
    discoveryRequest,
    executor,
    object : NsdManager.ServiceInfoCallback {
        override fun onServiceUpdated(serviceInfo: NsdServiceInfo) {
            // Handle the user-selected and discovered service
            // NsdServiceInfo.getHostAddresses() can now be connected to
            // without ACCESS_LOCAL_NETWORK permission
        }
    }
)
```
* **2. 路径 B：`ACCESS_LOCAL_NETWORK` 运行时权限检查与请求代码（Kotlin）**：
```kotlin
if (checkSelfPermission(Manifest.permission.ACCESS_LOCAL_NETWORK)
    != PackageManager.PERMISSION_GRANTED
) {
    requestPermissions(
        arrayOf(Manifest.permission.ACCESS_LOCAL_NETWORK),
        REQUEST_CODE
    )
}
```
* **3. NDK 网络阻断原因识别与 Android 16 已废弃测试命令**：
  * NDK 拦截判定接口：`android_getnetworkblockedreason(int sockFd)` 返回 `ANDROID_NETWORK_BLOCKED_REASON_LNP`（TCP 阻断）；UDP 及通用权限拒绝返回 `EPERM`。
  * Android 16 阶段遗留 Appcompat 调试命令（Android 17 起已由强制权限模型取代）：
```bash
adb shell am compat enable RESTRICT_LOCAL_NETWORK <package_name>
adb shell am compat disable RESTRICT_LOCAL_NETWORK <package_name>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [本地网络权限 | Privacy - Android Developers](https://developer.android.com/privacy-and-security/local-network-permission?hl=zh-cn)
