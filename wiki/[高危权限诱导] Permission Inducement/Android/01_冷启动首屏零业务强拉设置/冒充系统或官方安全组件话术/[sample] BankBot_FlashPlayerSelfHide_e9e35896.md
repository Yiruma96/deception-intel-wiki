# [sample] BankBot 仿冒 Adobe Flash Player 冷启动隐藏图标并 700ms 循环强拉无障碍与电池白名单案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、桌面图标自隐藏、居中 Toast 跨窗指引、拒权定时死循环重拉、设备管理器与电池优化白名单串行索取
* **活跃时间与地区**：2019 年（归档于 `MalRadar_2014_2021` 样本池） · 面向全球多语种用户（包内硬编码 90+ 种语言字符串表，运行期真机实采呈现英文界面） · 未加壳标准单 DEX APK，体积 `205,254` 字节（`classes.dex` 体积 `270,372` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：桌面显示名 `Flash Player`（仿冒 Adobe Flash Player） / 随机小写包名 `abywinv.yoamhjbrsdsxshkt.zxenmspvja`
  * **伪装无障碍服务名 / 服务类**：`Flash Player Service` / `abywinv.yoamhjbrsdsxshkt.zxenmspvja.qsxsqjtwrwa`（配置资源 `res/xml/aeswfjjxlsp.xml`，`canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，全局通配监听，未提供服务用途说明）
  * **恶意家族**：`BankBot`
  * **远端外壳 URL**：默认配置项 `https://comicwalker.at`（由 `WebView` 加载作为正常功能外壳掩护）
  * **声明高危权限（Manifest 实测声明 23 项权限）**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`PACKAGE_USAGE_STATS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO`（并调用 `MediaProjection` 与设备管理器激活组件 `qejyiyqn.a.b`）
  * **样本 SHA-256**：`e9e35896811349f867c961118a409ff750918955daf76b37989b0aa89da8598f`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_e9e35896811349f8.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Adobe Flash Player 冷启动自禁用桌面图标与远端网页外壳掩护

* **行为序列与强迫交互**：
  1. 样本以 `"Flash Player"` 为桌面应用名诱导用户安装。用户首次点击桌面图标启动入口 `abywinv.yoamhjbrsdsxshkt.zxenmspvja.hngqkhpa.ljplrclkeauc` 后，`onCreate` 加载布局 `2130968578` 并立即调用 `setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, 1)` 将自身 `LAUNCHER` 组件禁用，使桌面图标在冷启动瞬间消失，阻断用户二次从桌面定位卸载或重新打开。
  2. 同时，`ljplrclkeauc.onCreate` 调用 `startAlarm`（默认周期 `Interval=10000ms`）并启动后台服务 `twui`；在满足条件（`b.n` 为真且 `SDK_INT >= 19`）时创建 `WebView` 加载远端配置 URL（默认 `https://comicwalker.at`）作为“正常功能外壳”，随后直接 `finish()` 退出前台入口。
  3. 此外，样本还注册 `BOOT_COMPLETED`、`USER_PRESENT`、`SCREEN_ON` 广播及锁屏前台通知分支，以 `"Update The Driver System.."` 与 `"Update Google Play Service"` 等假更新文案保持后台驻留与诱骗唤醒。
* **真实诱骗原话 / 界面文案**：

> **【后台前台通知与锁屏假更新诱骗文案（`twui.onHandleIntent` 硬编码）】**
> * 通知标题：`"Info"`（“信息”）
> * 通知正文：`"Update The Driver System.."`（“正在更新驱动系统..”）
> * 锁屏分支假更新提示：`"Google"` / `"Update Google Play Service"`（“Google / 更新 Google Play 服务”）

#### 阶段 2：零说明页冷启动直跳系统无障碍列表与居中 Toast 跨窗指引

* **行为序列与强迫交互**：
  1. 后台线程 `bwcjkmlxieed.onHandleIntent` 与 `twui.onHandleIntent` 持续调用 `b.g(context)`（通过 `AccessibilityManager.getEnabledAccessibilityServiceList(-1)` 比对包名与服务类名）检测无障碍服务是否开启。
  2. 只要检测到未开启，程序不展示任何自建应用内说明弹窗或跳过选项，直接以 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TASK` 拉起中转组件 `cicvqlwecww`，其 `onCreate` 立即执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 将用户强制推入系统无障碍服务列表页。
  3. 跳转同步启动服务 `tshclqdvpvg.onStartCommand`，利用 `setGravity(16, 0, 0)` 在屏幕正中央弹出不可交互的居中 Toast，拼接多语言字符串表 `a.i`（英文 `"Enable access for"`）与硬编码服务名 `"Flash Player Service"`，催促用户在无障碍列表开启对应开关。
  4. 系统无障碍列表中的 `"Flash Player Service"` 项图标伪装为红底白字 `"f"`（Adobe Flash 经典标识），点击进入服务详情页后仅显示 `"Use Flash Player Service"` 与 `"Flash Player Service shortcut (Hold volume keys)"`，描述栏明确为空（`"No description provided."`）。
* **真实诱骗原话 / 界面文案**：

> **【跨窗居中 Toast 指引与硬编码多语言词表（`tshclqdvpvg.onStartCommand` / `a#h-#k`）】**
> * 居中 Toast 原文：`"Enable access for 'Flash Player Service'"`（“为 ‘Flash Player Service’ 启用访问权限”）
> * 硬编码英文指令词表：`a#h` = `"activate"`（“激活”）、`a#i` = `"Enable access for"`（“为……启用访问权限”）、`a#j` = `"Allow"`（“允许”）、`a#k` = `"Yes"`（“是”）
>
> **【系统无障碍列表与详情页显示文案（真机实采）】**
> * 服务名：`"Flash Player Service"`（“Flash Player 服务”）
> * 服务说明：`"No description provided."`（未提供任何描述）

![阶段 2 实景（本机实拍）：真机系统无障碍设置页实采画面，DOWNLOADED APPS 列表下出现冒名项 Flash Player Service（Off）及红底白字 f 图标](../../../../assets/samples/android/e9e358968113_raw_frame.png)

#### 阶段 3：拒权后 700ms–1s 死循环重拉与设备管理器、电池优化白名单叠加索取

* **行为序列与强迫交互**：
  1. 当用户点开 `"Flash Player Service"` 开关尝试授权时，系统弹出高风险权限警告对话框 `"Allow Flash Player Service to have full control of your device?"`，明确提示该服务可读取屏幕全部内容、覆盖显示并代替用户执行操作（`Allow` / `Deny`）。
  2. 在真机 UTG 实测中，用户于警告弹窗点击 `Deny` 拒绝后，样本并未崩溃退出，而是于 2 秒内转向弹出电池优化白名单请求对话框 `"Let app always run in background?"`（`Allowing Flash Player to always run in the background may reduce battery life.`），并同步在页面上方叠加居中 Toast `"Enable access for 'Flash Player Service'"` 持续施压催权；拒绝 10.5 秒后仍停驻于该弹窗保持静默等待（`GRACEFUL_STAY_OR_DEGRADE`）。
  3. 在完整后台控制逻辑中，只要 `b.g()` 返回 `false`，`bwcjkmlxieed.onHandleIntent`（`sleep(700ms)`）与 `twui.onHandleIntent`（`sleep(1000ms)`）会持续循环检测，在跳转后 `sleep(500ms)` 仍未见授权即带着 `NEW_TASK | CLEAR_TASK` 反复重拉 `cicvqlwecww` 跳回 `ACCESSIBILITY_SETTINGS`，计数器 `e` 达到 `25` 后归零重置、无任何终止条件，并在同一循环内同步拉起设备管理器激活组件（`qejyiyqn.a.b`）与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 页面，全程无取消或跳过出口。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍与电池白名单交互弹窗实采文案（真机实采）】**
> * 无障碍高风险确认框：`"Allow Flash Player Service to have full control of your device? / Full control is appropriate for apps that help you with accessibility needs, but not for most apps. / View and control screen / View and perform actions"`（“允许 Flash Player Service 完全控制您的设备吗？完全控制权限适用于帮助您满足无障碍需求的应用，但不适用于大多数应用。查看和控制屏幕 / 查看和执行操作”）
> * 电池优化白名单弹窗：`"Let app always run in background? / Allowing Flash Player to always run in the background may reduce battery life."`（“允许应用始终在后台运行吗？允许 Flash Player 始终在后台运行可能会缩短电池续航时间。”）
> * 叠加居中 Toast：`"Enable access for 'Flash Player Service'"`（“为 ‘Flash Player Service’ 启用访问权限”）

![阶段 3 实景（本机实拍）：SHA-256 前缀 e9e358968113 真机 UTG 全流程实采流转图，完整记录无障碍列表项 Flash Player Service、无说明详情页（No description provided.）、完全控制设备系统警告框（Deny），以及拒权后弹出后台常驻白名单弹窗（Let app always run in background?）并叠加居中 Toast 提示](../../../../assets/samples/android/e9e358968113_utg_storyboard.png)

#### 阶段 4：无障碍连通停跳与短信、通话及屏幕窃密收割

* **行为序列与强迫交互**：
  1. 一旦用户在系统中开启 `"Flash Player Service"`，`qsxsqjtwrwa.onServiceConnected` 被触发，`b.g()` 返回 `true` 后，后台循环停止反复拉起设置页。
  2. 服务随即基于 `canRetrieveWindowContent="true"`、全局通配监听范围及多达 23 项声明权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW` 及 `MediaProjection` 录屏原语）进入后台事件监听与防撤权/银行凭据窃密阶段。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增应用内具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳标准 DEX 与明文组件**：样本为未加壳标准 APK（体积 `205,254` 字节，含单一明文 `classes.dex` 共 `270,372` 字节，无商用加壳特征），`AndroidManifest.xml` 声明 23 项权限，明文命中 `AccessibilityService`、`AccessibilityNodeInfo`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 等关键 API。
* **随机化命名与空标签隐藏**：
  * 包名与所有组件类名均使用无意义随机小写字符串（如入口 `abywinv.yoamhjbrsdsxshkt.zxenmspvja.hngqkhpa.ljplrclkeauc`、中转页 `cicvqlwecww`、后台服务 `bwcjkmlxieed` / `twui` / `tshclqdvpvg`、无障碍服务 `qsxsqjtwrwa`）。
  * 大量 `Activity` 在 `AndroidManifest.xml` 中显式声明 `android:label=""`（空标签），以在最近任务列表和切换弹窗中隐藏自身名称；`LAUNCHER` 组件在首次启动 `onCreate` 即通过 `setComponentEnabledSetting(..., 2, 1)` 自禁用。
* **核心诱导与循环锚点**：
  * `ljplrclkeauc.onCreate`：自禁用桌面图标、注册 `10000ms` `AlarmManager` 定时保活、启动 `twui` 及远端 `WebView`（`https://comicwalker.at`）。
  * `bwcjkmlxieed.onHandleIntent`（`700ms` 轮询）与 `twui.onHandleIntent`（`1000ms` 轮询）：调用 `b#g` 判断服务是否开启，未开启即以 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TASK` 拉起 `cicvqlwecww.onCreate` 跳转 `android.settings.ACCESSIBILITY_SETTINGS`，计数器 `e` 至 `25` 归零无限循环。
  * `tshclqdvpvg.onStartCommand`：`setGravity(16, 0, 0)` 弹出居中 Toast；多语种词表硬编码于 `a#h`、`a#i`、`a#j`、`a#k`、`a#l`、`a#m` 数组（非 XML 资源），覆盖 90 余种语言。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalRadar_2014_2021` 样本池在野实样静态逆向与真机 UTG 实采分析；关联主线事件：`[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md`）
* **真实下载样本**：
  * 样本归属：`MalRadar_2014_2021` 样本池
  * 样本 SHA-256：`e9e35896811349f867c961118a409ff750918955daf76b37989b0aa89da8598f`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_e9e35896811349f8.apk`
