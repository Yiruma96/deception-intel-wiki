# [sample] SpyNote 首字节注入 DEL(0x7F) 控制符与高仿无障碍顶栏样本（129ee4f3）

* **攻击类型**：高危权限诱导 · ASCII 控制字符致盲名称、高仿无障碍设置页与拒权死循环重弹（SpyNote 远控木马）
* **活跃时间与地区**：2026 · 含英文、中文、土耳其语及阿拉伯语按钮分支在野捕获（MalwareBazaar 样本池，具体感染量与波及区域未披露）
* **涉事软件与样本**：伪装桌面名与无障碍服务名 `\u007fnered`（ASCII `DEL 0x7F` 控制字符 + `nered`，真机渲染为 `▯nered`）· 包名 `com.duke.centers` · 恶意家族 **SpyNote** · 无障碍服务类名 `com.duke.vhasj...2.lrnkv...3.AccessService`（`android:description` 为 `"..."`，`settingsActivity` 指向混淆类 `udlulikg...17`）· 声明权限 `32` 项（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`）· SHA-256 `129ee4f3dd5ecd07a3f815616300a2adcd6702239c1ae3e31a3d61cf7913c4cb`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_129ee4f3dd5ecd07.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：控制字符伪装、冷启动自启动索权弹窗与悬浮窗探测

* **行为序列与强迫交互**：
  1. 样本在 `res/values/strings.xml` 的 `@string/trademarks59` 首字节注入不可打印控制字符 `ASCII DEL (0x7F)`，使应用桌面名与无障碍服务名变为 `"\u007fnered"`，在系统列表中渲染出乱码占位符 `▯nered`。
  2. 冷启动透明主题 `MainActivity` 先执行 `Anti_emu()`/`isEmu_DIV_ID_lator()` 模拟器检测，随后注册后台 `Job`、按系统语言设置安装通知文案，并在满足 `NeedAutoStart` 条件时弹出仅提供单一确认按钮（`OK` / 「好的」 / `Tamam` / `موافق`）的原生 `AlertDialog`，无拒绝或跳过选项，点击即跳转系统自启动设置，同时经 `Settings.canDrawOverlays` 探测悬浮窗权限。
* **真实诱骗原话 / 界面文案**：

> **【冷启动自启动与后台权限弹窗原文】**
> * `"this App request Auto Start/Run in Background Permission to work properly"`（本应用需要自启动/后台运行权限才能正常工作；按钮仅 `OK` / 「好的」 / `Tamam` / `موافق`）

#### 阶段 2：后台双路工作线程强拉高仿「Accessibility Service」页

* **行为序列与强迫交互**：
  1. 后台 `BackgroundWorker.onHandleIntent` 与常驻服务 `tiioyslylawbjfcuduydnfhcaxjywhxvgxwusxnoltefbuxqqj38` 内的 `_srv_worker_con_#doInBackground` 在检测无障碍未开启时，以 `FLAG_ACTIVITY_NEW_TASK` 反复将 `isrjhroorjshhuhvaoyxhzihjosgyxaalfopwxsqtcaxyhmbzs20`（`android:label=" "`、`excludeFromRecents=true`、`Theme.Translucent.NoTitleBar`）压栈弹出至前台。
  2. 非 MIUI 设备加载高仿系统设置布局 `activity_req_access.xml`：顶部绘制深灰标题栏（`#ff263238`）、伪返回箭头 `@drawable/treelins` 与 `"Accessibility Service"` 标题，中部展示橙红人脸图标、乱码控制符名称 `▯nered`、手势图标与右上角伪开关 `@drawable/toggle`，深蓝横幅（`#ff002751`）以“解锁高级功能”诱导用户按三步开启，底部设置单一 `"Enable"` 按钮（无取消或稍后入口）。
  3. 在 MIUI 机型上切换加载 `miui_access_act.xml`，以预置分步截图 `@drawable/en_access` 作为全屏背景，底部仅放置 `"Next"` / 「下一个」 / `"التالي"` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍引导页与 MIUI 分支按钮原文】**
> * `"Accessibility Service"`（无障碍服务）
> * `"\u007fnered"`（真机渲染为 `▯nered`）
> * `"To unlock premium feature,  Follow these steps 1. Click on Enable Button 2. Go to Installed services / Apps 3. Enable Highlighted App"`（要解锁高级功能，请按以下步骤：1. 点击「启用」按钮 2. 前往「已安装的服务 / 应用」 3. 开启高亮显示的那个应用）
> * `"Enable"`（启用）
> * `"Next"` / 「下一个」 / `"التالي"`（下一步）

![阶段 2 实景（本机实拍）：SpyNote 控制字符样本（129ee4f3dd5e）高仿无障碍引导页高清单帧，展示“Accessibility Service”顶栏、伪开关、橙红人脸图标、“▯nered”控制符名称、“To unlock premium feature...”横幅与“Enable”按钮](../../../../assets/samples/android/129ee4f3dd5e_raw_frame.png)

#### 阶段 3：三级深链跳转、乱码授权框致盲与拒权死循环重弹

* **行为序列与强迫交互**：
  1. 点击 `Enable` 或 `Next` 触发 `isrjhroorjshhuhvaoyxhzihjosgyxaalfopwxsqtcaxyhmbzs20$2.onClick`，依次按三星专用无障碍页 `com.samsung.accessibility...installed_service` → `android.settings.ACCESSIBILITY_SETTINGS`（携带 `EXTRA_COMPONENT_NAME` 直指 `AccessService`）→ `:settings:fragment_args_key` / `:settings:show_fragment_args` 深链三级降级跳转，跳转后立即调用 `finish()` 销毁自身防止回退。
  2. 在系统无障碍 `DOWNLOADED APPS` 列表、`Use ▯nered` 详情页以及 `"Allow ▯nered to have full control of your device?"` 授权确认框中，服务名首字节因 `DEL (0x7F)` 渲染为缺失字符框 `▯nered`，用途说明 `android:description` 仅为 `"..."`，显著干扰用户识别。
  3. 真机 UTG 实测记录显示，当用户在系统高危授权框点击 `Deny` 返回桌面后，后台任务在 `5.5` 秒与 `10.5` 秒内再次将同一 `"Accessibility Service"` 引导页压栈弹起，构成无次数上限的强制死循环。
* **真实诱骗原话 / 界面文案**：

> **【系统设置列表服务描述】**
> * `"..."`（仅三个省略点，完全隐瞒读取全屏与模拟点击能力）

![阶段 3 实景（本机实拍）：SpyNote 控制字符样本（129ee4f3dd5e）9 帧真机 UTG 完整测试流转，记录伪引导页点击 Enable、系统无障碍列表与详情页均显示“▯nered”与“...”、系统授权框点击 Deny 返回桌面后 5.5s 与 10.5s 再次重弹高仿引导页](../../../../assets/samples/android/129ee4f3dd5e_utg_storyboard.png)

#### 阶段 4：获权后系统详情页自动点击、厂商保活与防移除驻留

* **行为序列与强迫交互**：
  1. 一旦无障碍服务获权激活，`AccessService.onAccessibilityEvent` 持续监视 `android.settings.APPLICATION_DETAILS_SETTINGS` 与 `ACCESSIBILITY_SETTINGS` 等系统设置窗口。
  2. 服务通过无障碍节点检索与模拟点击（调用 `Perfct.goToOppoAppDetails`、`goToXiaomioAppSettingDetails`、`RequestOPPOB.openNextActivity`、`searchAndClickOppoBatteryNotYh`）自动进入应用详情及 OPPO、小米等厂商自启动/电池后台设置页面完成保活与防撤权操作，并以 `android:stopWithTask="false"`、`priority=999` 与 `BootReceiver` 实现开机自启长期驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 结构**：APK 体积 `5,205,461` 字节，含 `1` 个未加壳 `classes.dex`（`5,352,660` 字节），无商用加壳特征；`AndroidManifest.xml` 声明 `32` 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`REQUEST_INSTALL_PACKAGES`。
* **三重 UI 致盲与控制字符对抗**：`@string/trademarks59` 注入首字节非打印控制符 `0x7F`（`\u007fnered`）；`@string/Descrip` 仅填 `"..."`；引导 Activity `android:label` 设为单空格 `" "` 且 `excludeFromRecents=true`；`settingsActivity` 指向混淆类名 `udlulikgqndphqbmkgvudxfevutjfxlaynwrlvgbgzubcxwqxw17`。
* **字符串拼接还原与高仿界面资源**：使用 `stuoxctjtdaoeuivbicuhkpiflkolbbmlmpdazwmgcmmbmmdif53` 对 `android.settings.ACCESSIBILITY_SETTINGS`、`com.samsung.accessibility...installed_service` 等关键字符串作混淆拼接；高仿界面由 `activity_req_access.xml`（深灰顶栏 `#ff263238` + `@drawable/treelins` + `@drawable/toggle` + 蓝底 `#ff002751`）与 MIUI 分支 `miui_access_act.xml`（全屏截图 `@drawable/en_access`）构成。
* **核心代码与资源锚点**：
  * `com.duke.vhasjbytsejmchjytybqaiucxsovcftvkngegomeqdvgmgvqzg2.MainActivity.onCreate` / `MainActivity$7`
  * `com.duke.vhasjbytsejmchjytybqaiucxsovcftvkngegomeqdvgmgvqzg2.isrjhroorjshhuhvaoyxhzihjosgyxaalfopwxsqtcaxyhmbzs20.onCreate` / `$2#onClick`
  * `com.duke.vhasjbytsejmchjytybqaiucxsovcftvkngegomeqdvgmgvqzg2.lrnkvbkuoyhwwjjclyatabmdqjrxgnnkcjvzuleormlwhiwnjt3.BackgroundWorker.onHandleIntent` / `AccessService.onAccessibilityEvent`
  * `Perfct.goToOppoAppDetails` / `goToXiaomioAppSettingDetails` / `RequestOPPOB.openNextActivity`
  * `res/layout/activity_req_access.xml`、`res/layout/miui_access_act.xml`、`res/xml/accessdiecrip.xml`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地实采恶意样本静态逆向与真机 UTG 实测的独立样本档案，未关联外部公开网页报告。
* **真实下载样本**：
  * 来源样本池：MalwareBazaar 在野捕获样本（`2026`）
  * 完整 SHA-256：`129ee4f3dd5ecd07a3f815616300a2adcd6702239c1ae3e31a3d61cf7913c4cb`
  * 本地归档路径：
    * [SpyNote_129ee4f3dd5ecd07.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_129ee4f3dd5ecd07.apk)（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_129ee4f3dd5ecd07.apk`）
    * [SpyNote__129ee4f3dd 静态审计与 UTG 实测目录](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/SpyNote__129ee4f3dd)
