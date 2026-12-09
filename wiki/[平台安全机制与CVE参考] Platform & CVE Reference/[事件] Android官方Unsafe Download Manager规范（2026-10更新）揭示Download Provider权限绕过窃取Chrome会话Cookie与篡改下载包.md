# [事件] Android官方Unsafe Download Manager规范（2026-10更新）揭示Download Provider权限绕过窃取Chrome会话Cookie与篡改下载包

* **攻击类型**：Android 系统下载服务（`DownloadManager` / `Download Provider`）权限边界绕过、SQL 注入信息泄露、请求头会话凭据窃取与下载文件在线篡改（OWASP `MASVS-NETWORK: Network Communication`）
* **活跃时间与地区**：2018 年披露并修补三项核心历史 CVE（`CVE-2018-9468`、`CVE-2018-9493`），Android Developers 官方安全规范于 2026 年 10 月更新（追踪记录时间：`2026-10`） · 全球范围（影响 API Level 9 起使用系统 `DownloadManager` 服务的 Android 应用及终端环境）
* **涉事软件与样本**：涉事系统服务与组件 `DownloadManager`（API Level 9 引入）、`Download Provider`；受波及调用方应用示例包括 Android Browser、Google Chrome 及依赖 `DownloadManager` 执行后台下载与更新的应用；关联 CVE 编号：`CVE-2018-9468`（Download Provider 权限绕过）、`CVE-2018-9493`（Download Provider SQL 注入）；涉事权限与 API：`android.permission.INTERNET`、`android.permission.WRITE_EXTERNAL_STORAGE`（API Level 29 以下必需；API Level 29 及以上限定写入应用自有目录或顶层 `Downloads` 目录）、`Uri.parse()`；官方推荐替代组件：`Cronet` HTTP 客户端、`WorkManager`、`ForegroundServices`。本案无关联本地恶意样本与哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：低权限驻留与系统下载服务暴露面探测

* **行为序列与强迫交互**：
  1. 恶意应用无需申请任何高危权限（零权限），或仅声明基础网络访问权限 `android.permission.INTERNET`，即可在目标 Android 终端静默落地并持续运行在后台，避免在安装或运行时触发显眼的高危权限授权弹窗。
  2. 后台进程持续探测系统 `DownloadManager` 服务及其底层内容提供器 `Download Provider` 的状态与接口暴露面，监控 Android Browser、Google Chrome 等浏览器及其他合法应用发起的长时 HTTP 下载任务。
  3. 当宿主机运行在 API Level 29 以下版本时，调用 `DownloadManager` 必须申请 `android.permission.WRITE_EXTERNAL_STORAGE` 危险权限，给予应用对外部存储的宽泛写入权限；此外，`DownloadManager` 依赖 `Uri.parse()` 解析下载目标地址，而出于性能考量，`Uri` 类对不可信输入几乎不做校验，为后续输入操纵与下载劫持留下暴露面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：利用 Download Provider 权限绕过与 SQL 注入遍历全量下载记录

* **行为序列与强迫交互**：
  1. **Download Provider 权限绕过（`CVE-2018-9468`）**：在未获得任何授权权限的情况下，恶意应用可直接从 `Download Provider` 检索全部下载条目，获取包含文件名（file names）、描述（descriptions）、标题（titles）、本地路径（paths）和源 URL 在内的敏感元数据，同时获得对所有已下载文件的完整读/写（READ/WRITE）权限。
  2. **Download Provider SQL 注入（`CVE-2018-9493`）**：零权限恶意应用可通过 SQL 注入漏洞读取 `Download Provider` 中的全部条目；仅持有有限权限（例如 `android.permission.INTERNET`）的应用亦可通过另一 URI 读取整个数据库内容，获取文件名、描述、标题、路径和 URL，并视其所持权限进一步访问已下载文件实体。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：窃取浏览器下载请求头会话凭据与在线篡改下载文件

* **行为序列与强迫交互**：
  1. **Download Provider 请求头信息泄露**：仅获授 `android.permission.INTERNET` 权限的恶意应用可查询读取 `Download Provider` 请求头表（request headers table）中的全部记录，提取由 Android Browser、Google Chrome 等应用发起下载时附带的会话 Cookie（session cookies）或认证请求头（authentication headers）。
  2. **后台实时窃密与在线篡改（on-the-fly modification）**：借助对全部已下载文件的读/写能力及外部存储写入权限，恶意应用在后台监控所有下载进程，将刚落盘的敏感文件内容远程外泄，或在合法请求方应用读取之前实时篡改已下载文件（包括应用更新包等）。
  3. **URI 解析欺骗投递恶意文件**：若恶意方操纵传入 `Uri.parse()` 的未校验参数，还可诱导目标应用或用户下载有害文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨平台会话冒充接管、植入恶意应用与核心应用拒绝服务

* **行为序列与强迫交互**：
  1. **跨平台身份冒充与账号接管**：攻击者利用从 Chrome 或 Android Browser 下载请求头中截获的会话 Cookie 与认证头，在对应 Web 平台上直接冒充受害者身份执行未授权操作。
  2. **恶意软件植入与核心应用拒绝服务（DoS）**：通过静默篡改外部存储中的下载文件与安装包，攻击者可诱发受害端安装潜在恶意应用，或致使核心应用无法正常下载更新、触发崩溃及持续性拒绝服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers 官方安全风险规范指出，应彻底弃用 `DownloadManager` 来处理敏感下载任务，改用 `Cronet` 等 HTTP 客户端直接管理下载，并配合 `WorkManager` 与 `ForegroundServices` 处理后台调度与断网重试。以下为官方给出的 `Cronet` 安全下载实现参考代码（Kotlin 与 Java）：

* **Kotlin 实现（`Cronet` 异步下载）**：
```kotlin
override suspend fun downloadImage(url: String): ImageDownloaderResult {
    val startNanoTime = System.nanoTime()
    return suspendCoroutine { cont ->
        val request = engine.newUrlRequestBuilder(
            url,
            object : ReadToMemoryCronetCallback() {
                override fun onSucceeded(
                    request: UrlRequest,
                    info: UrlResponseInfo,
                    bodyBytes: ByteArray
                ) {
                    cont.resume(
                        ImageDownloaderResult(
                            successful = true,
                            blob = bodyBytes,
                            latency = Duration.ofNanos(System.nanoTime() - startNanoTime),
                            wasCached = info.wasCached(),
                            downloaderRef = this@CronetImageDownloader
                        )
                    )
                }

                override fun onFailed(
                    request: UrlRequest,
                    info: UrlResponseInfo,
                    error: CronetException
                ) {
                    Log.w(LOGGER_TAG, "Cronet download failed!", error)
                    cont.resume(
                        ImageDownloaderResult(
                            successful = false,
                            blob = ByteArray(0),
                            latency = Duration.ZERO,
                            wasCached = info.wasCached(),
                            downloaderRef = this@CronetImageDownloader
                        )
                    )
                }
            },
            executor
        )
        request.build().start()
    }
}
```

* **Java 实现（`Cronet` 异步下载）**：
```java
@Override
public CompletableFuture<ImageDownloaderResult> downloadImage(String url) {
    long startNanoTime = System.nanoTime();
    return CompletableFuture.supplyAsync(() -> {
        UrlRequest.Builder requestBuilder = engine.newUrlRequestBuilder(
            url,
            new ReadToMemoryCronetCallback() {
                @Override
                public void onSucceeded(
                    UrlRequest request,
                    UrlResponseInfo info,
                    byte[] bodyBytes
                ) {
                    return ImageDownloaderResult.builder()
                        .successful(true)
                        .blob(bodyBytes)
                        .latency(Duration.ofNanos(System.nanoTime() - startNanoTime))
                        .wasCached(info.wasCached())
                        .downloaderRef(CronetImageDownloader.this)
                        .build();
                }

                @Override
                public void onFailed(
                    UrlRequest request,
                    UrlResponseInfo info,
                    CronetException error
                ) {
                    Log.w(LOGGER_TAG, "Cronet download failed!", error);
                    return ImageDownloaderResult.builder()
                        .successful(false)
                        .blob(new byte[0])
                        .latency(Duration.ZERO)
                        .wasCached(info.wasCached())
                        .downloaderRef(CronetImageDownloader.this)
                        .build();
                }
            },
            executor
        );
        UrlRequest urlRequest = requestBuilder.build();
        urlRequest.start();
        return urlRequest.getResult();
    });
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unsafe Download Manager | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-download-manager)
