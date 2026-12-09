# [APT] KoSpy 朝鲜APT37伪装文件管理与安全工具上架Play商店Android间谍软件

* **攻击类型**：APT 定向移动间谍软件 / 官方应用商店白壳上架与延迟云控激活 × 假系统安全弹窗强迫索权 × 动态插件窃密
* **活跃时间与地区**：2022 年 3 月起首次出现，2024 年 3 月仍持续获取新样本，2025 年 3 月 12 日由 Lookout Threat Lab 公开披露（本地实样于 2025 年 3 月 14 日入库 MalwareBazaar）；主要针对**韩语及英语用户**（以韩国目标为主，归因中等置信度指向朝鲜国家级黑客组织 **APT37 / ScarCruft**，其 C2 基础设施在韩国 IP `27.255.79[.]225` 与 **APT43 / Kimsuky** 存在重合）；`File Manager` 在 Google Play 下架前缓存页面显示下载量已逾 **10 次**，全家族共观察到 **5 款**伪装应用、**5 个** Firebase 项目及 **5 个**二阶段 C2 服务器（IOC 披露 14 枚 SHA-1 哈希，本地已落盘 2 枚完整 APK 实样）。
* **涉事软件与样本**：
  * **恶意家族与归因组织**：`KoSpy`（Android 间谍软件），归因于朝鲜 **APT37（ScarCruft）**，与同为朝鲜背景的 **APT43（Kimsuky / Thallium）** 共用基础设施（如 `27.255.79[.]225` 关联 `Konni` 域名 `naverfiles[.]com`、`mailcorp[.]center` 及 APT43 域名 `nidlogon[.]com`）。
  * **伪装应用名与已知包名**：
    * `File Manager`（`com.file.exploer`，曾上架 Google Play；开发者账号：`Android Utility Developer`，联系邮箱：`mlyqwl@gmail[.]com`，隐私政策：`https://goldensnakeblog.blogspot[.]com/2023/02/privacy-policy.html`，配套推广 YouTube 频道：`@filemanager-android`）
    * `Software Update Utility` / `소프트웨어 업데이트 도구`（`com.tool.updater`）
    * `카카오 보안`（Kakao Security，`com.kakao.update`）
    * `휴대폰 관리자`（Phone Manager）
    * `스마트 관리자`（Smart Manager）
  * **分发渠道**：Google Play 商店（涉事应用后均已下架）及第三方应用商店 APKPure。
  * **云控 Firebase 项目与 Google App ID**：Lookout 披露 5 个项目（`mydb-a1554`、`project-27ef0`、`project-75f80`、`smart-743cf`、`version-25b53`，已由 Google 停用）；本地实样另有独立 `google_app_id`：`1:552019718209:android:fa3a6cbbce8998ea1596c0`（`com.tool.updater`）与 `1:279310321202:android:746eb2eafb4eb03e985e2b`（`com.kakao.update`）。
  * **二阶段 C2 域名与关联 IP**：`joinupvts[.]org`、`resolveissue[.]org`、`crowdon[.]info`、`st0746[.]net`（解析至韩国 IP `27.255.79[.]225`）。
  * **高危权限与动态能力**：`MANAGE_EXTERNAL_STORAGE`、全量短信权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`）、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`USE_FULL_SCREEN_INTENT`、`DUMP`、`RECEIVE_BOOT_COMPLETED`；运行时调用 `MediaProjection`（`createScreenCaptureIntent`、`createVirtualDisplay`）录屏截屏、`InMemoryDexClassLoader` / `DexClassLoader` / `PackageInstaller$Session` 内存动态加载插件，并可滥用无障碍服务记录按键。
  * **样本哈希**：
    * **本地已下载完整 APK 实样（SHA-256）**：
      * `75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071`（`com.tool.updater` / `Software Update Utility`）
      * `3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21`（`com.kakao.update` / `카카오 보안`）
    * **Lookout 报告披露样本（SHA-1，14 枚）**：`911d9f05e1c57a745cb0c669f3e1b67ac4a08601`、`cd62a9ab320b4f6be49be11c9b1d2d5519cc4860`、`2d1537e92878a3a14b5b3f55b32c91b099513ae0`、`f08f036a0c79a53f6b0c9ad84fb6eac1ac79c168`、`df39ab90c89aa77a92295721688b18e7f1fdb38d`、`ea6d12e4a465a7a44cbad12659ade8a4999d64d1`、`1cc97e490b5f8a582b6b03bdba58cb5f1a389e78`、`1a167b65be75fd0651bbda072c856628973a3c1e`、`985fd1f74eb617b1fea17095f9e991dcaceec170`、`744e5181e76c68b8b23a19b939942de9e1db1daa`、`062a869caac496d0182decfadc57a23057caa4ab`、`b84604cad2f3a80fb50415aa069cce7af381e249`、`3278324744e14ddf4f4312d375f82b31026f51b5`、`5639fa1fa389ed32f8a8d1ebada8bbbe03ac5171`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店与第三方市场多渠道投毒上架（接触与引流）

* **行为序列与强迫交互**：
  1. **构建“低嫌疑实用工具”矩阵上架 Google Play 与 APKPure**：攻击者注册如 `Android Utility Developer`（联系邮箱 `mlyqwl@gmail[.]com`）等开发者账号，将 KoSpy 伪装为 `File Manager`（`com.file.exploer`）、`Software Update Utility`（`com.tool.updater`）、`휴대폰 관리자`（Phone Manager）、`스마트 관리자`（Smart Manager）及仿冒韩国国民通讯安全组件的 `카카오 보안`（Kakao Security，`com.kakao.update`），分别投放到 Google Play 商店与第三方市场 APKPure。
  2. **配套博客隐私页与 YouTube 推广视频增强可信度**：为配合 `File Manager` 在 Play 商店过审与引流，攻击者在 Blogspot 架设隐私政策页面（`https://goldensnakeblog.blogspot[.]com/2023/02/privacy-policy.html`），并开设专用 YouTube 频道 `@filemanager-android` 上传推广短视频（含 YouTube Shorts）并嵌入商店详情页，吸引目标下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露商店详情页逐字宣传长文，应用以实用工具及韩国本土安全组件名称（`File Manager`、`Software Update Utility` / `소프트웨어 업데이트 도구`、`휴대폰 관리자`、`스마트 관리자`、`카카오 보안`）吸引安装。

#### 阶段 2：真功能“白壳”掩护、时间门控与反沙箱休眠（诱导进入与潜伏）

* **行为序列与强迫交互**：
  1. **真假混合前端打消用户卸载体念**：对于 `Software Update Utility`、`File Manager`、`Phone Manager`、`Smart Manager` 等实用工具类伪装体，应用启动后会提供真实可用的基础界面并直接跳转系统设置内部页面：例如 `Software Update Utility`（`75d9353c...`）会展示设备已装应用与系统应用列表，点击 `CHECK UPDATE` 可直接打开 Android 系统设置中的软件更新页；`File Manager` 提供含存储占比环图、文件管理与内存清理在内的基础工具功能。其本地一阶段 APK（`75d9353c...`）静态清单仅申请 `REQUEST_INSTALL_PACKAGES`、`READ_EXTERNAL_STORAGE`、`RECEIVE_BOOT_COMPLETED` 等 10 项常规权限，不含无障碍或短信权限，从而顺利规避商店静态审核与用户戒心。
  2. **反模拟器校验与硬编码激活日期延迟引爆**：应用在后台先从 Firebase Firestore 拉取一段加密初始配置，解密得到总开关（`on` / `off`）及二阶段 C2 地址；随后核查当前是否运行于模拟器环境，并校验系统当前日期是否已超过硬编码的激活日期（Activation Date），确保潜伏期内不提前暴露恶意行为。
* **真实诱骗原话 / 界面文案**：

> **【`Software Update Utility`（`com.tool.updater`）`resources.arsc` 实测提取韩/英双语掩护文案】**
> * 应用名称：`Software Update Utility` / `소프트웨어 업데이트 도구`
> * 界面标签与按钮：`Check Update` / `업데이트 체크`、`Update Available` / `업데이트 가능`、`Update Not Available` / `업데이트 완료`、`Install Apps` / `설치된 앱`、`System Apps` / `시스템 앱`、`Installed Version` / `현재버전`、`Last Updated` / `갱신날짜`
> * 工具主页功能卡片（报告实景图）：`OS Update Check`、`Phone Status`、`Display`、`Security`、`Internal Shared Storage`；文件管理壳按钮：`Manage File`、`Clean Up`、`Phone Booster`、`Battery Saver`、`CPU Cooler`

![阶段 2 实景（本机实拍截图）：本地实测样本 Software Update Utility（com.tool.updater，SHA-256 前缀 75d9353c8fd8）运行界面，展示 INSTALL APPS / SYSTEM APPS 标签页及 CHECK UPDATE 按钮](../../../../assets/samples/android/75d9353c8fd8_emu_step1.png)

#### 阶段 3：伪造 Google Play 安全权限阻塞窗强迫授权（端内强迫交互与权限授权）

* **行为序列与强迫交互**：
  1. **无功能假安全壳冷启动直弹阻塞窗**：与上述具备基础功能的工具壳不同，`카카오 보안`（Kakao Security，`com.kakao.update`，`3ca78cec...`）不提供任何实质业务功能，冷启动即停留在顶部印有 **Google Play** 图标与字样的伪造权限说明阻塞页，以“安全使用必须授权，拒绝将导致功能失效”为由要求用户点击 `ALLOW`。
  2. **借“云端查杀/防钓鱼短信”话术诱导批准高危系统权限**：伪造页面将后台驻留、全盘文件访问、设备与 SMS 短信权限全部包装为反恶意软件与反钓鱼短信（Smishing）扫描所需；用户点击 `ALLOW` 后，系统随即弹出后台常驻授权弹窗 `"Let app always run in background?"`（对应清单 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`），紧接着连续索取全盘文件管理（`MANAGE_EXTERNAL_STORAGE`）、全量短信读写发送（`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`/`WRITE_SMS`）以及通过 `createScreenCaptureIntent` 拉起的屏幕录制授权。
  3. **云端按设备语言动态下发韩/英双语提示**：对于两阶段变体，KoSpy 可通过 C2 `conf` 响应下发针对韩语或英语设备环境定制的交互提示文本（若系统语言为韩语则展示韩文，其余语言展示英文），并配合动态加载的组件诱导用户完成授权。
* **真实诱骗原话 / 界面文案**：

> **【`카카오 보안`（`com.kakao.update`）假冒 Google Play 权限阻塞页原话（实测截图与报告原图）】**
> * 顶部威胁提示：`"For safe use, please allow access to your device. Denying permission may cause it to no longer function as intended."`（“为了安全使用，请允许访问您的设备。拒绝权限可能会导致应用无法按预期正常运行。”）
> * `Background Activity`：`"Scan apps and files on the Cloud server in real-time to promptly respond to any new malware."`（“在云服务器实时扫描应用和文件，以及时响应任何新型恶意软件。”）
> * `Storage` / `SD card`：`"This scans malware and unnecessary files."`（“用于扫描恶意软件及冗余文件。”）/ `"Malware detected in an SD card are deleted."`（“SD 卡中检测到的恶意软件将被删除。”）
> * `Phone`：`"Manage apps efficiently by checking size of app data."`（“通过检查应用数据大小以高效管理应用。”）
> * `SMS`：`"This analyzes received text messages and detects Smishing messages among them."`（“用于分析收到的短信并检测其中的短信钓鱼（Smishing）消息。”）
> * 系统叠加弹窗（实测截图 `3ca78cecb854`）：`"Let app always run in background? Allowing 카카오 보안 to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（“允许应用始终在后台运行？允许 카카오 보안 始终在后台运行可能会缩短电池续航。您稍后可在‘设置 > 应用和通知’中更改。”）

![阶段 3 实景（报告原图）：KoSpy 三类伪装界面对比（左：Software Update Utility；中：File Manager；右：伪造 Google Play 权限提示页面的 Kakao Security）](../../../../assets/report_screenshots/p1_perm/www-lookout-com-fcc10f2910_175019fd.png)

![阶段 3 实景（本机实拍截图）：本地实测样本 카카오 보안（com.kakao.update，SHA-256 前缀 3ca78cecb854）冷启动假 Google Play 权限阻塞页](../../../../assets/samples/android/3ca78cecb854_emu_step1.png)

![阶段 3 实景（本机实拍截图）：本地实测样本 카카오 보안（com.kakao.update，SHA-256 前缀 3ca78cecb854）在假权限页之上拉起的系统后台常驻授权弹窗](../../../../assets/samples/android/3ca78cecb854_emu_step2.png)

#### 阶段 4：两阶段内存加载远程插件与全维度 AES 加密窃密（窃密、盗刷与收割）

* **行为序列与强迫交互**：
  1. **向二阶段 C2 发送加密设备画像报文**：通过时间门控与反模拟器检测后，KoSpy 向从 Firebase Firestore 解密获取的二阶段 C2（如 `joinupvts[.]org/index.php`）发送 HTTP POST JSON 请求，载荷字段名明文而字段值经加密与 Base64 编码，包含基于硬件指纹与 Android ID 生成的唯一受害者编号 `vtr`、请求类型 `type`（`conf` 或 `code`）以及包含包名、应用版本、设备语言、硬件详情与已获权限列表的 `pref`。
  2. **动态下发加密插件并按需反射执行**：`conf` 接口下发 C2 心跳频率、韩/英双语提示消息、插件下载地址与待反射加载的类名；`code` 接口下发加密压缩的二进制插件，由端侧通过 `InMemoryDexClassLoader`、`DexClassLoader` 或 `PackageInstaller$Session` 内存动态加载运行。
  3. **9 类核心隐私与屏幕/按键监控收割**：借助内建能力与动态插件，KoSpy 系统性窃取：**① 短信内容**、**② 通话记录**、**③ 设备精确位置**、**④ 本地存储文件与文件夹**、**⑤ 麦克风录音与前后摄像头拍照**、**⑥ 运行期间截屏或实时录屏**（本地实测 `com.kakao.update` 含 `MediaProjection` + `createVirtualDisplay`）、**⑦ 滥用无障碍服务记录键盘按键输入**、**⑧ Wi-Fi 网络详情**、**⑨ 已安装应用列表**；所有采集结果经硬编码 AES 密钥加密后回传至 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（Lookout 报告指出二阶段 `conf` JSON 支持下发韩语与英语用户提示文案，但分析时相关 C2 已不返回有效负载）。

![阶段 4 实景（报告原图）：KoSpy 向二阶段 C2 域名 joinupvts.org/index.php 发送的 HTTP POST conf 请求报文，携带 Base64 编码加密字段 vtr、type 与 pref](../../../../assets/report_screenshots/p1_perm/www-lookout-com-fcc10f2910_4f946c6a.png)

---

### 真实样本静态逆向与代码对抗特征

* **两阶段分离与双策略分支（本地实测 APK 对比）**：
  * **商店白壳延迟加载型（`com.tool.updater` · `75d9353c...`，`minSdk=26` / `targetSdk=31`）**：单 DEX 体积 2,830,464 字节（800 条目、无原生 `.so` 文件、未加壳）；静态清单仅声明 10 项权限（含 `REQUEST_INSTALL_PACKAGES`、`USE_FULL_SCREEN_INTENT`、`RECEIVE_BOOT_COMPLETED`、`READ_EXTERNAL_STORAGE`、`ACCESS_NETWORK_STATE`），完全剥离短信/无障碍等高危权限声明；DEX 内部预设 `InMemoryDexClassLoader`、`DexClassLoader`、`PackageInstaller$Session` 与 `findAccessibilityNodeInfosByText` 调用链，依赖 Firebase 云控开关（`1:552019718209:android:fa3a6cbbce8998ea1596c0`）在运行期远程补齐载荷。
  * **假权限强迫阻断型（`com.kakao.update` · `3ca78cec...`，`minSdk=26` / `targetSdk=32`）**：单 DEX 体积 1.99 MB（未加壳）；静态清单直接声明 `MANAGE_EXTERNAL_STORAGE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DUMP` 等高风险权限；DEX 实测调用 `createScreenCaptureIntent`（`MediaProjection`）、`createVirtualDisplay`、`AccessibilityNodeInfo`、`PackageInstaller$Session` 与 `InMemoryDexClassLoader`（静态层未声明 `BIND_ACCESSIBILITY_SERVICE`），绑定独立 Firebase 项目（`1:279310321202:android:746eb2eafb4eb03e985e2b`）实现分行动隔离管控。
* **Firebase 云控与 C2 通信协议特征**：
  * 一阶段通过 Firestore 存储加密的布尔开关（`on/off`）与动态 C2 地址，确保 C2 域名被封堵后可随时热切换。
  * 二阶段 C2 请求报文结构（`POST /index.php HTTP/1.1`，`Content-Type: application/json`，`User-Agent: Dalvik/2.1.0`）：
    ```json
    {
      "vtr": "<加密并Base64编码的硬件指纹+Android ID>",
      "type": "<Base64编码的 conf 或 code>",
      "pref": "<加密并Base64编码的包名/版本/语言/硬件/已授权权限集合>"
    }
    ```
  * 回传窃密数据使用硬编码 AES 密钥加密传输。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Discovers North Korean APT37 Mobile Spyware (KoSpy) - Lookout](https://www.lookout.com/threat-intelligence/article/lookout-discovers-new-spyware-by-north-korean-apt37)
* **真实下载样本**：
  * `com.tool.updater` (`Software Update Utility`)：`75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071`（[MalwareBazaar](https://bazaar.abuse.ch/sample/75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071/) · 本地归档路径：`corpus/samples/unpacked/75d9353c8fd8f0f8/75d9353c8fd8f0f88769bca71cf2eaaafee35f1f713ca28bd99c66546f056071.apk`）
  * `com.kakao.update` (`카카오 보안`)：`3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21`（[MalwareBazaar](https://bazaar.abuse.ch/sample/3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21/) · 本地归档路径：`corpus/samples/unpacked/3ca78cecb854ac65/3ca78cecb854ac65760f875c726a062c3dbfd9570adbaed473125c5c61c2ab21.apk`）
