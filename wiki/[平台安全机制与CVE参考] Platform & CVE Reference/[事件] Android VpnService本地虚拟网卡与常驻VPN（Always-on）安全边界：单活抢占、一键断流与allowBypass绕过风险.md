# [事件] Android VpnService本地虚拟网卡与常驻VPN（Always-on）安全边界：单活抢占、一键断流与allowBypass绕过风险

* **攻击类型**：高危权限诱导与流量劫持/分流边界滥用（`VpnService` 本地虚拟 TUN 网卡劫持、单活连接抢占、常驻 Always-on VPN 接管及 `allowBypass()` 流量绕过风险）
* **活跃时间与地区**：Android 4.0（API 14）起引入、Android 7.0（API 24）引入 Always-on、Android 8.0/8.1（API 26/27）强化后台与停用元数据约束（文档最后更新：`2026-12-04 UTC`） · 全球 · 原文为官方 API 与开发规范，未披露具体在野发案量或涉案金额
* **涉事软件与样本**：核心系统类 `android.net.VpnService` 与 `android.net.VpnService.Builder`；核心权限与意图过滤器 `android.permission.BIND_VPN_SERVICE`、`android.net.VpnService`（`SERVICE_INTERFACE`）、`android.net.VpnService.SUPPORTS_ALWAYS_ON`（`SERVICE_META_DATA_SUPPORTS_ALWAYS_ON`）；关键方法 `VpnService.prepare(Context)`、`VpnService.protect()`、`VpnService.Builder.establish()`、`VpnService.Builder.allowBypass()`、`VpnService.Builder.addAllowedApplication()` / `addDisallowedApplication()`、`VpnService.onRevoke()`、`VpnService.isAlwaysOn()`、`VpnService.isLockdownEnabled()`、`DevicePolicyManager.setAlwaysOnVpnPackage()`、`ConnectivityManager.bindProcessToNetwork()`、`Network.bindSocket()`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导触发 `VpnService.prepare(Context)` 获取系统连接授权

* **行为序列与强迫交互**：
  1. 依据 Android 官方 `VpnService` 规范，应用必须在清单文件中声明继承 `VpnService` 的服务并绑定 `android.permission.BIND_VPN_SERVICE` 权限与 `android.net.VpnService` intent-filter。
  2. 在应用首次尝试创建 VPN 连接前，必须调用 `VpnService.prepare(Context)`；若用户尚未对该应用授权，方法将返回一个系统 Activity Intent，应用通过 `Activity.startActivityForResult` 启动后，系统会弹出连接请求对话框，提示设备使用者确认是否信任该 VPN 并接受请求。恶意或灰产应用常在功能引导页诱导用户点击信任并确认授权（返回 `Activity.RESULT_OK`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：抢占单活 VPN 通道并建立本地虚拟 TUN 网卡

* **行为序列与强迫交互**：
  1. 用户确认后，应用按顺序调用 `VpnService.protect()`（防止隧道套接字回环进 VPN）、建立到远端网关的隧道连接，并经 `VpnService.Builder` 配置地址（`addAddress()`）、路由（如 `0.0.0.0/0` 或 `::/0`）及 DNS（`addDnsServer()`），随后调用 `VpnService.Builder.establish()` 获取 `ParcelFileDescriptor` 文件描述符，从而在无需 Root 的情况下读写整机传出/传入 IP 数据包。
  2. **单活抢占机制**：同一用户（或同一工作资料）同一时刻仅允许一条活跃 VPN 连接。新应用一旦获准准备或建立连接，系统会自动停用先前正在运行的 VPN 接口并向原服务回调 `onRevoke()`（默认触发 `Service.stopSelf()`），恶意应用可借此挤掉原有的合规安全或企业 VPN 连接。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：配置常驻（Always-on）持久化与 `allowBypass` / 分流绕过

* **行为序列与强迫交互**：
  1. **Always-on 持久化接管**：对于目标 API 24 及以上且未通过 `SERVICE_META_DATA_SUPPORTS_ALWAYS_ON = false`（API 27+）显式停用的 VPN 应用，用户可在“设置”>“网络和互联网”>“VPN”（或管理员通过 `DevicePolicyManager.setAlwaysOnVpnPackage`）将其设为“始终开启的 VPN”（Always-on）。此后系统会在开机重启或应用升级后自动在后台拉起该服务（Android 8.0+ 要求后台拉起后立即调用 `Service.startForeground()` 转入前台）。
  2. **按应用过滤与 `allowBypass()` 绕过**：应用可在建立连接前通过 `addAllowedApplication()` 或 `addDisallowedApplication()` 指定仅部分应用走 VPN 或将特定应用排除在外；更进一步，若建立接口时调用 `VpnService.Builder.allowBypass()`（启动后不可更改），任何应用均可通过 `ConnectivityManager.bindProcessToNetwork()` 或 `Network.bindSocket()` 显式绑定底层网络以绕过 VPN 隧道直连外部网络。只有在用户或 IT 管理员开启“屏蔽未使用 VPN 的所有连接”（Lockdown 模式，`isLockdownEnabled()`）时，系统才会阻断此类绑定特定网络的绕过流量（同时导致未在允许/禁止名单外的应用在 VPN 连接前无法联网）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统显性可见性约束与一键断流恢复机制

* **行为序列与强迫交互**：
  1. 为防止本地虚拟网卡在后台完全静默劫持流量，Android 在运行全程施加了多层不可隐藏的系统级可见性与一键断流约束：
     - 状态栏持续显示 VPN（钥匙）图标；
     - 下拉“快捷设置”托盘展示当前 VPN 信息面板，点按可弹出含详细连接信息、断开按钮及“设置”跳转链接的系统对话框；
     - 活跃期间显示不可关闭的系统通知；若已启用 Always-on 但连接断开或失败，系统同样展示无法关闭的通知（点按弹出说明弹窗，直至重新连接或关闭 Always-on 才消失）；
     - 用户随时可在“设置”>“网络和互联网”>“VPN”中断开、取消保存 VPN 或关闭“始终开启的 VPN”（触发 `onRevoke()`）；当文件描述符关闭、应用崩溃或被系统查杀时，系统会自动恢复原始网络路由。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **标准清单声明与 Always-on 停用配置（源自 Android Developers 官方文档）**：

```xml
<service
    android:name=".MyVpnService"
    android:permission="android.permission.BIND_VPN_SERVICE">
    <intent-filter>
        <action android:name="android.net.VpnService"/>
    </intent-filter>
    <!-- 可选：API 27+ 显式声明不支持始终开启的 VPN（缺省默认为 true） -->
    <meta-data
        android:name="android.net.VpnService.SUPPORTS_ALWAYS_ON"
        android:value="false"/>
</service>
```

* **`VpnService.Builder` 全局路由与分流控制代码特征**：

```kotlin
// 建立全流量接管（0.0.0.0/0）与自定义 DNS 的本地 TUN 接口
val builder = Builder()
val localTunnel = builder
    .addAddress("192.168.2.2", 24)
    .addRoute("0.0.0.0", 0)
    .addDnsServer("192.168.1.1")
    .establish()
```

```kotlin
// 按应用过滤：仅允许指定包名走 VPN（与 addDisallowedApplication() 互斥）
val appPackages = arrayOf("com.android.chrome", "com.google.android.youtube", "com.example.a.missing.app")
val builder = Builder()
for (appPackage in appPackages) {
    try {
        packageManager.getPackageInfo(appPackage, 0)
        builder.addAllowedApplication(appPackage)
    } catch (e: PackageManager.NameNotFoundException) {
        // The app isn't installed.
    }
}
val localTunnel = builder
    .addAddress("2001:db8::1", 64)
    .addRoute("::", 0)
    .establish()
```

* **核心权限边界要点**：
  * `VpnService.prepare(Context)` 返回 `null` 仅表示当前已获准备或此前已获用户同意；由于另一款 VPN 应用随时可能抢占单活席位导致授权被撤销（触发 `onRevoke()`），服务每次建连前均须重新检查准备状态。
  * 调用 `VpnService.Builder.allowBypass()` 后，仅当未开启“屏蔽未使用 VPN 的所有连接”（`isLockdownEnabled()`）且目标进程主动调用 `bindProcessToNetwork()` / `bindSocket()` 时，流量才会绕过 VPN 接口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [VpnService | API reference - Android Developers](https://developer.android.com/reference/android/net/VpnService)
  * [VPN | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/vpn?hl=zh-cn)
