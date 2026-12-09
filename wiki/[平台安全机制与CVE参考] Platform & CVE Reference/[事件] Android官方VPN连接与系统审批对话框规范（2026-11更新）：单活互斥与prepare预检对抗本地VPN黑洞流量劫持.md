# [事件] Android官方VPN连接与系统审批对话框规范（2026-11更新）：单活互斥与prepare预检对抗本地VPN黑洞流量劫持

* **攻击类型**：基于系统 `VpnService` 授权机制与单活互斥规则滥用的本地虚拟专用网络（VPN）流量劫持与黑洞阻断风险（Android Connectivity 官方开发与安全机制规范）
* **活跃时间与地区**：Android 4.0（API Level 14）首次引入自定义 VPN API，Android 7.0（API Level 24）引入 Always-on VPN，Android 8.0（API Level 26）加入后台服务前台化限制与系统警告弹窗，Android 8.1（API Level 27）加入 `SUPPORTS_ALWAYS_ON` 退出开关；官方文档于 2026 年 11 月更新（追踪记录时间：`2026-11`） · 全球范围
* **涉事软件与样本**：涉事系统服务、API 与配置项：`android.net.VpnService`、`VpnService.Builder`、`VpnService.prepare()`、`VpnService.protect()`、`VpnService.Builder.establish()`、`addAddress()`、`addRoute()`（开放路由 `0.0.0.0/0` 或 `::/0`）、`addDnsServer()`、`addAllowedApplication()`、`addDisallowedApplication()`、`allowBypass()`、`Service.startForeground()`、`onRevoke()`、`DatagramSocket.connect()`、`DatagramSocket.close()`、`ParcelFileDescriptor.close()`、`ConnectivityManager.bindProcessToNetwork()`、`Network.bindSocket()`；清单权限与元数据：`android.permission.BIND_VPN_SERVICE`、Intent Action `android.net.VpnService`、元数据 `android.net.VpnService.SUPPORTS_ALWAYS_ON`；系统设置面板 `Settings > Network & Internet > VPN`（含 `Block connections without VPN` 开关）；AOSP 参考示例项目 `ToyVPN`。本案无关联本地恶意样本与哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：声明 `BIND_VPN_SERVICE` 并借 `VpnService.prepare()` 触发系统连接审批框

* **行为序列与强迫交互**：
  1. 应用在 `AndroidManifest.xml` 中注册继承自 `VpnService` 的服务组件，声明 `android.permission.BIND_VPN_SERVICE` 权限以限制仅系统可绑定该服务，并通过 `android.net.VpnService` Intent Filter 向系统暴露服务入口。
  2. 在首次建立本地虚拟网络接口之前，应用必须调用 `VpnService.prepare()` 进行预检。若用户尚未授予该应用 VPN 权限，该方法返回一个系统 Activity Intent，拉起与相机、通讯录等权限对话框形态相似的系统级连接请求确认对话框（connection request dialog），提示用户确认是否信任该 VPN 并接受请求（仅当应用已被设为当前已授权 VPN 时才返回 `null`）。
  3. 当非正统 VPN 工具（如各类以网络加速、广告拦截或安全检测为包装的应用）引导用户点击确认该系统级审批框时，即可合法取得接管设备网络路由的虚拟网卡构建权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：触发单活互斥机制顶掉已有 VPN 并建立本地 TUN 接口

* **行为序列与强迫交互**：
  1. Android 系统规定每个用户（或工作资料 work profile）在同一时刻仅能保持一个活跃的 `VpnService` 实例；当新的 VPN 服务启动时，系统会自动停止此前处于活跃状态的 VPN 服务（通过调用旧服务的 `onRevoke()` 回调释放原有隧道与文件描述符，此时系统已切换至替代网络接口）。
  2. 获得授权的应用按系统规定顺序建立本地隧道：先调用 `VpnService.protect()` 将自身隧道套接字排除在系统 VPN 路由之外以避免环形死锁，随后调用 `DatagramSocket.connect()` 建立转发套接字，再通过 `VpnService.Builder` 至少配置 `addAddress()`（本地 TUN 地址与子网掩码）与 `addRoute()`（如开放路由 `0.0.0.0/0` 或 `::/0`）及 `addDnsServer()`，最后调用 `establish()` 获取 `ParcelFileDescriptor` 句柄开始读写系统数据包。
  3. 自 Android 8.0（API Level 26）起，若服务由系统在后台通过 `onStartCommand()` 拉起，应用须调用 `Service.startForeground()` 转为前台服务；激活期间系统强制在状态栏显示 VPN 钥匙图标、在快捷设置栏显示信息面板，并要求应用展示一条不可滑动清除（non-dismissible）的常驻通知。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借分应用路由过滤与 Always-on 选项持久化接管网络

* **行为序列与强迫交互**：
  1. **分应用（Per-app VPN）与全流量接管**：应用在建连前可通过 `VpnService.Builder.addAllowedApplication()` 或 `addDisallowedApplication()` 指定走 VPN 的已安装应用包名列表（两者不可同时设置）；若均不设置，系统默认将全机所有应用的网络流量送入该本地 TUN 接口。
  2. **始终开启 VPN（Always-on VPN）与断网阻断机制**：在 Android 7.0（API Level 24）及以上设备中，除非应用显式配置 `SERVICE_META_DATA_SUPPORTS_ALWAYS_ON` 为 `false`，否则系统可在开机时自动拉起该 VPN 并持续保活；若用户在系统设置中开启“阻断未通过 VPN 的连接（Block connections without VPN）”（设置项会弹出无网络提示并要求确认或取消），则所有未经过该 VPN 或不在允许/禁止列表中的流量均会被系统阻断（即便其他应用尝试通过 `bindProcessToNetwork()` 或 `bindSocket()` 绕过，也将在开启强制阻断后失去网络连接）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：本地 TUN 接口流量截获、DNS 篡改与黑洞阻断风险

* **行为序列与强迫交互**：
  1. 建立本地 TUN 接口后，应用从本地接口文件描述符读取全部出站 IP 数据包，并将回写数据包注入本地接口缓冲区。
  2. 若应用未遵循官方“必须使用强加密向 VPN 网关传输数据”的安全警告，或恶意构造本地转发/丢弃逻辑，即可利用所接管的 `0.0.0.0/0` 路由与自定义 `addDnsServer()` 在本地无感实施流量黑洞阻断、DNS 解析劫持，或配合弱 TLS 校验应用在本地节点展开中间人流量监听。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers 官方《VPN》规范披露了清单声明、本地 TUN 隧道构建及分应用过滤的标准配置与代码模式：

* **`AndroidManifest.xml` 中 `VpnService` 声明与退出 Always-on 元数据配置**：
```xml
<service
    android:name=".MyVpnService"
    android:permission="android.permission.BIND_VPN_SERVICE">
    <intent-filter>
        <action android:name="android.net.VpnService"/>
    </intent-filter>
    <meta-data
        android:name="android.net.VpnService.SUPPORTS_ALWAYS_ON"
        android:value=false/>
</service>
```

* **`Vpn.kt`：本地 TUN 接口、开放路由与 DNS 配置代码**：
```kotlin
// Configure a new interface from our VpnService instance. This must be done
// from inside a VpnService.
val builder = Builder()
// Create a local TUN interface using predetermined addresses. In your app,
// you typically use values returned from the VPN gateway during handshaking.
val localTunnel = builder
    .addAddress("192.168.2.2", 24)
    .addRoute("0.0.0.0", 0)
    .addDnsServer("192.168.1.1")
    .establish()
```

* **`Vpn.kt`：Per-app VPN 指定包名列表与 IPv6 接口配置代码**：
```kotlin
// The apps that will have access to the VPN.
val appPackages = arrayOf(
    "com.android.chrome",
    "com.google.android.youtube",
    "com.example.a.missing.app"
)
// Loop through the app packages in the array and confirm that the app is
// installed before adding the app to the allowed list.
val builder = Builder()
for (appPackage in appPackages) {
    try {
        packageManager.getPackageInfo(appPackage, 0)
        builder.addAllowedApplication(appPackage)
    } catch (e: PackageManager.NameNotFoundException) {
        // The app isn't installed.
    }
}
// Complete the VPN interface config.
val localTunnel = builder
    .addAddress("2001:db8::1", 64)
    .addRoute("::", 0)
    .establish()
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [VPN | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/vpn)
