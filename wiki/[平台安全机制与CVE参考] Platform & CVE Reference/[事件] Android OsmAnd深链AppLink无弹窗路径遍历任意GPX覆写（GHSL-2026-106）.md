# [事件] Android OsmAnd深链AppLink无弹窗路径遍历任意GPX覆写（GHSL-2026-106）

* **攻击类型**：跨边界深链利用与路径遍历（Android 12+ 已验证 `BROWSABLE` App Link 静默直达 + 查询参数 `name` 路径遍历触发远程任意 URL 下载与作用域外部存储目录任意 `.gpx` 文件写入，对应 CWE-22）
* **活跃时间与地区**：2026-04-14 由 GitHub Security Lab 研究员 `@Kwstubbs`（Kevin Stubbings）报告；2026-06-28 维护者确认修复；2026-10-01 公开披露（CVE-2026-65996） · 全球受影响 Android 端侧设备
* **涉事软件与样本**：受影响应用 `OsmAnd`（Tested Version `OsmAnd_5.3.2`，提交 `3043c92b27b24a0b2c848bc7041cf5f69ede4ed6`；关联包名 `net.osmand` 与 `net.osmand.plus`）；关联深链端点 `https://osmand.net/open-gpx?url=<URL>&name=<NAME>`；漏洞编号 `GHSL-2026-106` / `CVE-2026-65996`；无已挂载本地样本

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页或本地应用投递恶意 App Link 深链

* **行为序列与强迫交互**：
  1. 攻击者在网页中放置指向 `https://osmand.net/open-gpx?url=...&name=...` 的超链接（声明有 `android.intent.category.BROWSABLE` 过滤器），或由同设备恶意应用直接构造携带 `Intent.ACTION_VIEW` 的隐式/显式 Intent。
  2. 在查询参数中，攻击者将 `url` 指向外部受控或内网目标地址，并在 `name` 参数中嵌入上级目录遍历序列（如跨出默认 `tracks/import/` 目录并指向 `favorites/`、`routing/`、`rendering/` 或 `tracks/` 目录下的 `.gpx` 目标文件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用 Android 12+ 已验证 App Link 静默跳过应用选择器

* **行为序列与强迫交互**：
  1. 对于 Google Play 签名版本，`osmand.net` 站点的 `assetlinks.json` 同时列出了 `net.osmand` 与 `net.osmand.plus`，并通过 Android App Link 自动域名校验。
  2. 在 Android 12 及以上系统版本中，受害者在浏览器中点击该链接后，系统直接跳过“使用哪个应用打开”的二次选择确认弹窗，将深链静默分发给 `OsmAnd` 的 `MapActivity`；若由本地同设备应用直接调用 `startActivity(intent)`，则无需任何浏览器点击交互即可直接唤醒处理流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跳过路径净化执行远程文件下载与跨目录写入

* **行为序列与强迫交互**：
  1. `MapActivity` 将接收到的深链交由 `IntentHelper.parseOpenGpxIntent()` 解析处理。
  2. 解析逻辑仅在 `name` 参数为空时才调用 `Algorithms.getFileWithoutDirs(url)` 剥离目录分隔符；当攻击者主动提供非空 `name` 参数时，代码直接跳过目录剥离校验，仅检查并补全 `.gpx` 扩展名。
  3. 随后 `AndroidNetworkUtils.downloadFileAsync()` 以设备当前网络上下文发起对 `url` 的异步下载请求，并将响应内容直接写入 `app.getAppPath(IndexConstants.GPX_IMPORT_DIR + fileName)`（即 `new File(externalStorageDirectory, "tracks/import/" + name)`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：作用域外部存储子目录投毒与全新安装场景覆盖影响

* **行为序列与强迫交互**：
  1. 由于 `OsmAnd` 将收藏地点、行程标记及轨迹均以 `.gpx` 格式存放在作用域外部存储（`/sdcard/Android/data/net.osmand/files/` 或 `net.osmand.plus` 数据目录）下，攻击者可将恶意 `.gpx` 内容写入 `favorites/`、`tracks/`、`routing/` 或 `rendering/` 等敏感子目录。
  2. 实际利用中受内部架构部分制约：对既有收藏夹（`favorites/*.gpx`），`FavouritesHelper.loadFavorites()` 启动时会优先加载内部备份 `favourites_bak.gpx` 并保留既有坐标，但仍可通过写入新分组文件（如新增自定义收藏分组 `.gpx`）向“My Places”注入新的伪造收藏点；在尚无内部备份的全新安装环境下，外部 `.gpx` 文件更会成为唯一数据源。对地图标记 `itinerary.gpx` 则受初始化 `syncAllGroups()` 竞态限制，而写入 `tracks/` 的轨迹文件会在轨迹列表中出现并待用户选中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **深链参数缺失净化与拼接 Sink 点**（`IntentHelper.parseOpenGpxIntent()`）：仅在 `Algorithms.isEmpty(name)` 分支中执行 `Algorithms.getFileWithoutDirs(url)`，非空 `name` 直接拼接至 `IndexConstants.GPX_IMPORT_DIR`（`tracks/import/`）并交由 `AndroidNetworkUtils.downloadFileAsync()` 下载落地：

```java
String name = data.getQueryParameter("name");
if (Algorithms.isEmpty(name)) {
    name = Algorithms.getFileWithoutDirs(url); // 仅在缺省回退分支清理目录分隔符
}
if (!name.endsWith(IndexConstants.GPX_FILE_EXT)) {
    name += IndexConstants.GPX_FILE_EXT;
}
String fileName = name;
AndroidNetworkUtils.downloadFileAsync(
    url,
    app.getAppPath(IndexConstants.GPX_IMPORT_DIR + fileName),
    ...
);
```

* **可浏览 App Link 与自动验证边界**：`AndroidManifest.xml` 声明 `android.intent.category.BROWSABLE` 并绑定 `https://osmand.net/open-gpx` 路径，配合官方 `assetlinks.json` 关联 `net.osmand` 与 `net.osmand.plus`，形成 Android 12+ 单次点击（或本地 `Intent.ACTION_VIEW` 无交互）直接入参路径。
* **正常 GPX/SQLite 导入对照流程**（来自 OsmAnd 官方 Setup 文档）：正常用户导入 `.gpx` 文件需经文件管理器/云盘选择 `OsmAnd` 打开，或手工放置于 `osmand/tracks/(optional_sub-folder)/your_file.gpx`；默认数据存储路径为 `Android/data/net.osmand.plus`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2026-106 — CVE-2026-65996 (Malicious Deep Links Enable Arbitrary File Writes in OsmAnd)](https://securitylab.github.com/advisories/GHSL-2026-106_OsmAnd)
  * [Setup | OsmAnd](https://osmand.net/docs/user/troubleshooting/setup)
  * [https://osmand.net/open-gpx?url=...&name=](https://osmand.net/open-gpx?url=...&name=)
  * [https://osmand.net/open-gpx?url=http://attacker/payload&name=../../favorites/favorites-personal.gpx](https://osmand.net/open-gpx?url=http://attacker/payload&name=../../favorites/favorites-personal.gpx)
