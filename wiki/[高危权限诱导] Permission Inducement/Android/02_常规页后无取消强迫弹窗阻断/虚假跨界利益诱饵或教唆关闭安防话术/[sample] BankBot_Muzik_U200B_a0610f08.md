# [sample] BankBot 仿冒音乐应用「M​ü​z​i​k」零宽字符隐身、极简权限与 GIF 禁返回引导案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、逐字符 `U+200B` 零宽空格隐身、极简权限规避、物理返回键屏蔽、GIF 动画教学与远端钓鱼 WebView 注入
* **活跃时间与地区**：2026 年（归档于 `MalwareBazaar_2022_2026` 样本池） · 土耳其（全程采用土耳其语诱导文案，远端注入 URL 携带 `&tr=` 区域参数） · 未加壳标准单 DEX APK，整体体积 `5,053,600` 字节（`classes.dex` 体积 `9,727,324` 字节，包内 Manifest 仅声明 7 项权限）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：桌面名 `M​ü​z​i​k`（`M\u200bü\u200bz\u200bi\u200bk`），引导文案中亦自称 `"Tözir"` 下载功能；备用 `activity-alias` `.Youtube`（默认禁用）伪装为 `P​l​a​y S​t​o​r​e`（图标 `mipmap/launcr`） / 包名 `com.quadrigeminate.hydrocatalysis`
  * **伪装无障碍服务名 / 服务类**：`M​ü​z​i​k`（复用含零宽空格的 `@string/app_name`） / `com.quadrigeminate.hydrocatalysis.panomphaic`（配置资源 `res/xml/preferences.xml`，`typeAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`isAccessibilityTool="false"`，全局通配监听，未配置 `android:description`）
  * **恶意家族**：`BankBot`
  * **远端操作图示与钓鱼面板**：引导页远端 GIF 图示 `https://s11.gifyu.com/images/SW9m9.gif`；获权后 `unjewelled` 组件加载 `http://<prefs.min>/rx/f.php?f=<str>&p=<ky>&tr=`
  * **声明高危权限（Manifest 实测声明 7 项权限，敏感高危权限压缩至极简 2 项组合）**：`BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`POST_NOTIFICATIONS` 等（完全舍弃短信、通话、悬浮窗权限声明）
  * **样本 SHA-256**：`a0610f08c783ff5486a66022fedf483e1ac81dfe48935680b5d9d29b309338c5`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_a0610f08c783ff54.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒「M​ü​z​i​k」冷启动入口与通知权限前置试探

* **行为序列与强迫交互**：
  1. 样本以每字母间插入不可见零宽空格 `U+200B` 的 `"M​ü​z​i​k"` 作为桌面名称诱导用户安装，并通过 `activity-alias` `.Google` 路由至入口 `com.quadrigeminate.hydrocatalysis.hypochondriasis`。
  2. `hypochondriasis.onCreate` 加载布局 `R.layout.partycolored`；`onResume` 检查 `SharedPreferences` 字段 `app/accs` 是否已包含 `"true"`——若已获权则弹出提示并立即 `finish()`；若尚未获权，在 Android 13+ 环境下先调用 `oratoric()` 申请 `POST_NOTIFICATIONS` 权限（`requestCode=112`），无论用户允许或拒绝，在 `onRequestPermissionsResult` 回调中（若拒绝则先弹土耳其语 Toast 威慑并可退出重来）均会经 `Readstown()` 推进至无障碍引导页面。
* **真实诱骗原话 / 界面文案**：

> **【权限拒绝威慑 Toast（`hypochondriasis.onRequestPermissionsResult` / `onResume` 解密后原文）】**
> * 拒权退场提示：`"Gerekli izni vermeden uygulamayı kullanamazsınız."`（“未授予必要权限，你无法使用本应用。”）
> * 异常降级占位提示：`"Tözfeln daha sonra deneyiniz."`（“请稍后再试。”）

#### 阶段 2：禁返回键的原生 GIF 教学引导页（`directorial`）

* **行为序列与强迫交互**：
  1. `Readstown()` 检测到未获无障碍权限后，拉起原生诱导页面 `com.quadrigeminate.hydrocatalysis.directorial`（布局 `R.layout.synonymes`）。
  2. `directorial.onResume` 通过 `touzling.homoeoplasy(pleuralgic.n(...))` 解密写入提示文字：页面中部 `ImageView`（`R.id.Phytomonas`）使用 Glide 加载远端操作演示 GIF（`https://s11.gifyu.com/images/SW9m9.gif`），底部红字声称需授予权限才能激活音乐下载功能，并仅设唯一红色按钮卡片（`R.id.numerators`）`"İzin Ver"`（允许），没有任何“跳过”或“取消”按钮。
  3. 更具胁迫性的是，`directorial` 重写了 `onKeyDown(keyCode, event)`，当捕获到 `keyCode == 4`（系统物理返回键）时直接 `return true` 吞掉事件，使受害者无法通过返回键退出该引导页。
* **真实诱骗原话 / 界面文案**：

> **【`directorial` 原生诱导页实采与解密文案（`directorial.onResume`）】**
> * 静态解码密文版本：`"Tözir indirme işleminin aktif olabilmesi için yukarıda gösterilen izni veriniz."`（“为使 Tözir 下载功能生效，请授予上方所示的权限。”）
> * 真机实采界面显示：`"Müzik indirme işleminin aktif olabilmesi için yukarıda gösterilen izni veriniz."`（“为使音乐下载功能生效，请授予上方所示的权限。”）
> * 单一正向按钮：`"İzin Ver"`（“允许”）

![阶段 2 实景（本机实拍）：SHA-256 前缀 a0610f08c783 样本真机实采 directorial 诱导页，展示无取消入口的单按钮引导结构、底部红字说明与 İzin Ver 红色按钮](../../../../assets/samples/android/a0610f08c783_raw_frame.png)

#### 阶段 3：预定位跳转系统无障碍页、Toast 同步催权与拒权锁死回环

* **行为序列与强迫交互**：
  1. 点击 `"İzin Ver"` 触发 `directorial$1.onClick`：先调用 `resolveActivity` 探测三星无障碍组件 `com.samsung.accessibility.installed_service`，若失败则回退标准 `android.settings.ACCESSIBILITY_SETTINGS`，并在 Intent 中写入 `:settings:show_fragment_args`（指向 `包名/com.quadrigeminate.hydrocatalysis.panomphaic`），使系统设置页自动高亮并定位到 `"Müzik"` 条目。
  2. 跳转瞬间在屏幕中央弹出 Toast 提醒为音乐下载授予无障碍权限，随后 `directorial.finish()`，并在系统通知栏保留 `"Müzik indirebilmek için erişebilirlik iznini veriniz."` 横幅持续施压。
  3. 进入系统无障碍列表与 `"Müzik"` 服务详情页后，可见 `"Use Müzik"` 与 `"Müzik shortcut (Off)"`，描述栏同样因缺失 `android:description` 而显示 `"No description provided."`。
  4. 点击启用后系统弹出高风险警告框 `"Allow Müzik to have full control of your device?"`（说明其可查看并控制屏幕、查看并执行操作）；真机 UTG 实测（`4` 节点 / `6` 边）显示，用户点击 `Deny` 拒绝授权并返回后，应用立刻在 2 秒及 10.5 秒后仍**困回同一 `directorial` 诱导页**（`TRAPPED_ON_LURE_SCREEN`），且下次冷启动因 `accs != "true"` 仍直接重回该诱导页，无任何正常功能降级路径。
* **真实诱骗原话 / 界面文案**：

> **【跳转瞬间 Toast、通知横幅与系统警告框实采文案（`directorial$1.onClick` / 真机实采）】**
> * 解密 Toast 原文：`"Tözir indirme işleminin aktif olabilmesi için erişebilirlik iznini veriniz. (Müzik)"`（“为使 Tözir 下载功能生效，请授予无障碍权限。(Müzik)”）
> * 真机顶部通知横幅：`"Müzik indirebilmek için erişebilirlik iznini veriniz."`（“为能够下载音乐，请授予无障碍权限。”）
> * 系统高风险权限警告框：`"Allow Müzik to have full control of your device? / Full control is appropriate for apps that help you with accessibility needs, but not for most apps. / View and control screen / View and perform actions"`（“允许 Müzik 完全控制您的设备吗？完全控制权限适用于帮助您满足无障碍需求的应用，但不适用于大多数应用。查看和控制屏幕 / 查看和执行操作”）

![阶段 3 实景（本机实拍）：SHA-256 前缀 a0610f08c783 样本 8 帧真机 UTG 流转图，完整记录 directorial 诱导页、系统无障碍列表高亮定位 Müzik（Off）与顶部持续催权横幅、零说明服务详情页、完全控制设备系统警告框（Deny），以及拒权返回后继续困死于原诱导页的闭环](../../../../assets/samples/android/a0610f08c783_utg_storyboard.png)

#### 阶段 4：获权后前台驻留与远端银行钓鱼 WebView 凭据收割

* **行为序列与强迫交互**：
  1. 一旦受害者在系统设置中授予 `"Müzik"` 无障碍权限，`SharedPreferences` 中 `app/accs` 即被置为 `"true"`。
  2. 此后 `hypochondriasis.onResume` 直接 `finish()` 隐藏启动页，`triennially` 前台服务与 `fiscality` 等定时任务开始常驻运行；随后 `unjewelled.onStart` 拉起内置 `WebView`（开启 JavaScript）加载远端银行钓鱼或覆盖页面 `http://<prefs.min>/rx/f.php?f=<str>&p=<ky>&tr=`，配合 `panomphaic` 服务的全局窗口读取与模拟手势能力完成凭据窃取与自动化转账劫持。
* **真实诱骗原话 / 界面文案**：原文未披露远端 `rx/f.php` 服务端动态下发页面的具体文案。

---

### 真实样本静态逆向与代码对抗特征

* **极简权限压缩与零宽字符对抗**：
  * 与传统银行木马动辄声明数十项权限不同，该样本静态 `AndroidManifest.xml` 仅声明 7 项权限，并将敏感权限刻意压缩至 `QUERY_ALL_PACKAGES` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 两项（完全不声明 `READ_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`），藉此规避基于高危权限画像的静态检测。
  * 在 `app_name`（`M​ü​z​i​k`）与备用别名标签 `appname`（`P​l​a​y S​t​o​r​e`）中逐字符注入 `U+200B` 零宽空格，绕过明文关键字匹配规则。
* **多 `activity-alias` 与加密字符串机制**：
  * Manifest 配置双别名切换架构：`.Google`（默认启用，指向 `hypochondriasis`）与 `.Youtube`（默认禁用，标签 `Play Store`，图标 `mipmap/launcr`，指向 `mohel`）。
  * DEX 未加壳（单一 `classes.dex` 共 `9,727,324` 字节），所有引导文案均采用本地 Blowfish/ECB（硬编码密钥 `aa87e0aa39`）叠加双层 Base64 编码，运行期经 `pleuralgic.n` 与 `touzling.homoeoplasy` 动态解码填充。
* **关键代码锚点**：
  * `hypochondriasis#onResume` / `#oratoric` / `#Readstown`：控制冷启动鉴权与通知权限试探；
  * `directorial#onResume` / `#onKeyDown` / `$1#onClick`：渲染 GIF 与文案、拦截 `keyCode == 4` 返回键、注入 `:settings:show_fragment_args` 预定位系统无障碍列表项；
  * `res/xml/preferences.xml`：配置无障碍服务 `panomphaic` 具备 `typeAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`，且刻意省去 `android:description` 属性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar_2022_2026` 样本池在野实样静态逆向与真机 UTG 实采分析；关联主线事件：`[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md`）
* **真实下载样本**：
  * 样本归属：`MalwareBazaar_2022_2026` 样本池
  * 样本 SHA-256：`a0610f08c783ff5486a66022fedf483e1ac81dfe48935680b5d9d29b309338c5`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_a0610f08c783ff54.apk`
