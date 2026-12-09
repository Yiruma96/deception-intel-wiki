# [sample] [良性对照] Android KISS launcher（极简桌面与双击锁屏）合规无障碍界面文字与按需引导序列实证 (565b5718)

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 无障碍服务深层手势子功能按需引导与可取消合规流程，无恶意诱骗或强迫交互）
* **活跃时间与地区**：2025–2026（开源软件活跃期） · F-Droid 开源分发（全球开源对照基准库，属防误报基准实样，无涉案金额或恶意感染指标）
* **涉事软件与样本**：
  * **应用名称与真实身份**：`KISS launcher`（桌面显示名 `KISS launcher`，系统无障碍列表标题引用 `android:label=@string/app_name` 显示为 `KISS launcher`，F-Droid 开源极简桌面启动器，三方身份如实一致，无伪装混淆）
  * **包名与无障碍服务类**：`fr.neamar.kiss` / `fr.neamar.kiss.utils.LockAccessibilityService`
  * **静态能力与高危权限**：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`；监听范围为全局通配；共现既有业务权限 `CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`（用于桌面联系人/应用搜索等常规功能，未与无障碍引导耦合）
  * **样本 SHA-256**：`565b571848a3bfd9a356db98e9e6b26d9fdac7fa2ee8f46923f0396429418bdc`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_565b571848a3bfd9.apk`（数据集原路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/fr.neamar.kiss__565b571848.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与设置内按需开启功能开关

* **行为序列与强迫交互**：
  1. 用户首次进入 `KISS launcher` 时仅见常规的联系人访问运行时权限弹窗（`"Allow KISS launcher to access your contacts?"`）以及极简桌面搜索主界面，**全程不弹出任何无障碍权限引导**。
  2. 若用户希望启用“双击锁屏”增强功能，须自行打开菜单进入 `KISS settings` → `Gestures`，手动打开 `Double tap to lock screen`（`SharedPreferences` key 为 `"double-tap"`，且界面提示需在 Home screen 设置中启用 Minimalistic UI 后方可在桌面空白处生效）。
  3. 仅当 `double-tap=true` 且系统版本 `SDK_INT >= 28` 时，用户在桌面空白处双击（`ExperienceTweaks$1.onDoubleTap`）才会触发无障碍服务状态检查（通过 `AccessibilityManager.getEnabledAccessibilityServiceList` 查找 `LockAccessibilityService`）。不开启该开关则无障碍引导永不出现。
* **真实诱骗原话 / 界面文案**：

> **【常规权限弹窗与手势设置页文案】**
> * `"Allow KISS launcher to access your contacts?"`（中文直译：允许 KISS launcher 访问你的通讯录吗？；冷启动联系人搜索运行时权限框）
> * `"Gestures — Swipes, long press, double tap"` / `"Double tap to lock screen"`（中文直译：手势——滑动、长按、双击 / 双击锁屏；设置页偏好项）

![阶段 1 实景（本机实拍真机流转）：KISS launcher 联系人运行时授权、极简桌面主界面、菜单进 KISS settings 及 Gestures 设置页中的 Double tap to lock screen 开关](../../../assets/samples/android/565b571848a3_utg_storyboard.png)

#### 阶段 2：桌面双击触发可取消原生披露弹窗

* **行为序列与强迫交互**：
  1. 当用户开启 `"double-tap"` 后在桌面空白处双击，且自检发现 `LockAccessibilityService` 尚未启用时，由 `MaterialAlertDialogBuilder` 在 `MainActivity` 之上同步弹出原生 `AlertDialog`。
  2. 弹窗正文如实说明双击锁屏需要 Android 无障碍 API，明确承诺**“不处理任何数据、不存储任何数据”**，并提供 `OK` 与 `Cancel` 两个对称按钮。
  3. 用户点击 `Cancel` 即可直接关闭弹窗，功能保持未生效，无任何重试或循环催促。
* **真实诱骗原话 / 界面文案**：

> **【原生说明弹窗原文（`res/values/strings.xml#L83`）】**
> * `"Double-tap to lock needs the Android Accessibility API. No data is processed, no data is stored. To use this feature, enable KISS in the following screen."`（中文直译：双击锁屏需要 Android 无障碍 API。不会处理任何数据，也不会存储任何数据。要使用该功能，请在接下来的界面中启用 KISS。）
> * `"OK"` / `"Cancel"`（中文直译：确定 / 取消；弹窗正负按钮）

#### 阶段 3：跳转系统无障碍列表与服务描述核验

* **行为序列与强迫交互**：
  1. 仅当用户点击弹窗 `"OK"` 按钮时，触发 `ExperienceTweaks$1$$ExternalSyntheticLambda0.onClick`，构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")`（附加 `FLAG_ACTIVITY_NEW_TASK`）跳转系统“设置 → 无障碍 → 已下载的服务”列表。
  2. 列表中条目名称为真实应用名 `"KISS launcher"`，描述直接来自 `res/xml/lock_accessibility_service_config.xml` 的 `android:description=@string/lock_service_description`（`"Lock screen from KISS Launcher"`）。
  3. 应用未申请或使用悬浮窗遮罩，无高仿系统开关页，无 Android 13+“受限设置”分步教学或 Session 安装器绕过。（注：`SearchProvider.reload` 另在用户主动搜索设置时提供一条常规跳转入口，属搜索便利功能。）
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目描述（`android:description`）】**
> * `"Lock screen from KISS Launcher"`（中文直译：从 KISS Launcher 锁屏）

#### 阶段 4：拒权返回降级与获权后单动作锁屏

* **行为序列与强迫交互**：
  1. **拒权或未开启返回**：用户未开启服务直接返回桌面后，无 `onResume` 重跳、无二次提示、无 `Timer` 轮询拉起；全部桌面搜索、应用启动功能照常使用（也可随时在设置中关闭 `double-tap` 开关）。仅在用户下一次主动在桌面空白处双击且服务仍未开启时，才再次弹出同一可取消说明框。
  2. **获权后运行**：用户开启服务后再次双击桌面，`onDoubleTap` 自检通过并调用 `startService(Intent action="fr.neamar.kiss.LOCK")`，`LockAccessibilityService.onStartCommand` 校验 `SDK_INT >= 28` 后仅执行 `performGlobalAction(8)`（即 `GLOBAL_ACTION_LOCK_SCREEN` 完成锁屏）；`onAccessibilityEvent` 与 `onInterrupt` 均为空实现，不采集任何屏幕内容、不拦截用户撤权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **无障碍服务与配置（`LockAccessibilityService` & `res/xml/lock_accessibility_service_config.xml`）**：
  * 配置文件（L1–L3）仅声明 `description=@string/lock_service_description` 与 `settingsActivity=SettingsActivity`，未声明 `canRetrieveWindowContent`，未做 `isAccessibilityTool` 伪装或异常 `packageNames` 技巧。
  * `fr.neamar.kiss.utils.LockAccessibilityService` 仅覆写 `onStartCommand`，校验 action `"fr.neamar.kiss.LOCK"` 后调用 `performGlobalAction(8)`（系统锁屏动作）；`onAccessibilityEvent` 与 `onInterrupt` 均为空实现，无设置页监听或 `GLOBAL_ACTION_BACK`/`HOME` 防撤权代码。
* **触发与弹窗逻辑（`classes.dex` & `res/values/strings.xml`）**：
  * `fr.neamar.kiss.forwarder.ExperienceTweaks$1.onDoubleTap` 读取 `SharedPreferences` 布尔值 `"double-tap"`，自检 `AccessibilityManager.getEnabledAccessibilityServiceList`，未启用时用 `MaterialAlertDialogBuilder` 加载 `enable_double_tap_to_lock`（`res/values/strings.xml#L83`，资源 ID `2131820647` / `0x7f110067`；英式英语资源见 `res/values-en-rGB/strings.xml#L82`）。
  * `ExperienceTweaks$1$$ExternalSyntheticLambda0.onClick` 执行 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转；`setNegativeButton` 仅关闭弹窗。
* **静态透明度说明**：全包无加壳、无 AES 密文、无 `WebView`/HTML/悬浮窗引导遮罩，全部诱导判断依据均在 DEX 与资源文件中静态明文可见。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（fr.neamar.kiss_228.apk）](https://f-droid.org/repo/fr.neamar.kiss_228.apk)
* **真实下载样本**：
  * **SHA-256**：`565b571848a3bfd9a356db98e9e6b26d9fdac7fa2ee8f46923f0396429418bdc`
  * **样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_565b571848a3bfd9.apk`
