# [sample] BankBot 仿冒音乐应用「Müzik」插入 U+200B 零宽空格并利用三星私有无障碍深链高亮索权案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、`U+200B` 零宽字符隐身、多 `activity-alias` 动态换皮、Blowfish/ECB 加密字符串、Android 13+ 通知权限前置阻断与三星私有无障碍深链预选高亮
* **活跃时间与地区**：2026 年（归档于 `MalwareBazaar_2022_2026` 样本池） · 土耳其（全程使用土耳其语诱骗文案，回连面板参数携带 `|tr` 区域标识） · 未加壳标准单 DEX APK，整体体积 `5,053,600` 字节（内含单一 `classes.dex` 共 `9,726,840` 字节未压缩展开大小，与同批构建器样本 `a0610f08` 逐字节等长）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：桌面名 `Müzik`（在 `ü/z/i/k` 字符间逐字插入 `U+200B` 零宽空格），备用别名伪装为 `Google`、`Youtube`、`Play Store`（`res/values/strings.xml` 中 `appname` 为含零宽空格的 `P​l​a​y S​t​o​r​e`） / 包名 `com.starryheaded.defrauds`
  * **伪装无障碍服务名 / 服务类**：`Müzik`（复用含 `U+200B` 的 `@string/app_name`） / `com.starryheaded.defrauds.outdancing`（配置资源 `res/xml/preferences.xml`，`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`isAccessibilityTool="false"`，全局通配监听，未声明 `android:description`）
  * **恶意家族**：`BankBot`
  * **远端操作图示与钓鱼面板**：引导页远端 GIF 图示 `https://s11.gifyu.com/images/SW9m9.gif`；获权后 `MOV` 组件内 `WebView` 加载远端 C2 注入页面 `rx/f.php?f=<id>&p=<device>|tr`
  * **声明高危权限（Manifest 实测声明 7 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`POST_NOTIFICATIONS` 等（刻意舍弃短信、通话、悬浮窗等传统高敏权限声明）
  * **样本 SHA-256**：`decf0f2e6d42f5da6ef5f77954115e5cbbb8d68edab7151cf34d28a6d49cb9f8`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_decf0f2e6d42f5da.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒音乐下载应用冷启动并强制索取通知权限（拒权即销毁）

* **行为序列与强迫交互**：
  1. 样本以音乐应用 `Müzik`（字符间插入 `U+200B` 零宽空格）伪装诱导下载安装，启动入口通过启用状态的 `activity-alias`（`com.starryheaded.defrauds.Google`）指向主类 `com.starryheaded.defrauds.skijoring`（布局 `R.layout.Lyubertsy`）。
  2. 冷启动进入 `skijoring.onResume` 时不展示任何业务说明，首先检测 `Build.VERSION.SDK_INT >= 33` 且 `shouldShowRequestPermissionRationale("112")` 为假时立即调用 `skijoring.Annora` 弹出系统 `POST_NOTIFICATIONS`（通知权限）请求框（`requestCode=112`），为后续持续悬挂催权横幅铺路。
  3. 若用户在通知权限弹窗中选择拒绝，`skijoring.onRequestPermissionsResult` 判定 `grantResults[0] != 0` 后立刻弹出土耳其语 Toast 警告，并直接调用 `Activity.finish()` 销毁自身退出应用，强制用户重开并授权。
* **真实诱骗原话 / 界面文案**：

> **【通知权限拒权退出 Toast（`skijoring.onRequestPermissionsResult` 解密后原文）】**
> * `"Gerekli izni vermeden uygulamayı kullanamazsınız."`（“不授予必要权限，您将无法使用本应用。”）

#### 阶段 2：启动常驻通知横幅与土耳其语 GIF 诱导说明页（`craniate`）

* **行为序列与强迫交互**：
  1. 通知权限流程通过后，`skijoring.signifiable()` 写入配置并拉起前台服务 `pegtop`，随即跳转至原生诱导说明页 `com.starryheaded.defrauds.craniate`（布局 `R.layout.partycolored`）。
  2. `craniate.onResume` 解密填入土耳其语引导文案：顶部持续悬挂 `Müzik` 通知横幅提示为音乐下载授予无障碍权限，页面中部 `ImageView` 通过 Glide 加载远端操作演示 GIF（`https://s11.gifyu.com/images/SW9m9.gif`），底部以醒目红字提示授权并仅放置单个红色按钮卡片（`CardView`）`"İzin Ver"`，页面完全不提供“跳过”、“稍后”或“取消”按钮。
* **真实诱骗原话 / 界面文案**：

> **【原生说明页与顶部常驻通知文案（`craniate.onResume` / `pegtop` 解密后原文）】**
> * 顶部通知横幅：`"Müzik indirebilmek için erişebilirlik iznini veriniz."`（“为能够下载音乐，请授予无障碍权限。”）
> * 页面底部红字说明：`"Müzik indirme işleminin aktif olabilmesi için yukarıda gösterilen izni veriniz."`（“为使音乐下载功能生效，请授予上方所示的权限。”）
> * 单一授权按钮：`"İzin Ver"`（“授予权限”）

![阶段 2 实景（本机实拍）：SHA-256 前缀 decf0f2e6d42 样本真机实采 craniate 诱导页，顶部弹出 Müzik 常驻通知横幅，底部展示红色说明文字与单一按钮 İzin Ver](../../../../assets/samples/android/decf0f2e6d42_raw_frame.png)

#### 阶段 3：调用三星私有无障碍深链预选高亮目标项与拒权困死循环

* **行为序列与强迫交互**：
  1. 用户点击 `"İzin Ver"` 后触发 `craniate$1.onClick`：当检测到无障碍尚未开启（`!pegtop.stactes()`）时，先居中弹出 Toast 再次催促开启无障碍权限，再构造跳转 Intent——优先尝试探测三星私有无障碍深链 action `com.samsung.accessibility.installed_service`，若目标设备不支持则回退标准 `Settings.ACTION_ACCESSIBILITY_SETTINGS`。
  2. 无论走三星私有深链还是标准设置页，Intent 均附带 `:settings:show_fragment_args`（指向 `com.starryheaded.defrauds/com.starryheaded.defrauds.outdancing`）与 `:settings:fragment_args_key`，使系统无障碍列表在打开瞬间**自动滚动并蓝色高亮选中** `"Müzik"` 条目；同时顶部通知横幅继续常驻压栈催促。
  3. 列表中 `"Müzik"` 服务因静态未配置 `android:description`，进入服务详情页后显示 `"Use Müzik"`、`"Müzik shortcut (Off)"` 及 `"No description provided."`，没有任何权限用途说明。
  4. 在真机 UTG 实测（共 `3` 节点 / `6` 边）中，用户拒绝授权并返回后，样本虽无后台定时器自动重拉设置页，但直接退回并**困死在原 `craniate` 诱导页**（`TRAPPED_ON_LURE_SCREEN`），无法进入任何音乐功能，再次点击按钮则继续重复触发 Toast 并拉往无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【跳转前居中 Toast 与系统设置页显示文案（`craniate$1.onClick` / 真机实采）】**
> * 居中 Toast 原文：`"Müzik indirme işleminin aktif olabilmesi için erişebilirlik iznini veriniz. (Müzik)"`（“为使音乐下载功能生效，请授予无障碍权限。(Müzik)”）
> * 无障碍服务列表与详情页：`"Müzik"` / `"Use Müzik"` / `"No description provided."`（未提供任何描述）

![阶段 3 实景（本机实拍）：SHA-256 前缀 decf0f2e6d42 样本 8 帧真机 UTG 流转图，展示 craniate 诱导页、经预选高亮蓝底显示的系统无障碍列表项 Müzik（Off）与顶部持续压栈的土耳其语通知横幅、零说明服务详情页，以及拒绝返回后持续困死在原诱导页的完整状态](../../../../assets/samples/android/decf0f2e6d42_utg_storyboard.png)

#### 阶段 4：获权瞬间 `GLOBAL_ACTION_HOME` 退回桌面、动态换皮与远端钓鱼面板加载

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `Müzik` 无障碍开关，`com.starryheaded.defrauds.outdancing.onAccessibilityEvent` 立即响应（检测到配置项 `fss` 为真）。
  2. 服务随即调用 `setComponentEnabledSetting` 禁用 `.Google` 别名并启用 `.Youtube` 别名（标签为含零宽空格的 `Play Store`、独立图标 `launc`/`launcr`、指向 `wellthoughtout`），完成桌面图标与身份动态切换，并执行 `performGlobalAction(2)`（`GLOBAL_ACTION_HOME`）将用户强行退出设置页返回桌面。
  3. 延迟 `2000ms` 后，样本依托 `canRetrieveWindowContent="true"` 与 `canPerformGestures="true"` 的全局通配无障碍权限，并通过 `MOV` 组件内 `WebView` 加载远端 C2 地址 `rx/f.php?f=<id>&p=<device>|tr`，下发仿冒银行登录或凭据窃取页面实施收割。
* **真实诱骗原话 / 界面文案**：原文未披露远端 `rx/f.php` 动态加载页面的具体文本（本阶段桌面别名切换与回桌面为静默自动化执行）。

---

### 真实样本静态逆向与代码对抗特征

* **同批次构建器孪生变体**：该样本与 `a0610f08` 体积逐字节同为 `5,053,600` 字节（未加壳单 DEX `9,726,840` 字节），采用全量随机英文词组重构包名（`com.starryheaded.defrauds`）与类名（`skijoring`、`craniate`、`outdancing`、`pegtop`、`wellthoughtout`）。
* **`U+200B` 零宽空格与极简权限伪装**：
  * `res/values/strings.xml` 在应用显示名 `Müzik` 与备用别名 `Play Store` 的字母间逐一插入不可见字符 `U+200B`，且无障碍服务 `label` 直接复用 `@string/app_name`，以此规避针对明文关键词的静态匹配。
  * Manifest 仅声明 7 项权限（关键高危组合仅 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`），剥离短信与悬浮窗等常规高危权限声明，但 `res/xml/preferences.xml` 中配置 `typeAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"` 且刻意省略 `android:description`。
* **Blowfish/ECB 双层密文字符串与三星深链锚点**：
  * 全部诱导字符串与 Intent action 均由 `unsided.z()` / `unsided.n()` 以硬编码密钥 `30aa7531ea` 进行 Blowfish/ECB 加密并叠加双层 Base64 存储。
  * 核心代码锚点：`skijoring.onResume` / `skijoring.signifiable` / `skijoring.onRequestPermissionsResult`（通知权拦截）、`craniate.onResume` / `craniate$1.onClick`（三星私有深链 `com.samsung.accessibility.installed_service` 与 `:settings:fragment_args_key` 高亮定位）、`outdancing.onAccessibilityEvent`（动态别名切换与 `GLOBAL_ACTION_HOME` 退场）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar_2022_2026` 样本池在野实样静态逆向与真机 UTG 实采分析；关联主线事件：`[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md`）
* **真实下载样本**：
  * 样本归属：`MalwareBazaar_2022_2026` 样本池
  * 样本 SHA-256：`decf0f2e6d42f5da6ef5f77954115e5cbbb8d68edab7151cf34d28a6d49cb9f8`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_decf0f2e6d42f5da.apk`
