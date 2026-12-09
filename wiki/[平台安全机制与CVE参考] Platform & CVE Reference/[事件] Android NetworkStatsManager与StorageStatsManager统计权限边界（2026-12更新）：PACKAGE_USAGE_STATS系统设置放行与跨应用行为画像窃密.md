# [事件] Android NetworkStatsManager与StorageStatsManager统计权限边界（2026-12更新）：PACKAGE_USAGE_STATS系统设置放行与跨应用行为画像窃密

* **攻击类型**：高危权限诱导与跨应用行为画像窃密（诱导系统设置放行 `PACKAGE_USAGE_STATS` 系统级权限 + 跨应用网络流量与存储占用侦察）
* **活跃时间与地区**：官方文档最近更新于 2026 年 12 月 4 日 UTC · 全球 Android 终端生态 · 涉及 Android API Level 24（`Build.VERSION_CODES.N`）、API Level 29 与 API Level 31 等演进边界（官方文档未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：Android 系统统计 API 类 `android.app.usage.NetworkStatsManager` 与 `android.app.usage.StorageStatsManager`；核心受控权限 `android.Manifest.permission.PACKAGE_USAGE_STATS`（系统级权限，对应系统设置中“有权查看使用情况的应用”）；特权豁免主体包括 Profile owner、Device owner 与 carrier-privileged 应用（未绑定单一在野恶意样本包名或 SHA-256 哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：声明 `PACKAGE_USAGE_STATS` 并引导用户前往系统设置手动放行

* **行为序列与强迫交互**：
  1. 根据 Android Developers 2026 年 12 月 4 日更新的官方参考文档，`Manifest.permission.PACKAGE_USAGE_STATS` 属于系统级权限（`system-level permission`），默认**不会**直接授予普通或第三方应用（`will not be granted to third-party apps / normal apps`）。
  2. 但官方文档同时明确指出：在应用清单中声明 `PACKAGE_USAGE_STATS` 即表达使用该 API 的意图，终端用户可通过系统“设置（Settings）”应用手动为其授予该权限（对应系统特殊应用访问中的“有权查看使用情况的应用”）。
  3. 在端侧诱骗场景中，伪装为空间清理、缓存扫描、省电优化或流量监控的第三方工具常以“需要统计各应用缓存与流量”为由，引导用户跳转系统设置页手动打开该开关。
* **真实诱骗原话 / 界面文案**：原文为 Android Developers 官方 API 技术文档，未收录具体恶意软件诱导话术。

#### 阶段 2：借 `NetworkStatsManager` 跨应用采集网络活跃时段与流量桶数据

* **行为序列与强迫交互**：
  1. 默认情况下（自 `Build.VERSION_CODES.N` 起），应用调用 `NetworkStatsManager` 无需权限即可读取**自身**的网络用量统计；但一旦用户通过 Settings 授予 `PACKAGE_USAGE_STATS`，普通应用即可突破自身边界，调用 `querySummaryForDevice` 或查询其他应用的网络用量历史。
  2. 攻击者可通过 `queryDetails`、`queryDetailsForUid`、`queryDetailsForUidTag`、`queryDetailsForUidTagState` 按离散时间桶（`NetworkStats.Bucket`，时间粒度为小时级）以及 `querySummary`、`querySummaryForUser` 获取各 UID 在 `ConnectivityManager.TYPE_MOBILE` 或 `TYPE_WIFI` 下的网络交互汇总与明细；自 API Level 29 与 API Level 31 收紧 `subscriberId` 访问限制后，调用方传入 `null` 仍可分别获取全部移动网络或全部 Wi-Fi 网络的用量数据。
  3. 应用还可调用 `registerUsageCallback` 指定字节阈值（`thresholdBytes`）与 `NetworkStatsManager.UsageCallback`，在指定网络流量超过阈值时持续接收系统回调通知（只要进程存活且未调用 `unregisterUsageCallback`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：借 `StorageStatsManager` 跨包盘点应用列表与存储空间画像

* **行为序列与强迫交互**：
  1. 同理，`StorageStatsManager` 在查询自身包名或 UID 时无需任何权限，但查询任意其他包名（`queryStatsForPackage`）、其他 UID（`queryStatsForUid`）、特定用户总体统计（`queryStatsForUser`）或外部共享存储统计（`queryExternalStatsForUser`）时，均要求持有 `android.Manifest.permission#PACKAGE_USAGE_STATS`。
  2. 获权后的恶意应用可针对目标包名或 UID 传入存储卷 UUID（如 `StorageManager.UUID_DEFAULT`）及 `UserHandle`，批量获取其应用体积、数据与缓存统计，与网络流量活跃规律交叉关联，形成整机已安装金融、钱包或社交类应用的精细画像。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：结合跨应用侦察时机触发覆盖钓鱼或推送诱骗

* **行为序列与强迫交互**：
  1. 如旧档案调研汇总所述，恶意或灰产工具在获取 `PACKAGE_USAGE_STATS` 后，不仅可配合常规前台应用侦察监听目标网银或加密钱包包名，还能结合 `NetworkStatsManager` 与 `StorageStatsManager` 掌握用户高活跃时段及网络数据交互规律。
  2. 当监测到目标金融或钱包应用进入前台并产生网络交互窗口时，恶意应用可趁机拉起悬浮窗覆盖或高仿真推送通知，精准实施凭据窃取或交易劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Android Developers 官方参考文档（2026-12-04 更新）中界定跨应用统计能力与 `PACKAGE_USAGE_STATS` 权限边界的核心 Java API 方法签名：

1. **`android.app.usage.NetworkStatsManager` 核心查询与回调接口**（调用 `querySummaryForDevice` 或查询非自身应用统计均要求 `Manifest.permission.PACKAGE_USAGE_STATS`，否则抛出 `SecurityException` 或返回受限结果）：

```java
public NetworkStats queryDetails(int networkType, String subscriberId, long startTime, long endTime)
public NetworkStats queryDetailsForUid(int networkType, String subscriberId, long startTime, long endTime, int uid)
public NetworkStats queryDetailsForUidTag(int networkType, String subscriberId, long startTime, long endTime, int uid, int tag)
public NetworkStats queryDetailsForUidTagState(int networkType, String subscriberId, long startTime, long endTime, int uid, int tag, int state)
public NetworkStats querySummary(int networkType, String subscriberId, long startTime, long endTime)
public NetworkStats.Bucket querySummaryForDevice(int networkType, String subscriberId, long startTime, long endTime)
public NetworkStats.Bucket querySummaryForUser(int networkType, String subscriberId, long startTime, long endTime)
public void registerUsageCallback(int networkType, String subscriberId, long thresholdBytes, NetworkStatsManager.UsageCallback callback, Handler handler)
```

2. **`android.app.usage.StorageStatsManager` 跨应用与外部存储查询接口**（查询任意非自身 `packageName` / `uid` 或用户级外部存储均要求 `android.Manifest.permission#PACKAGE_USAGE_STATS`）：

```java
public ExternalStorageStats queryExternalStatsForUser(UUID storageUuid, UserHandle user)
public StorageStats queryStatsForPackage(UUID storageUuid, String packageName, UserHandle user)
public StorageStats queryStatsForUid(UUID storageUuid, int uid)
public StorageStats queryStatsForUser(UUID storageUuid, UserHandle user)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NetworkStatsManager | API reference - Android Developers](https://developer.android.com/reference/android/app/usage/NetworkStatsManager)
  * [StorageStatsManager | API reference - Android Developers](https://developer.android.com/reference/android/app/usage/StorageStatsManager)
