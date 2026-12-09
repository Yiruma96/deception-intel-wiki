# [事件] Android 9（API 28）全体与目标应用安全变更（2026-03更新）：后台闲置禁麦与禁摄、默认禁明文TLS与前台服务显式权限基线

* **攻击类型**：高危权限诱导与系统边界加固 · 后台闲置应用禁访麦克风/摄像头/传感器 / 通话记录独立权限组（`CALL_LOG`）/ Wi-Fi 与基站位置收紧 / 后台弹窗拉起强制 `FLAG_ACTIVITY_NEW_TASK` / 前台服务显式权限（`FOREGROUND_SERVICE`）/ 默认禁用明文流量强制 TLS 与 Private DNS
* **活跃时间与地区**：Android 9（API level 28）起引入，相关官方行为变更文档持续维护更新 · 全球 Android 设备 · 定量指标：同时涵盖「全体应用（All apps）」与「目标 API level 28+ 应用（Apps targeting API level 28+）」两大层面系统级安全约束；ICU 库升级至版本 60（支持 Emoji 5.0）
* **涉事软件与样本**：涉事系统权限、服务与安全机制包括 `FOREGROUND_SERVICE`、`CALL_LOG` 权限组（`READ_CALL_LOG`、`WRITE_CALL_LOG`、`PROCESS_OUTGOING_CALLS`）、`READ_PHONE_STATE`、`ACCESS_FINE_LOCATION`、`ACCESS_COARSE_LOCATION`、`ACCESS_WIFI_STATE`、`FLAG_ACTIVITY_NEW_TASK`、`Build.SERIAL` / `getSerial()`、`isCleartextTrafficPermitted()`、`NetworkCapabilities`（`TRANSPORT_VPN`、`NET_CAPABILITY_NOT_VPN`、`NET_CAPABILITY_NOT_METERED`）、`WebView`（`disableWebView()`、`setDataDirectorySuffix()`）、SECCOMP 过滤器、Conscrypt / Bouncy Castle / Crypto JCA Provider、Private DNS（DNS-over-TLS）、`StrictMode`、SELinux 独立应用域；原文为 Android Developers 官方平台变更规范，无具体恶意包名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：后台闲置禁麦、禁摄、禁传感器与通话记录/Wi-Fi 隐私收紧（All Apps Privacy Baseline）

* **行为序列与强迫交互**：
  1. **后台传感器与音视频采集封堵**：在 Android 9 设备上，只要应用处于后台状态（无论其 `targetSdkVersion` 为何），系统一律禁止其访问**麦克风（microphone）**或**摄像头（camera）**；同时，使用 `continuous` 报告模式的传感器（如加速度计、陀螺仪）以及使用 `on-change` 或 `one-shot` 报告模式的传感器均不再向后台应用投递事件。若应用确需在后台持续获取传感器事件，必须通过**前台服务（foreground service）**运行（向用户呈现明确的前台通知）。
  2. **通话记录与来去电号码权限剥离**：Android 9 新增独立的 `CALL_LOG` 权限组，将 `READ_CALL_LOG`、`WRITE_CALL_LOG` 与 `PROCESS_OUTGOING_CALLS` 从原 `PHONE` 权限组迁出；未获 `CALL_LOG` 权限即访问通话记录或处理去电会触发 `SecurityException`。并且，若应用未取得 `READ_CALL_LOG` 权限，`PHONE_STATE_CHANGED` 广播与 `PhoneStateListener` 中提供的来电/去电号码字段将一律为空（读取 `PHONE_STATE` intent 需同时持有 `READ_CALL_LOG` 与 `READ_PHONE_STATE`；读取 `onCallStateChanged()` 需持有 `READ_CALL_LOG`）。
  3. **Wi-Fi 与基站位置敏感信息屏蔽**：应用调用 `WifiManager.getConnectionInfo()` 获取当前连接的 SSID 与 BSSID 时，必须同时持有定位权限（`ACCESS_FINE_LOCATION` 或 `ACCESS_COARSE_LOCATION`）和 `ACCESS_WIFI_STATE`，且设备**系统位置服务开关（Settings > Location）必须处于开启状态**；`WifiManager` 的 `NETWORK_STATE_CHANGED_ACTION` 系统广播不再包含 `EXTRA_SSID`、`EXTRA_BSSID` 与 `EXTRA_NETWORK_INFO`，`getScanResults()` 与 `WifiP2pManager.discoverServices()` / `addServiceRequest()` 同样移除位置/身份数据；若用户关闭设备位置开关，蜂窝基站接口 `getAllCellInfo()`、`listen()`、`getCellLocation()`、`getNeighboringCellInfo()` 均不再返回结果。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本文档为 Android 9 官方行为变更与系统安全基线规范）。

#### 阶段 2：后台非 Activity 拉起强约束、非 SDK 接口拦截与 VPN 真实网络属性透传（All Apps Behavioral Guardrails）

* **行为序列与强迫交互**：
  1. **后台上下文拉起 Activity 强约束（`FLAG_ACTIVITY_NEW_TASK`）**：自 Android 9 起严格强制执行——应用无法从非 Activity 上下文（non-activity context）启动 Activity，除非在 Intent 中显式传入 `FLAG_ACTIVITY_NEW_TASK` 标志（修复了 Android 7.0 时期未严格拦截的漏洞）；未携带该标志的后台拉起请求将被系统直接拒绝并打印日志。
  2. **非 SDK 接口调用限制与弹窗警告**：无论应用通过直接调用、Java 反射（reflection）还是 JNI 访问受限的非 SDK 方法与字段，Android 9 均予以限制并在运行期通过 Toast 提示与日志条目向开发者/用户发出告警。
  3. **VPN 网络能力透传与流量标签防绕过**：Android 8.1 及以下版本仅向应用上报 `TRANSPORT_VPN` 而忽略底层真实网络计费状态；自 Android 9 起，VPN 调用 `setUnderlyingNetworks()` 后系统自动合并底层网络与 VPN 的传输和能力至 `NetworkCapabilities`（如准确反映 `NET_CAPABILITY_NOT_METERED`）。同时，应用被禁止直接读取 `/proc/net/xt_qtaguid` 文件（须改用 `TrafficStats` / `NetworkStatsManager`），且通过 binder IPC 跨进程传递 `ParcelFileDescriptor` 时保留 `setThreadStatsTag()` 套接字标记。
  4. **传输校验、内核沙箱与加密库清理**：TLS 主机名校验不再回退匹配证书 `commonName (CN)`，服务器证书必须携带匹配的 `subjectAltName (SAN)` 扩展否则不再受信任；进一步收紧基于 Android 8.0 的 SECCOMP 系统调用过滤；逐步弃用 Bouncy Castle 算法参数（AES、DESEDE、OAEP、EC，目标 API 28+ 调用将抛 `NoSuchAlgorithmException`）并彻底移除 Crypto JCA Provider（调用 `SecureRandom.getInstance("SHA1PRNG", "Crypto")` 抛 `NoSuchProviderException`）；彻底移除旧版 SD 卡安全加密文件（ASECs）；UTF-8 解码器严格拒绝非最短形式（如 `<C0, AF>`）与代理对；被暂停应用（suspended apps）的通知改由系统隐藏直至恢复，且 `StrictMode` 新增主线程域名解析网络违规检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：目标 API 28+ 前台服务显式权限与默认禁明文 TLS / Private DNS（Target API 28+ Permissions & Transport Security）

* **行为序列与强迫交互**：
  1. **前台服务强制权限声明（`FOREGROUND_SERVICE`）**：所有目标为 Android 9（API level 28）及以上且使用前台服务的应用，必须在清单中请求 `FOREGROUND_SERVICE` 权限（属普通权限，系统自动授予）；若未申请该权限即尝试创建前台服务，系统直接抛出 `SecurityException`。
  2. **默认禁用明文流量强制启用 TLS**：对于目标 API 28+ 应用，`isCleartextTrafficPermitted()` 默认返回 `false`；若应用确实需要对特定域名放行明文 HTTP，必须在自身的 Network Security Configuration（网络安全配置）中为对应域名显式配置 `cleartextTrafficPermitted="true"`。
  3. **遵循系统 Private DNS（DNS-over-TLS）**：目标为 Android 9 的应用应遵循系统 Private DNS API；当系统解析器启用 DNS-over-TLS 时，应用内置的任何自定义 DNS 客户端要么使用与系统相同主机名的加密 DNS，要么禁用自身解析逻辑改由系统解析器统一解析。
  4. **硬件序列号明文废弃**：在 Android 9 中，`Build.SERIAL` 对目标 API 28+ 应用恒定返回 `"UNKNOWN"`；应用如需读取设备硬件序列号，必须显式申请 `READ_PHONE_STATE` 权限后调用 `getSerial()`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：按应用独立 SELinux 域、跨进程 WebView 隔离与本地文件渲染防嗅探（Target API 28+ Sandbox & WebView Hardening）

* **行为序列与强迫交互**：
  1. **每应用独立 SELinux 域（Per-app SELinux domains）**：目标为 Android 9 及以上的应用禁止再利用全局可访问的 Unix 文件权限（world-accessible Unix permissions）与其他应用共享数据，强化 Android Application Sandbox 私有数据隔离边界；跨应用文件共享必须通过受控的 `ContentProvider` 完成。
  2. **跨进程 WebView 数据目录隔离**：禁止同一应用的多个进程共享同一个 `WebView` 数据目录（存放 Cookie、HTTP 缓存及其他持久/临时浏览数据）；应用应将所有使用 `WebView` 的 Activity 整合至单一进程并在其他进程调用 `disableWebView()` 防止依赖库误初始化，或必须在多进程使用前为每个进程调用 `WebView.setDataDirectorySuffix()` 分配独立数据目录后缀。
  3. **`file:` URI 禁止基于内容嗅探 MIME 类型**：此前版本可根据文件内容推断 MIME 类型；自 Android 9 起加载 `file:` URI 时，WebView 必须依据合法文件扩展名（如 `.html`、`.txt`、`.js`、`.css`）判定 MIME 类型——若文件无扩展名或扩展名不被识别（例如 `file:///sdcard/test` 即使内部包含 HTML 数据），一律按纯文本（plain text）渲染，防止通过内容嗅探引发安全漏洞。
  4. **界面焦点与 HTTP 客户端/多路复用收紧**：零面积（宽或高为 0）的 `View` 不再可聚焦，触摸模式下 Activity 不再隐式分配初始焦点；WebView 对 4/8 位十六进制 CSS 颜色按标准 RGBA（如 `#80ff8080` 解析为 50% 透明浅绿 `#80ff80`）而非旧版 ARGB 解析；Apache HTTP 客户端从 bootclasspath 彻底移除（须显式在清单声明兼容库，且使用非标准 `ClassLoader` 委托系统加载器查找 `org.apache.http.*` 的应用会触发 `NoClassDefFoundError`）；`NetworkStatsManager` 与 `getMultipathPreference()` 开始统计非默认网络流量并在日流量超阈值后返回 `false` 提示限制蜂窝多路流量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Apache HTTP 客户端显式兼容声明（源自官方 `AndroidManifest.xml` 配置片段）**：
```xml
<uses-library
    android:name="org.apache.http.legacy"
    android:required="false" />
```
* **关键权限、API 与安全配置约束汇总（源自 Android 9 官方两篇规范文档）**：
  * 全体应用（All apps）：后台禁麦/禁摄/禁传感器（`continuous`、`on-change`、`one-shot`）→ 须转用前台服务；`CALL_LOG` 权限组独立（`READ_CALL_LOG`、`WRITE_CALL_LOG`、`PROCESS_OUTGOING_CALLS`）；`WifiManager.getConnectionInfo()` SSID/BSSID 须位置权限 + `ACCESS_WIFI_STATE` + 系统定位开启；非 Activity 启动必须带 `FLAG_ACTIVITY_NEW_TASK`；TLS 强制校验 `subjectAltName (SAN)`（禁止回退 `CN`）；禁止直接读 `/proc/net/xt_qtaguid`；移除 `Crypto` JCA Provider 与 `ASECs`。
  * 目标 API 28+ 应用（Target 28+）：清单必须声明 `FOREGROUND_SERVICE`（否则抛 `SecurityException`）；`isCleartextTrafficPermitted()` 默认 `false`；`Build.SERIAL` 恒为 `"UNKNOWN"`（改用 `READ_PHONE_STATE` + `getSerial()`）；禁止全局可读写 Unix 权限共享数据（Per-app SELinux domains）；多进程 `WebView` 须用 `disableWebView()` 或 `WebView.setDataDirectorySuffix()` 隔离；`file:` URI 无扩展名一律按纯文本解析。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Behavior changes: apps targeting API level 28+ - Android Developers](https://developer.android.com/about/versions/pie/android-9.0-changes-28)
  * [Behavior changes: all apps (Android 9) - Android Developers](https://developer.android.com/about/versions/pie/android-9.0-changes-all)
