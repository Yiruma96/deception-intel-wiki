# [sample] SpyNote 假冒 Blockchain 1 秒轮询与高仿无障碍设置页样本（118f0bba）

* **攻击类型**：高危权限诱导 · 假冒加密应用、1 秒高频轮询全屏通知与高仿系统无障碍设置页（SpyNote 远控木马）
* **活跃时间与地区**：2026 · 含英文、中文、阿拉伯语及土耳其语多语言文案在野捕获（MalwareBazaar 样本池，具体感染量与波及区域未披露）
* **涉事软件与样本**：伪装品牌与桌面名 `Blockchain`（文案由 Binance 批量替换，另有标为 `Play Store` 的 `CameraActvity` 与 `CraxsBrowser`）· 包名 `com.corporate.finished` · 恶意家族 **SpyNote** · 无障碍服务名 `Blockchain`（类名 `com.corporate.vhasj...2.lrnkv...3.AccessService`，`android:description` 为 `"..."`，`settingsActivity` 指向无效包 `com.eagle...`）· 声明权限 `32` 项（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`）· SHA-256 `118f0bba26f3fd4f1c535ba9117ec80eda9945e6a7fe8af7511178ac60a77170`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_118f0bba26f3fd4f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Blockchain 品牌伪装与冷启动探测

* **行为序列与强迫交互**：
  1. 样本将应用与无障碍服务名称均伪装为加密货币品牌 `Blockchain`（源码字符串系将 `Binance` 批量替换为 `Blockchain` 所得），同时把 `CameraActvity` 标注为 `Play Store`，将 `SecondActivity`、`RequestScreenCap` 与 `WakeupActivity` 设为单空格或空白标签以隐匿组件身份。
  2. 冷启动透明主题 `MainActivity` 先调用 `Anti_emu()`/`isEmu_DIV_ID_lator()` 进行模拟器检测（命中则走 `AsknoEmu()` 直接返回），正常设备则按系统语言初始化安装续期通知文案并读取配置跳转后台流程。
* **真实诱骗原话 / 界面文案**：原文未披露冷启动阶段独立弹窗话术（透明主题直接过渡至后台轮询与引导页）。

#### 阶段 2：1 秒高频轮询与「继续安装」全屏常驻通知

* **行为序列与强迫交互**：
  1. `BackgroundWorker.onHandleIntent` 开启 `while(true)` 无限循环，初始按 `utilities.speedTime = 1000ms`（1 秒）高频轮询 `isAccessibilityServiceEnabled(AccessService)`。
  2. 若未获权且满足 `NeedSuper()` 与亮屏条件，`Trys` 累计至 MIUI `25` 次或其他机型 `15` 次后，通过通知渠道 `'Access'`（通知 ID `7779`）下发 `setFullScreenIntent` + `setOngoing(true)`、`category="sys"` 的不可滑动清除通知，并直接 `startActivity` 将高仿引导页强压至前台。
* **真实诱骗原话 / 界面文案**：

> **【常驻全屏通知多语言诱骗文案】**
> * `"Continue installing"` / `"Click Here to Continue installing"`（继续安装 / 单击此处继续安装）
> * 「继续安装 / 单击此处继续安装」
> * `"مواصلة التثبيت"` / `"انقر هنا لمتابعة التثبيت"`（阿拉伯语：继续安装 / 单击此处继续安装）
> * `"kuruluma devam et"` / `"Kuruluma devam etmek için buraya tıklayın"`（土耳其语：继续安装 / 单击此处继续安装）

#### 阶段 3：高仿系统「Accessibility Service」页与伪控件欺诈

* **行为序列与强迫交互**：
  1. 引导 Activity `isrjhroorjshhuhvaoyxhzihjosgyxaalfopwxsqtcaxyhmbzs20` 采用 `Theme.Translucent.NoTitleBar`、`android:label=" "`（单空格）及 `excludeFromRecents=true` 配置，不在最近任务列表留痕。
  2. 非 MIUI 设备加载 `res/layout/activity_req_access.xml`：顶部绘制深灰标题栏 `"Accessibility Service"` 与伪返回箭头 `@drawable/treelins`（`@id/backbtn`），中间放置 `Blockchain` 图标、名称、手势引导图标与右上角伪开关 `@drawable/toggle`（`@id/switchbtn`），并用内容为 `16` 个连续空格的 `@id/asdasd` TextView 占位挤压页面空间；深蓝横幅区域写明“解锁高级功能”三步操作指引，底部放置蓝色 `"Enable"` 按钮（`@id/okbtn`）。
  3. 在 MIUI 机型上先展示专用布局 `0x7f0a001f` 配 `"Next"` / 「下一个」 / `"التالي"` 按钮，点击后二次切换到 `activity_req_access`；全页没有任何取消或跳过出口，`backbtn`、`switchbtn`、`myicon`、`okbtn` 全部绑定同一跳转监听器 `Oklistner`。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍设置页逐字原文】**
> * `"Accessibility Service"`（无障碍服务）
> * `"Blockchain"`
> * `"To unlock premium feature,  Follow these steps 1. Click on Enable Button 2. Go to Installed services / Apps 3. Enable Highlighted App "`（为解锁高级功能，请按以下步骤操作：1. 点击启用按钮 2. 进入“已安装的服务/应用” 3. 启用被高亮的应用）
> * `"Enable"`（启用）
> * `"Next"` / 「下一个」 / `"التالي"`（下一步）

![阶段 3 实景（本机实拍）：SpyNote 假 Blockchain 样本（118f0bba26f3）高仿系统无障碍引导页高清单帧，呈现“Accessibility Service”顶栏、伪开关、手势图标、“To unlock premium feature...”三步诱导横幅及“Enable”按钮](../../../../assets/samples/android/118f0bba26f3_raw_frame.png)

#### 阶段 4：三级深链跳转系统设置、省略号隐藏与拒权死循环重弹

* **行为序列与强迫交互**：
  1. 任意控件点击均触发 `isrjhroorjshhuhvaoyxhzihjosgyxaalfopwxsqtcaxyhmbzs20$2.onClick`，依次按三星专属 `com.samsung.accessibility...installed_service`（携带 `:settings:fragment_args_key`）→ 64 字符混淆拼接 `android.settings.<obf>ACCESSIBILITY_SETTINGS` → 标准 `android.settings.ACCESSIBILITY_SETTINGS`（携带 `EXTRA_COMPONENT_NAME` 直指 `AccessService`）三级降级跳转，随后重置 `Trys=0` 并 `finish()` 自身。
  2. 在真机系统无障碍设置页 `DOWNLOADED APPS` 中，`Blockchain` 详情页下方服务描述 `android:description` 仅显示为 `"..."`，且 `settingsActivity` 指向不存在的 `com.eagle.*` 包；当用户在系统 `"Allow Blockchain to have full control of your device?"` 高危警告框点击 `Deny` 返回桌面后，`BackgroundWorker` 在 5.5 秒内再次重弹同一高仿 `"Accessibility Service"` 引导页，形成无退出死循环。
* **真实诱骗原话 / 界面文案**：

> **【系统设置列表服务描述】**
> * `"..."`（无障碍服务描述仅三个省略点，完全隐藏读屏与代操作用途）

![阶段 4 实景（本机实拍）：SpyNote 样本（118f0bba26f3）9 帧完整真机 UTG 实测流转，完整记录伪引导页点击 Enable、系统无障碍列表 Blockchain（描述为 ...）、系统完全控制警告框点击 Deny 返回后，5.5s 与 10.5s 再次重弹高仿引导页的拒权死循环](../../../../assets/samples/android/118f0bba26f3_utg_storyboard.png)

#### 阶段 5：获权后防卸载与后台读屏窃密

* **行为序列与强迫交互**：
  1. 一旦用户允许无障碍授权，`AccessService.onServiceConnected` 立即调用 `startForeground` 挂载前台通知并输出多语言等待提示（`"请稍等..."` / `"Пожалуйста подождите..."` / `"Por favor aguarde..."` / `"Lütfen bekleyin..."` / `"انتظر من فضلك..."`）。
  2. 服务将监听能力设为 `flags=19`、`eventTypes=typeAllMask`、`packageNames=null`，随即启动 `ScreenScanner`、`unlockScreenListen()`、`Uninstall.start(this)` 并加载 `TargetsData` 目标应用表，开展防卸载对抗与针对目标应用的窃密操盘。
* **真实诱骗原话 / 界面文案**：

> **【获权瞬间界面等待提示】**
> * 「请稍等...」 / `"Por favor aguarde..."` / `"Lütfen bekleyin..."` / `"Пожалуйста подождите..."` / `"انتظر من فضلك..."`（请稍等……）

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 结构**：APK 体积 `4,640,213` 字节，含 `1` 个未加壳 `classes.dex`（`5,362,532` 字节），无商用加壳特征；`AndroidManifest.xml` 声明 `32` 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`REQUEST_INSTALL_PACKAGES`。
* **空白字符排版挤压与伪系统控件对抗**：引导页布局 `activity_req_access.xml` 在顶部与标题区之间插入内容为 `16` 个连续空格的 `@id/asdasd` TextView；将引导与辅助 Activity `android:label` 设为单空格 `" "` 并设 `excludeFromRecents=true`；使用 `@drawable/treelins` 假返回箭头与 `@drawable/toggle` 假开关，并将原本代表返回的 `@id/backbtn` 绑定至跳转系统设置。
* **字符串拆分混淆与残缺配置**：包名与类名全量随机化（如 `isrjhroorjshhuhvaoyxhzihjosgyxaalfopwxsqtcaxyhmbzs20`），系统设置 Intent 字符串通过固定 `64` 字符混淆串拆分拼接；`res/xml/accessdiecrip.xml` 中 `android:description` 引用 `@string/Descrip`（值 `"..."`），`settingsActivity` 指向无效包名 `com.eagle...`。
* **核心代码与资源锚点**：
  * `com.corporate.vhasjbytsejmchjytybqaiucxsovcftvkngegomeqdvgmgvqzg2.MainActivity.onCreate`
  * `com.corporate.vhasjbytsejmchjytybqaiucxsovcftvkngegomeqdvgmgvqzg2.isrjhroorjshhuhvaoyxhzihjosgyxaalfopwxsqtcaxyhmbzs20.onCreate` / `$1#onClick` / `$2#onClick`
  * `com.corporate.vhasjbytsejmchjytybqaiucxsovcftvkngegomeqdvgmgvqzg2.lrnkvbkuoyhwwjjclyatabmdqjrxgnnkcjvzuleormlwhiwnjt3.BackgroundWorker#onHandleIntent` / `AccessService#onServiceConnected`
  * `res/layout/activity_req_access.xml`、`res/xml/accessdiecrip.xml`、`res/values/strings.xml`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地实采恶意样本静态逆向与真机 UTG 实测的独立样本档案，未关联外部公开网页报告。
* **真实下载样本**：
  * 来源样本池：MalwareBazaar 在野捕获样本（`2026`）
  * 完整 SHA-256：`118f0bba26f3fd4f1c535ba9117ec80eda9945e6a7fe8af7511178ac60a77170`
  * 本地归档路径：
    * [SpyNote_118f0bba26f3fd4f.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_118f0bba26f3fd4f.apk)（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_118f0bba26f3fd4f.apk`）
    * [SpyNote__118f0bba26 静态审计与 UTG 实测目录](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/SpyNote__118f0bba26)
