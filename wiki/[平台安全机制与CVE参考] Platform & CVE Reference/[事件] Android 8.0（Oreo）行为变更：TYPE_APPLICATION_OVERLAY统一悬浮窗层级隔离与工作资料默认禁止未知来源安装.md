# [事件] Android 8.0（Oreo）行为变更：TYPE_APPLICATION_OVERLAY统一悬浮窗层级隔离与工作资料默认禁止未知来源安装

* **攻击类型**：高危权限诱导与系统边界加固 · 悬浮窗层级劫持隔离（`SYSTEM_ALERT_WINDOW` / `TYPE_APPLICATION_OVERLAY`）/ 未知来源应用安装权限细粒度收紧 / 运行时权限组按需单权授予 / 后台执行与隐私标识符隔离
* **活跃时间与地区**：Android 8.0（API level 26）起全平台生效 · 全球 Android 设备 · 定量指标：API level 26 平台级变更；禁用 5 类旧式高优先级系统警报窗类型（`TYPE_PHONE`、`TYPE_PRIORITY_PHONE`、`TYPE_SYSTEM_ALERT`、`TYPE_SYSTEM_OVERLAY`、`TYPE_SYSTEM_ERROR`），统一迁移至 `TYPE_APPLICATION_OVERLAY`；后台前台服务拉起后限定 **5 秒内**调用 `startForeground()`；Bluetooth 5 扫描数据上限突破此前约 60 字节限制
* **涉事软件与样本**：涉事系统窗口与权限组件包括 `SYSTEM_ALERT_WINDOW`、`TYPE_APPLICATION_OVERLAY`、`INSTALL_NON_MARKET_APPS`、`DISALLOW_INSTALL_UNKNOWN_SOURCES`、`canRequestPackageInstalls()`、`GET_ACCOUNTS`、`AccountManager`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`READ_PHONE_STATE`、`READ_CONTACTS`、`ACCESS_NETWORK_STATE`、`WebView`、`ContentProvider`、`LauncherApps`、`ShortcutManager`、`SECCOMP` 过滤器；原文为 Android Developers 官方平台行为变更规范，无具体恶意包名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：悬浮窗层级隔离与强制置于关键系统窗口之下（Alert Windows / `TYPE_APPLICATION_OVERLAY`）

* **行为序列与强迫交互**：
  1. 针对申请 `SYSTEM_ALERT_WINDOW` 权限并试图在其他应用及系统界面上方绘制悬浮窗的行为，Android 8.0（API level 26）按目标 API 级别实施两级强制约束：
  2. **对全体应用生效**：若应用仍使用 `TYPE_PHONE`、`TYPE_PRIORITY_PHONE`、`TYPE_SYSTEM_ALERT`、`TYPE_SYSTEM_OVERLAY` 或 `TYPE_SYSTEM_ERROR` 窗口类型尝试置顶显示，系统强制令这些窗口**始终渲染在使用 `TYPE_APPLICATION_OVERLAY` 类型的窗口之下**。
  3. **对目标 API 26+ 应用生效**：彻底禁止再使用上述 5 种旧式窗口类型，必须改用统一的 `TYPE_APPLICATION_OVERLAY`；且该窗口类型具备三项系统级视觉与控制保障：
     * 应用警报窗**永远位于状态栏与输入法（IME）等关键系统窗口之下**；
     * 系统有权自动移动或调整 `TYPE_APPLICATION_OVERLAY` 窗口的尺寸以改善屏幕呈现；
     * 用户只需下拉**通知栏（notification shade）**，即可直接进入系统设置屏蔽指定应用继续显示 `TYPE_APPLICATION_OVERLAY` 悬浮窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本文档为 Android 8.0 官方行为变更与系统隔离规范）。

#### 阶段 2：未知来源安装权限细粒度管控与工作资料默认封禁（Install Unknown Apps & Managed Profiles）

* **行为序列与强迫交互**：
  1. 针对目标为 Android 8.0（API level 26+）的应用，系统正式移除全局「Allow unknown sources（允许未知来源）」设置开关，改由按来源应用逐一授权的「Install unknown apps（安装未知应用）」权限管控非应用商店 APK 安装。
  2. 在通用 API 层面，旧版系统设置项 `INSTALL_NON_MARKET_APPS` 的返回值恒定为 `1`，应用必须改用 `canRequestPackageInstalls()` 判断自身是否获准通过包安装器请求安装；若尝试调用 `setSecureSetting()` 修改 `INSTALL_NON_MARKET_APPS`，系统直接抛出 `UnsupportedOperationException`（须改用 `DISALLOW_INSTALL_UNKNOWN_SOURCES` 用户限制）。
  3. **工作资料默认加固**：在运行 Android 8.0 的设备上新建托管工作资料（Managed Profiles）时，系统**自动默认启用 `DISALLOW_INSTALL_UNKNOWN_SOURCES`**；对于从旧版升级到 Android 8.0 的既有工作资料，系统同样自动启用该限制（仅当资料所有者在升级前显式将 `INSTALL_NON_MARKET_APPS` 设为 `1` 时例外）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：运行时权限组单权授予、账号发现与后台执行收紧（Permissions, Accounts & Background Limits）

* **行为序列与强迫交互**：
  1. **修复同组权限连带静默授予漏洞（Permissions）**：在 Android 8.0 之前，当应用请求某运行时权限并获批时，系统会错误地将清单元中同属该权限组的其余权限一并自动授予；针对目标 API 26+ 应用，首次仅授予明确请求的单个权限（例如仅请求 `READ_EXTERNAL_STORAGE` 时不会同时授予 `WRITE_EXTERNAL_STORAGE`，但同一权限组内的后续请求在用户已授权同组权限后仍会自动授予而不二次弹窗）。
  2. **账号访问与发现收紧（`GET_ACCOUNTS`）**：仅凭 `GET_ACCOUNTS` 权限不再足以读取用户账号，应用必须由账号认证器持有该账号或经用户通过 `AccountManager.newChooseAccountIntent()` 等途径明确授权后，方可调用 `AccountManager.getAccounts()`；同时废弃 `LOGIN_ACCOUNTS_CHANGED_ACTION` 广播，改用 `addOnAccountsUpdatedListener()`。
  3. **后台服务、隐式广播与后台定位限制**：应用进入无活跃组件的 `cached` 状态时系统释放其持有的 wakelock；清单中禁止静态注册大部分隐式广播；后台不再允许直接调用 `startService()`（目标 API 26+ 抛出 `IllegalStateException`），必须通过 `Context.startForegroundService()` 启动并在创建后 **5 秒内**调用 `startForeground()`；后台应用接收 FLP、Geofencing、GNSS Measurements、Location Manager 与 Wi-Fi Manager 位置更新的频次大幅降低。
  4. **快捷方式与无障碍交互规范化**：屏蔽隐式广播 `com.android.launcher.action.INSTALL_SHORTCUT`，必须改用 `ShortcutManager.requestPinShortcut()` 固定桌面快捷方式；无障碍框架将双击手势统一转换为 `ACTION_CLICK`，并使无障碍服务可感知 `TextView` 中的全部 `ClickableSpan`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：设备标识符隔离、网络传输加固与内核沙箱强化（Privacy, Security & Sandbox）

* **行为序列与强迫交互**：
  1. **设备与通信隐私隔离**：新安装应用的 `ANDROID_ID` 改为按「**应用签名密钥 + 用户 + 设备**」唯一生成（不同签名密钥的应用在同一设备上无法获取相同 `ANDROID_ID`）；`net.hostname` 查询返回 `null`，`net.dns1`–`net.dns4` 系统属性不再可用（须具备 `ACCESS_NETWORK_STATE` 并通过 `NetworkRequest` / `NetworkCallback` 获取网络信息）；`Build.SERIAL` 废弃，改用需 `READ_PHONE_STATE` 权限的 `Build.getSerial()`；`LauncherApps` API 禁止工作资料应用探测主个人资料已安装应用；`READ_CONTACTS` 读取联系人使用频次（`TIMES_CONTACTED`、`TIMES_USED`、`LAST_TIME_CONTACTED`、`LAST_TIME_USED`）返回近似值而非精确记录。
  2. **网络安全与进程沙箱**：平台彻底移除 SSLv3 支持，`HttpsURLConnection` 不再回退至不安全的早期 TLS/SSL 协议；若应用网络安全配置禁用明文流量，其 `WebView` 严格禁止访问 HTTP 网页（必须使用 HTTPS）；代理选择仅能基于 scheme/host/port（不再向自定义 `ProxySelector` 暴露路径、查询参数与片段），且建立 HTTPS 隧道时不再向代理泄露原始 `user-agent` 与 `proxy-authorization` 头，同时拒绝主机名包含空标签的畸形 URI（直接返回 `null`）。
  3. **内核过滤与原生库加固**：Android 8.0 对所有应用启用 **SECCOMP（Secure Computing）过滤器**，将允许的系统调用严格限制在 bionic 暴露列表范围内；`WebView` 默认在独立多进程沙箱中运行；目标 API 26+ 应用的原生库（native libraries）若包含同时具备可写与可执行（Writable and Executable）属性的加载段，将被拒绝加载；`ContentResolver.notifyChange()` 与 `registerContentObserver()` 强制要求 URI 具备带权限声明的有效 `ContentProvider`；应用不能再假定 APK 路径以 `-1` 或 `-2` 结尾（须通过 `sourceDir` 读取），且多个类加载器禁止通过同一 `DexFile` 对象定义类（触发 `InternalError`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android 8.0 窗口类型迁移与权限/API 对照（源自官方规范）**：
  * 废弃/降级窗口类型：`TYPE_PHONE`、`TYPE_PRIORITY_PHONE`、`TYPE_SYSTEM_ALERT`、`TYPE_SYSTEM_OVERLAY`、`TYPE_SYSTEM_ERROR` → 统一迁移：`TYPE_APPLICATION_OVERLAY`（需 `SYSTEM_ALERT_WINDOW` 权限）。
  * 未知来源安装校验替代接口：`Settings.Secure.INSTALL_NON_MARKET_APPS`（只读返回 `1`，调用 `setSecureSetting()` 抛 `UnsupportedOperationException`） → 替代为 `PackageManager.canRequestPackageInstalls()` 与 `UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES`。
  * 文档示例的畸形 URI 拒绝日志与运行时约束信息：
    * ADB 拒绝空标签主机名提示：`"URI example..com has empty labels in the hostname. This is malformed and will not be accepted in future Android releases."`
    * 多类加载器共享 `DexFile` 拒绝异常：`"Attempt to register dex file <filename> with multiple class loaders"`
  * 文档所附 `WebView` 浏览器 UA 误判检测片段（涉及构建标识符 `OPR`）：
```javascript
if(p.match(/OPR/)){k="Opera";c=p.match(/OPR\/(\d+.\d+)/);n=new Ext.Version(c[1])}
```
  * 文档所附 `List.sort()` 兼容实现片段（规避与 `Collections.sort()` 递归栈溢出）：
```java
@Override
public void sort(Comparator<? super E> comparator) {
    if (Build.VERSION.SDK_INT <= 25) {
        Collections.sort(this);
    } else {
        super.sort(comparator);
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 8.0 Behavior Changes - Android Developers](https://developer.android.com/about/versions/oreo/android-8.0-changes)
