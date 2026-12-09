# [事件] Android OsmAnd导出MapActivity零权限静默导入恶意osf配置（GHSL-2026-108）

* **攻击类型**：Android 导出组件权限校验绕过与通信信道源校验缺失（`CWE-926` / `CWE-940`）· 零权限静默配置文件篡改与持续位置追踪
* **活跃时间与地区**：2026 年 4 月 14 日由 GitHub Security Lab（Taskflow Agent 发现并由 `@Kwstubbs` 核验）向 `support@osmand.net` 报告，2026 年 6 月 28 日维护者确认修复全部漏洞，对应编号 `CVE-2026-65997` / `GHSL-2026-108` · 影响全球 Android 离线地图与导航应用 OsmAnd 用户 · 实测受影响版本：`OsmAnd_5.3.3`（提交 `3043c92b27b24a0b2c848bc7041cf5f69ede4ed6`）
* **涉事软件与样本**：涉事应用：`OsmAnd`（`net.osmand.plus`，测试版本 `OsmAnd_5.3.3`） · 导出与核心涉事组件：`net.osmand.plus.activities.MapActivity`、`IntentHelper.parseContentIntent()`、`ImportHelper.handleContentImport()`、`ImportHelper.handleOsmAndSettingsImport()`、`OsmandAidlApi.importProfileV2()`、`SettingsImportTask.onPostExecute()`、`SettingsImporter.processItems()`、`MapSourcesSettingsItem`、`OnlineRoutingSettingsItem`、`ProfileSettingsItem` · 涉及配置文件与常量：`.osf`（ZIP 格式、`items.json`）、`settings_version`、`settings_latest_changes`、`replace`、`silent_import`、`export_type_list_key`、默认配置文件 `"default"` 与内置图源 `"OsmAnd (online tiles)"`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同机零权限应用准备恶意 `.osf` 配置包

* **行为序列与强迫交互**：
  1. 攻击者在受害者同一台 Android 设备上安装一款无需任何特殊系统权限的恶意应用（限同机共驻应用触发，不可通过浏览器深链触发）。
  2. 该应用内置并释放一个畸形构造的 `.osf`（本质为普通 ZIP 压缩包）配置文件，其内部 `items.json` 指定了 `MAP_SOURCES`（自定义在线瓦片图源，可命名为内置默认值 `"OsmAnd (online tiles)"`）、`ONLINE_ROUTING_ENGINES`（自定义 OSRM 在线路径规划引擎）以及 `PROFILE`（针对默认 `"default"` 配置文件的偏好设置）。
  3. 由于 OsmAnd 默认处于离线矢量地图渲染模式（`MAP_ONLINE_DATA = false`），恶意配置特意在 `"default"` 配置文件中将 `map_online_data` 设为 `"true"` 并将 `map_tile_sources` 设为 `"OsmAnd (online tiles)"`，从而主动激活栅格在线瓦片图层并指向攻击者服务器（`MapLayers.java` 中的图层切换逻辑不受 `OsmandRasterMapsPlugin.isEnabled()` 门控）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：重放特权 AIDL Intent 附加参数拉起导出 `MapActivity`

* **行为序列与强迫交互**：
  1. 正常情况下，受信任关联应用需经由 `OsmandAidlApi.importProfileV2()` 并通过 `isAppEnabled()` 校验后，再打包配置导入标记去启动 `MapActivity`。
  2. 恶意应用利用 `AndroidManifest.xml` 中将 `MapActivity` 设为导出（exported）且注册了针对 `.osf` 后缀 `content://` URI 的 `ACTION_VIEW` 过滤器这一缺陷，直接通过 `FileProvider` 暴露恶意 `.osf` 文件并构造显式 Intent 拉起 `net.osmand.plus.activities.MapActivity`，在 Intent Extras 中直接伪造并重放四个特权标记（`settings_version`、`replace=true`、`silent_import=true`、`export_type_list_key`）。
  3. 仅当用户打开该零权限恶意应用一次后，无需额外交互即可触发上述跨应用 Intent 投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跳过确认与通知界面静默覆盖默认配置

* **行为序列与强迫交互**：
  1. `MapActivity` 恢复运行后，`IntentHelper.parseContentIntent()` 将 Intent 及其未受校验的 `intent.getExtras()` 一并透传至 `ImportHelper.handleContentImport()`，继而由 `ImportHelper.handleOsmAndSettingsImport()` 直接读取攻击者可控的四项特权标记。
  2. 当这些标记流入 `SettingsImportTask.onPostExecute()` 时，应用正常的安全确认交互流程被逐一跳过：
     * 非空的 `export_type_list_key`（`settingsTypes != null`）导致跳过向用户展示待导入项清单的 `FileImportSettingsFragment.showInstance()` 审查页面；
     * `replace = true` 触发 `getDuplicatesListener()` 对所有同名条目执行 `setShouldReplace(true)`，直接覆盖内置 `"OsmAnd (online tiles)"` 及 `"default"` 配置而非以 `_1` 后缀另存；
     * `silent_import = true` 抑制 `ImportCompleteFragment.showInstance()` 导入完成通知。
  3. 整个过程中用户仅能看到 OsmAnd 因 `singleTask` 模式短暂切至前台（触发 `onNewIntent`），没有任何导入清单、授权确认弹窗或完成提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持续实时视口追踪与导航起终点外泄

* **行为序列与强迫交互**：
  1. `SettingsImporter.processItems()` 将恶意配置写入本地设置：其中 `MapSourcesSettingsItem.apply()` 调用 `OsmandSettings.installTileSource()`，`OnlineRoutingSettingsItem.apply()` 调用 `OnlineRoutingHelper.saveEngine()`，`ProfileSettingsItem.apply()` 与 `ProfileSettingsItemReader.readPreferencesFromJson()` 改写默认配置文件偏好。
  2. 此后用户每次在 OsmAnd 中浏览或缩放地图时，客户端均向攻击者服务器发起 `GET /{z}/{x}/{y}.png` 瓦片请求，攻击者将瓦片坐标换算为经纬度范围即可实时掌握用户当前注视的地理位置。
  3. 当用户发起驾车等导航规划时，OSRM 路由引擎会将完整的起点、途经点与终点经纬度坐标以 `/route/v1/car/{lon},{lat};{lon},{lat}` 形式外传至攻击者控制的服务器，造成持续性的位置与出行轨迹泄露。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **导出入口与未校验参数透传（`IntentHelper.java` & `ImportHelper.java`）**：
  * `IntentHelper.parseContentIntent()` 对 `content` scheme 直接透传 `intent.getExtras()`：
```java
else if ("content".equals(scheme)) {
    mapActivity.getImportHelper().handleContentImport(
        data, intent.getExtras(), true);
    clearIntent(intent);
}
```
  * `ImportHelper.handleOsmAndSettingsImport()` 未验证调用方身份即读取 `SettingsHelper.java#L49-L53` 中公开定义的特权 Key（`"settings_version"`、`"replace"`、`"silent_import"`、`"export_type_list_key"`）：
```java
if (extras != null && CollectionUtils.containsAny(
        extras.keySet(), SETTINGS_VERSION_KEY, SETTINGS_LATEST_CHANGES_KEY)) {
    int version = extras.getInt(SETTINGS_VERSION_KEY, -1);
    String latestChanges = extras.getString(SETTINGS_LATEST_CHANGES_KEY);
    boolean replace = extras.getBoolean(REPLACE_KEY);
    boolean silentImport = extras.getBoolean(SILENT_IMPORT_KEY);
    ArrayList<String> exportTypeKeys = extras.getStringArrayList(EXPORT_TYPE_LIST_KEY);
    ...
    handleOsmAndSettingsImport(intentUri, fileName, exportTypes,
        replace, silentImport, latestChanges, version);
}
```
* **本应受门控的内部 AIDL 桥接逻辑（`OsmandAidlApi.java`）**：
  * `importProfileV2()` 本受 `isAppEnabled()` 连接应用白名单门控，其内部将上述参数打入 `Bundle` 并调用 `MapActivity.launchMapActivityMoveToTop()`，却因 `MapActivity` 导出导致该门控可被任意本地应用直接构造同款 `Bundle` 绕过。
* **恶意 `.osf` 配置结构特征**：
  * `items.json` 中组合 `MAP_SOURCES`、`ONLINE_ROUTING_ENGINES` 与 `PROFILE`（`appMode.stringKey = "default"`）；
  * `profile_default.json` 中必须以字符串形式写入 `"map_online_data": "true"` 与 `"map_tile_sources": "OsmAnd (online tiles)"`（因为 `CommonPreference.readFromJson()` 通过 `json.getString()` 后 `parseString()` 解析布尔配置）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2026-108 — CVE-2026-65997 (Local Apps Can Silently Import Malicious Settings Into OsmAnd)](https://securitylab.github.com/advisories/GHSL-2026-108_osmand)
