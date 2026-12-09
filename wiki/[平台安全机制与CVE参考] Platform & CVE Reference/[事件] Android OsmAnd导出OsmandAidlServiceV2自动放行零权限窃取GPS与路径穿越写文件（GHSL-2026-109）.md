# [事件] Android OsmAnd导出OsmandAidlServiceV2自动放行零权限窃取GPS与路径穿越写文件（GHSL-2026-109）

* **攻击类型**：高危权限与跨应用边界绕过（导出无权限限制 AIDL 服务 + `isAppEnabled()` 默认放行导致的零权限实时 GPS 窃取、路径穿越任意写/删文件及运行日志与轨迹枚举，对应 CWE-22、CWE-862、CWE-200、CWE-926）
* **活跃时间与地区**：2026-04-14 由 GitHub Security Lab 研究员 `@Kwstubbs`（Kevin Stubbings）向厂商提交漏洞报告；2026-06-28 维护者确认修复；2026-10-01 公开披露（CVE-2026-65995） · 全球受影响 Android 端侧设备
* **涉事软件与样本**：受影响应用 `OsmAnd`（Tested Version `OsmAnd_5.3.3`，提交 `3043c92b27b24a0b2c848bc7041cf5f69ede4ed6`；关联包名 `net.osmand` / `net.osmand.plus`）；导出服务 `net.osmand.aidl.OsmandAidlServiceV2`（及 V1 服务 `OsmandAidlService`）；漏洞编号 `GHSL-2026-109` / `CVE-2026-65995`；无已挂载本地样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导安装或驻留零权限恶意应用

* **行为序列与强迫交互**：
  1. 攻击者诱导目标 Android 设备安装或驻留一个完全不声明敏感权限（未申请 `ACCESS_FINE_LOCATION` 等任何位置或存储权限）的恶意伴生应用。
  2. 由于恶意应用在安装清单中表现为“零敏感权限”，用户及常规权限审查较难在安装阶段感知其潜在定位追踪与数据篡改能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：后台静默绑定导出 AIDL 服务并触发自动放行

* **行为序列与强迫交互**：
  1. 恶意应用在后台直接调用 `bindService()` 绑定 `OsmAnd` 在 `AndroidManifest.xml` 中公开导出的 `net.osmand.aidl.OsmandAidlServiceV2`（或 V1 `OsmandAidlService`）。
  2. 因上述服务未配置 `android:permission` 保护，任何同设备第三方应用均可无交互完成服务绑定。
  3. 恶意应用调用任意 AIDL 接口时，入口函数 `getApi()` 会调用 `OsmandAidlApi.isAppEnabled(pack)` 校验调用方包名；当首次遇到未知调用包名（`connectedApp == null`）时，该函数自动创建 `new ConnectedApp(app, pack, true)` 并将 `enabled=true` 持久化写入 `SharedPreferences` 的 `API_CONNECTED_APPS_JSON`，使攻击者无需用户确认即获得全部 97 个 AIDL 方法的调用权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：零交互连续窃取实时高精度 GPS 与全量历史轨迹

* **行为序列与强迫交互**：
  1. 恶意应用调用 `registerForUpdates(1000, callback)` 注册最小 1 秒间隔的周期性回调，并在每次回调中轮询 `getAppInfo()`，直接获取 `OsmAnd` 依托自身 `ACCESS_FINE_LOCATION` 权限采集的设备实时 GPS 坐标（`lastKnownLocation`）、当前地图视口位置（`mapLocation`）、导航目的地（`destinationLocation`）及剩余距离/时间/到达时间（`leftDistance`、`leftTime`、`arrivalTime`）。
  2. 系统定位隐私指示器将定位调用归因于合法导航应用 `OsmAnd`，使受害者在无弹窗、无异常归因的情况下被持续实时定位追踪。
  3. 恶意应用还可调用 `getImportedGpxV2()` 枚举全部导入 GPX 轨迹文件名（常含日期与地名）及起止时间、总距离、最小/平均/最大速度、海拔剖面和航点数，并可调用 `registerLogcatListener()` 借助 `Runtime.exec("logcat", filterLevel, "--pid=" + myPid(), "-T", "10000")` 实时流式读取 `OsmAnd` 最近 10,000 行历史及实时进程日志（含原始经纬度、搜索词、导航事件与地图下载记录）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：利用路径穿越在目标沙箱内任意写/删文件

* **行为序列与强迫交互**：
  1. 恶意应用调用 `OsmandAidlServiceV2.copyFile(CopyFileParams params)`（底层经 `copyFileV2()` 转入 `copyFileImpl()`），在 `destinationDir` 或 `fileName` 参数中传入未经规范化校验的路径分隔符与上级目录跳转序列（V1 `copyFile()` 仅校验 `.sqlitedb` 后缀，同样未拦截 `..`）。
  2. `app.getAppPath()` 将路径直接拼接至 `externalStorageDirectory` 下，使目标文件逃逸至 `OsmAnd` 沙箱根目录或上级可控目录（如 `/sdcard/Android/data/net.osmand.plus/` 下的地图数据、GPX 轨迹、收藏夹，或在内部存储模式下波及 `SharedPreferences`）。
  3. 随后的 `finishFileCopy()` 会先检查目标路径是否存在并执行 `destFile.delete()` 删除既有文件，再调用 `file.renameTo(destFile)` 写入或覆写文件；即便重命名失败，目标文件也已被预先删除，造成任意文件写入或破坏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未受权限保护的导出组件声明**（`AndroidManifest.xml`）：与声明了 `android:permission="${applicationId}.SERVICE_PERMISSION"` 的 `DownloadService` 不同，`OsmandAidlServiceV2` 与 V1 `OsmandAidlService` 均以 `android:exported="true"` 导出且未设置任何访问权限：

```xml
<service
    android:name="net.osmand.aidl.OsmandAidlServiceV2"
    android:exported="true">
    <intent-filter>
        <action android:name="net.osmand.aidl.OsmandAidlServiceV2" />
        <category android:name="android.intent.category.DEFAULT" />
    </intent-filter>
</service>
```

* **自动放行首次未知调用方的授权逻辑缺陷**（`OsmandAidlApi.java`#L1956-L1968）：`getApi()` 依赖 `isAppEnabled()` 鉴权，但对未记录的调用包名默认以 `enabled=true` 注册并写入 `API_CONNECTED_APPS_JSON`：

```java
public boolean isAppEnabled(@NonNull String pack) {
    ConnectedApp connectedApp = connectedApps.get(pack);
    if (connectedApp == null) {
        connectedApp = new ConnectedApp(app, pack, true); // ← enabled=true
        connectedApps.put(pack, connectedApp);
        saveConnectedApps();
    }
    return connectedApp.isEnabled(); // ← 首次未知调用方恒返回 true
}
```

* **路径穿越写入与先删后写 Sink 点**（`OsmandAidlApi.java`#L2572-L2625）：`copyFileV2()` 仅检查 `isEmpty(fileName)`、`null` 与分片长度限制（`> 256KB`），未过滤 `..` 或路径分隔符；`copyFileImpl()` 直接拼接 `destinationDir` 与 `fileName`，`getAppPath()` 缺乏规范化边界校验，且 `finishFileCopy()` 先执行 `destFile.delete()` 再执行 `file.renameTo(destFile)`：

```java
// OsmandAidlApi.java
File destFile = app.getAppPath(new File(destinationDir, fileName).getPath());

public File getAppPath(@Nullable String path) {
    String child = path != null ? path : "";
    return new File(externalStorageDirectory, child); // 无规范化路径边界校验
}

// finishFileCopy()
if (destFile.exists() && !destFile.delete()) {
    res = false;
}
if (res && !file.renameTo(destFile)) {
    file.delete();
    res = false;
}
```

* **敏感数据暴露接口**（`OsmandAidlApi.java`#L1831-L1855）：`getAppInfo()` 直接从 `app.getLocationProvider().getLastKnownLocation()` 读取设备真实 GPS 坐标并连同 `mapLocation`、`destinationLocation` 一并返回；同源授权绕过还涵盖 `getImportedGpxV2()` 与执行 `logcat` 的 `registerLogcatListener()`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2026-109 — CVE-2026-65995 (Local Apps Can Steal Location Data and Write Files Through OsmAnd)](https://securitylab.github.com/advisories/GHSL-2026-109_osmand)
