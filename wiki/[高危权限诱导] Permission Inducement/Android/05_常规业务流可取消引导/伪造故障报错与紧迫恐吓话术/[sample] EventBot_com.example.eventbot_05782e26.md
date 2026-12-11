# [sample] EventBot 银行木马借 20 秒后台定时图文悬浮框、全屏假系统更新遮罩与反卸载回弹锁死无障碍权限案（Flash Update / 05782e26）

* **攻击类型**：高危权限诱导 · 无界面隐身启动 + 20 秒后台定时图文悬浮框 + 全屏假系统更新遮罩 + 无障碍防撤权/防卸载锁死
* **活跃时间与地区**：2020 年（Cybereason 首发曝光样本 / MalRadar `MR_002`，同池 124 样本；母事件主要针对 200 余家欧美金融机构用户）
* **涉事软件与样本**：桌面显示名与无障碍服务名 `Flash Update`（无障碍服务类 `com.example.eventbot.events`）；包名 `com.example.eventbot`（`targetSdk=22`）；恶意家族 `EventBot`；核心组件 `MainActivity`、`service`、`func#requestPermissions`、`activity(mode=2)`、`func#createOverlay` / `createOverlayOld`、`events#onAccessibilityEvent`；高危权限与能力：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED` 与 `MediaProjection`；SHA-256 `05782e267bd62de78a3db22b1a83ddd3c72cbef95f5a5bc9defdd42a4f5786ec`；样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/EventBot_05782e267bd62de7.apk`（原归档本地实体路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__05782e267b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：首屏基础权限收割与主界面闪退隐身假象

* **行为序列与强迫交互**：
  1. 应用以 `Flash Update` 名义启动后，首先进入旧版系统权限审核页（`ReviewPermissionsActivity`），请求允许访问 `Files and media` 与 `SMS`（发送和查看短信）。
  2. 用户点击 `Continue` 后，`MainActivity#onCreate` 立即拉起不可见后台 `service` 并瞬间调用 `finish()` 退出至系统桌面（`NexusLauncherActivity`），令受害者误以为安装或更新流程已静默结束。
* **真实诱骗原话 / 界面文案**：

> **【首屏基础权限页文案】**
> * `"Choose what to allow Flash Update to access"` / `"Files and media: access photos, media, and files on your device"` / `"SMS: send and view SMS messages"`（直译：选择允许 Flash Update 访问的内容 / 文件和媒体：访问您设备上的照片、媒体内容和文件 / 短信：发送和查看短信）

![阶段 1 实景（本机实拍）：Flash Update 首次启动弹出权限页，请求访问 Files and media 与 SMS 权限](../../../../assets/samples/android/05782e267bd6_raw_frame.png)

#### 阶段 2：桌面驻留期间每 20 秒凭空弹出不可取消图文悬浮框

* **行为序列与强迫交互**：
  1. 后台 `service` 中的 `func#requestPermissions` 按 `cfg.permissionsDelay = 20` 秒周期持续轮询无障碍状态（`isA11y() == false`）。
  2. 当受害者正常停留在桌面且未主动打开该应用时，样本通过 `activity(mode=2)`（窗口类型 `2003`）向桌面投射不可取消（`setCancelable(false)`）、无取消按钮的悬浮 `AlertDialog + WebView` 对话框。
  3. 悬浮框顶部发出功能失效警告，中部内嵌两张系统设置实景操作截图（`1.jpg`、`2.jpg`）演示分步开启流程，底部仅保留单一按钮 `"Enable Flash Update"`（`id=button1`）。
* **真实诱骗原话 / 界面文案**：

> **【桌面周期悬浮图文诱导框文案（`strings.xml#L64`）】**
> * `"Flash Update will not work correctly."`（直译：Flash Update 将无法正常运行。）
> * `"1. Select Flash Update in Settings"` / `"2. Turn on it"`（直译：1. 在设置中选择 Flash Update / 2. 开启它）
> * `"You must enable Flash Update in order to get full functionality of the application. Flash Update will not work correctly."`（直译：您必须启用 Flash Update 才能获得应用的完整功能。Flash Update 将无法正常运行。）
> * `"Enable Flash Update"`（直译：启用 Flash Update——唯一确认按钮）

#### 阶段 3：直达系统无障碍设置页与拒权返回持续重弹循环

* **行为序列与强迫交互**：
  1. 点击 `"Enable Flash Update"` 后，`func$3#onClick` 跳转至系统无障碍设置列表（`Settings$AccessibilitySettingsActivity`），列表中显示 `Flash Update (Off)`；进入详情页后再次以“必须开启才能获得完整功能”施压。
  2. 开启开关后系统弹出高危确认框 `"Allow Flash Update to have full control of your device?"`（提供 `Allow` 与 `Deny`）。
  3. 真机 UTG 实测点击 `Deny` 拒绝授权返回桌面后，分别在 `+2.0s`、`+5.5s`、`+10.5s` 采样均捕获同一 `"Flash Update will not work correctly."` 图文诱导悬浮框再次自动弹出，形成持续骚扰循环。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务说明文案（`accessibility_config.xml`）】**
> * `"You must enable Flash Update in order to get full functionality of the application. Flash Update will not work correctly."`（直译：您必须启用 Flash Update 才能获得应用的完整功能。Flash Update 将无法正常运行。）

![阶段 3 实景（本机实拍）：11 步真机 UTG 完整流转记录，涵盖首屏权限审核、桌面等待后突弹不可取消图文浮层、无障碍设置详情页与完全控制弹窗，以及点 Deny 返回桌面后 +2.0s/+10.5s 浮层再度重弹](../../../../assets/samples/android/05782e267bd6_utg_storyboard.png)

#### 阶段 4：全屏假系统更新遮罩掩护与反卸载回弹锁死

* **行为序列与强迫交互**：
  1. 获权瞬间样本首先申请忽略电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）实现后台保活。
  2. 在后台执行自动化窃密或资金盗转期间，通过 `func#createOverlay` / `createOverlayOld`（`mode=3/5`，`TYPE_APPLICATION_OVERLAY 2032/2006`）拉起隐藏状态栏与导航栏的全屏假系统更新幕布 `"System updating, please wait..."`，让受害者误以为设备正在官方系统升级而不敢强制重启。
  3. 与此同时，`events#onAccessibilityEvent` 持续监听 `packageinstaller`、`settings`、`gms`、`vending` 下的 `UninstallerActivity`、`DeviceAdminAdd` 及含应用名的 `AlertDialog`；一旦用户尝试关闭无障碍权限或卸载本应用，即自动触发返回键弹回，锁死控制权。
* **真实诱骗原话 / 界面文案**：

> **【全屏假系统更新遮罩文案（`strings.xml#L44`）】**
> * `"System updating, please wait..."`（直译：系统正在更新，请稍候……）

---

### 真实样本静态逆向与代码对抗特征

* **明文结构与核心类链**：未加壳单 DEX APK（`2,798,848` 字节，`targetSdk=22`），Manifest 与 DEX 链路可读；核心执行链为 `MainActivity#onCreate`（启动后台 `service` 后 `finish()`）→ `func#requestPermissions`（每 20 秒检测 `isA11y()==false`）→ `activity(mode=2)`（窗口类型 `2003` 的 `setCancelable(false)` 悬浮框）→ `func#createOverlay` / `createOverlayOld`（`mode=3/5` 全屏 `TYPE_APPLICATION_OVERLAY 2032/2006` 遮罩）→ `events#onAccessibilityEvent`（反卸载与反撤权监听）。
* **高危权限与能力清单**：Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`（`canRetrieveWindowContent=True`、全局通配监听）、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED` 并结合 `MediaProjection` 录屏能力。
* **银行窃密字符命中与静态边界**：DEX UI 字符串表命中 `password`、`login`、`signin`、`sign-in`、`bank`，与面向 200 余家金融机构凭证覆盖窃密场景一致；静态资源提取器未在常规 `html_assets` 或 `urls` 字段捕获明文外部地址或独立 HTML 文件（动态图文悬浮框及远端控制细节由运行期 DEX/资源驱动并在真机 UTG 中得到复现验证）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页链接（本篇为本地静态取证与真机 UTG 实测单包档案，关联母事件 `wiki/[高危权限诱导] Permission Inducement/[事件] EventBot伪装办公软件无障碍监听200家银行与锁屏PIN木马.md`）
* **真实下载样本**：
  * 样本 SHA-256：`05782e267bd62de78a3db22b1a83ddd3c72cbef95f5a5bc9defdd42a4f5786ec`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/EventBot_05782e267bd62de7.apk`
  * 原归档本地实体与真机 UTG 目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__05782e267b.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\EventBot__05782e267b`
