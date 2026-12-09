# [sample] Android TimeLimit 良性合规无障碍权限按需引导实证分析

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 原生可取消确认弹窗按需引导无障碍）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源构建版本 `io.timelimit.android.aosp.direct_233.apk`） · 开源通用分发 · 良性防误报基准样本（`专注自律与防沉迷管控` 品类 1 例，真机复现无障碍引导序列）
* **涉事软件与样本**：应用名 `TimeLimit`（TimeLimit.io 开源专注自律与防沉迷管控应用，无身份伪装） · 包名 `io.timelimit.android.aosp.direct` · 系统无障碍列表服务名 `TimeLimit`（未单设 `android:label`，继承应用 `@string/app_name`） · 无障碍服务类 `io.timelimit.android.integration.platform.android.AccessibilityService` · 共现权限 `CALL_PHONE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` · SHA-256 `0d8956b479c988d5988d44badfb30b67eb1bccda8179228d60331dfdad422474` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_0d8956b479c988d5.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与设备权限总览入口

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动 `io.timelimit.android.ui.MainActivity`，依次展示服务条款与隐私政策页（「Welcome to TimeLimit」，需点击 `ACCEPT AND CONTINUE`）、功能说明页与运行模式选择页（`local mode` / `connected mode` / `uninstall TimeLimit`）。
  2. 进入权限总览及设备管理页 `io.timelimit.android.ui.manage.device.manage.ManageDeviceFragment` 时，页面 `onCreateView` 绑定权限状态流并渲染缺失权限提示区（`activityLaunchPermissionMissing`），将无障碍服务与悬浮窗、使用情况访问、通知使用权、设备管理员等权限并列展示。
  3. 该页面不自动跳出无障碍授权，也不强制阻断应用内其余导航，用户可自行查看缺失项或选择返回。
* **真实诱骗原话 / 界面文案**（本样本为良性开源对照应用，以下为应用自身真实合规界面文案）：

> **【应用冷启动条款与权限总览文案（MainActivity / ManageDeviceFragment）】**
> * `"Welcome to TimeLimit"`（欢迎使用 TimeLimit）
> * `"Draw over other Apps or Accessibility service is required"`（需要“在其他应用上层显示”权限或无障碍服务）

![阶段 1 实景（本机实拍真机单帧）：TimeLimit 冷启动首屏展示使用条款、隐私政策链接、GPLv3 开源声明与底部 ACCEPT AND CONTINUE 按钮，无任何无障碍诱导或遮罩](../../../assets/samples/android/0d8956b479c9_raw_frame.png)

#### 阶段 2：点击无障碍权限项触发原生可取消说明弹窗

* **行为序列与强迫交互**：
  1. 当用户主动点击权限列表中的「Accessibility service」条目时，`s9.e#z` 判定权限未授予且分支命中 `pVar == p.f`，随后通过 FragmentManager 加载原生 `AppCompat AlertDialog`（`PermissionInfoConfirmDialog`，混淆类 `nc.i#d0`）。
  2. 弹窗标题为「Accessibility service」，正文诚实说明该权限用于在显示锁屏前模拟按下 Home 键，以修复部分场景下的阻断问题并在较新 Android 版本上打开锁屏。
  3. 弹窗同时提供确认按钮（代码中映射 `wiazrd_next` = `"Next"`，真机实景亦可见引导修改按钮 `"Modify"`）与显式取消按钮（`generic_cancel` = `"Cancel"`）；点击取消直接关闭对话框，不跳转、不循环弹出。
* **真实诱骗原话 / 界面文案**：

> **【应用原生说明弹窗文案（PermissionInfoConfirmDialog）】**
> * `"Accessibility service"`（无障碍服务）
> * `"This is used to \"press\" the home button before showing the lock screen. This fixes blocking in some cases. Moreover, this is one way to allow TimeLimit at newer Android versions to open the lockscreen."`（该权限用于在显示锁屏前“按下”Home 键，用于修复部分场景下的阻断问题；同时也是让 TimeLimit 在较新 Android 版本上打开锁屏的一种方式。）
> * `"Next"`（下一步） / `"Cancel"`（取消）

#### 阶段 3：用户确认后跳转系统无障碍设置与拒权安全降级

* **行为序列与强迫交互**：
  1. 仅当用户主动点击弹窗确认按钮后，回调 `ab.d#onClick` 经由 `s9.e.z(activity, o, p.g)` 执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(FLAG_ACTIVITY_NEW_TASK))`，跳转至真实系统无障碍服务列表（全 DEX 仅此 1 处跳转，跳转异常时仅 `Toast` 提示 `2131886521`）。
  2. 在系统无障碍列表中，服务条目如实显示应用名 `TimeLimit`，其 `android:description` 与前置说明弹窗一致，未叠放半透明引导遮罩、未渲染高仿系统开关页，也未包含 Android 13+ 受限设置（`ACTION_APPLICATION_DETAILS_SETTINGS`）分步解锁教学或 Session 安装器绕过逻辑。
  3. 用户在系统 `Allow TimeLimit to have full control of your device?` 警告弹窗点击 `Deny` 并返回 `ManageDeviceFragment` 后，权限状态流仅刷新列表为「not granted」，无 `onResume` 死循环重跳或定时器拉起，应用继续可用。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务说明与返回后状态文案】**
> * `"This is used to \"press\" the home button before showing the lock screen. This fixes blocking in some cases. Moreover, this is one way to allow TimeLimit at newer Android versions to open the lockscreen."`（该权限用于在显示锁屏前“按下”Home 键，用于修复部分场景下的阻断问题；同时也是让 TimeLimit 在较新 Android 版本上打开锁屏的一种方式。）
> * `"Accessibility service / not granted"`（无障碍服务 / 未授予）

![阶段 3 实景（本机实拍 13 帧真机流转全景）：完整呈现从服务条款、模式选择、权限总览、Accessibility service 原生弹窗（含 Cancel 按钮）、系统无障碍列表与全控制警告弹窗点击 Deny 后返回权限总览的合规流转](../../../assets/samples/android/0d8956b479c9_utg_storyboard.png)

#### 阶段 4：获权后受限运行与无防撤权特征

* **行为序列与强迫交互**：
  1. 系统通过 `BIND_ACCESSIBILITY_SERVICE` 绑定 `io.timelimit.android.integration.platform.android.AccessibilityService` 后，服务仅在锁屏阻断场景下执行 `performGlobalAction(HOME)` 返回桌面，以便锁屏界面正常弹出。
  2. 该服务在配置中明确声明 `canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，未发现获权后自动点击确认、自动自授权或监听设置页执行 `GLOBAL_ACTION_BACK/HOME` 阻止用户撤权的行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 与无障碍服务配置透明**：`res/xml/accesibility.xml` 声明 `canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，`android:description` 引用 `@string/manage_device_permission_accessibility_text`。服务未单独设置 `android:label`，在系统设置中继承显示应用名 `TimeLimit`，未使用空白/换行挤出、同形字、`activity-alias` 多重身份或伪造 `isAccessibilityTool`。
* **唯一跳转入口与多权限分发逻辑**：
  * 全包唯一无障碍设置跳转点位于 `s9.e#z`，该方法按 `SystemPermission` 枚举统一分发设备管理员（`ADD_DEVICE_ADMIN`/`SECURITY_SETTINGS`）、使用情况访问（`USAGE_ACCESS_SETTINGS`）、通知使用权、悬浮窗（`MANAGE_OVERLAY_PERMISSION`）及无障碍（`ACCESSIBILITY_SETTINGS`），异常时仅 `Toast` 提示。
  * 确认弹窗为 `nc.i#d0`（`PermissionInfoConfirmDialog`），按钮确认回调位于 `ab.d#onClick`；权限缺失提示区位于 `io.timelimit.android.ui.manage.device.manage.ManageDeviceFragment#D`（对应 `res/values/strings.xml` 的 `activity_launch_permission_required_and_missing_title`、`manage_device_permission_accessibility_title`、`manage_device_permission_accessibility_text`、`wiazrd_next`、`generic_cancel`）。
* **混淆与无对抗说明**：代码虽经过 R8 常规类名压缩混淆（如 `s9`、`nc`、`ab`），但 `AndroidManifest.xml`、资源字符串、无障碍描述与设置跳转 Intent 均为明文；无加壳、无加密载荷、无远端 HTML/WebView 教学页、无 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包：TimeLimit（io.timelimit.android.aosp.direct_233.apk）](https://f-droid.org/repo/io.timelimit.android.aosp.direct_233.apk)
* **真实下载样本**：
  * SHA-256：`0d8956b479c988d5988d44badfb30b67eb1bccda8179228d60331dfdad422474`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_0d8956b479c988d5.apk`
