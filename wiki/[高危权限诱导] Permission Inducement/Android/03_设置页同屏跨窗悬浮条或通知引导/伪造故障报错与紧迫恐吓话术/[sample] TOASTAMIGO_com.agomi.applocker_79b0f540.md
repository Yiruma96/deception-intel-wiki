# [sample] TOASTAMIGO 伪装 Smart AppLocker 延时 800ms 压栈全屏 GIF 遮罩与定向监听 OEM 启动器实测样本（com.agomi.applocker / 79b0f540）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（800ms 延时触发 + `#aa000000` 全屏半透明 GIF 压栈遮罩 + 定向 OEM 启动器与安装器劫持）
* **活跃时间与地区**：2017 年（MalRadar `MR_098` 在野样本；Trend Micro Toast Overlay 攻击链研究）· 面向英语用户的 Android 设备生态
* **涉事软件与样本**：伪装应用 `Smart AppLocker`；包名 `com.agomi.applocker`（`targetSdkVersion=22`）；无障碍服务类 `com.goami.applocker.AppLocker.MyAccessibilityServiceTmp`（继承捆绑省电木马基类 `com.luna.powersaver.gp.service.a`）；恶意家族 `TOASTAMIGO`；高危权限与能力（声明 18 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`，配置 `typeAllMask`、`canRetrieveWindowContent=true`、`canRequestFilterKeyEvents=true`）；定向监听包名 `com.miui.home`、`com.bbk.launcher2`、`com.oppo.launcher`、`com.sec.android.app.launcher`、`com.umiplus.screenlock`、`com.android.vending`、`com.android.settings`、`com.android.packageinstaller`、`com.google.android.packageinstaller`；SHA-256 `79b0f540de2b82075f42725e8ba8ccfc2748ff6f7826bff7920ce18904d14983`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_79b0f540de2b8207.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法工具外衣伪装与延迟自检规避

* **行为序列与强迫交互**：
  1. 样本以常见应用锁工具 `Smart AppLocker` 外观诱骗安装，静态无加壳，全量代码明文可读。
  2. 冷启动进入 `ApplicationListActivity` 后先渲染正常的应用列表，不立即跳转，而是在 `onResume()` 中通过 `k.a(..., 800L)` 延时 `800ms` 后再调用 `g()` 检测 `getEnabledAccessibilityServiceList(-1)`，以此躲避启动瞬间的行为监测；同时在通知栏常驻 `AppLocker / 服务运行中` 横幅，营造服务已在运行、只需补开一个开关的既成事实暗示。
* **真实诱骗原话 / 界面文案**：

> **【常驻顶部通知横幅文案（真机全流程核验）】**
> * `"AppLocker"` / `服务运行中`（通知栏持续挂载，锚定「应用锁已运行」错觉）

#### 阶段 2：不可取消 `Attention` 弹窗与伪系统版本兼容借口

* **行为序列与强迫交互**：
  1. `800ms` 自检确认未开启无障碍后，`ApplicationListActivity#f()` 构造自定义对话框 `a.b`，显式写入 `setCancelable(Build.VERSION.SDK_INT < 20)`，使其在所有现代 Android 设备上强制不可取消。
  2. 弹窗（真机截图实测含 4 个交互元素、130 字符）以 Android 4.0.3 以上系统版本差异为借口，引导用户点击 `Confirm`（按钮 ID `btn_ok`）前往系统设置开启 `App Locker`。
* **真实诱骗原话 / 界面文案**：

> **【主诱导 Attention 弹窗文案（源码 `strings.xml#L94-L95` 与真机截图核验）】**
> * `"Attention"`（注意，弹窗标题）
> * `"This device version is above Android 4.0.3 .Please Go Setting->AccessibilityService->App Locker and Open it."`（本设备版本高于 Android 4.0.3。请进入 设置->无障碍服务->App Locker 并将其打开。）
> * `"Cancel"` / `"Confirm"`（取消 / 确认，底部按钮）

![阶段 2 实景（本机实拍）：Smart AppLocker 深色主列表延迟弹出不可取消的蓝色 Attention 诱导弹窗，以 Android 4.0.3+ 借口引导开启无障碍服务](../../../../assets/samples/android/79b0f540de2b_raw_frame.png)

#### 阶段 3：系统设置页压栈 `#aa000000` 全屏 GIF 遮罩与拒权重弹死循环

* **行为序列与强迫交互**：
  1. 点击 `Confirm` 触发 `ApplicationListActivity#e()`，调用 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 跳转系统无障碍列表的同时，立即通过 `WindowManager.addView` 在系统设置页上方压栈 `res/layout/hint_set_accessibility.xml`（`TYPE_SYSTEM_ALERT=2005`，宽高 `-1×-1`，`flags=526208`，半透明黑底 `#aa000000`）。
  2. 遮罩内部嵌有 `GifImageView`，以 `1000ms` 节拍循环播放纯图像无障碍开启示范动画 `pic_accessibility_guide`，底部仅放置 `Get It` 按钮关闭遮罩，将核心分步点击引导完全封装进 GIF 画面以规避纯文本控件树审计。
  3. 系统无障碍列表中 `Smart AppLocker` 未设独立 `android:label`（沿用应用名），服务详情仅展示弱化的「轻松锁定应用」说明；在系统终态高危警告框 `"Allow Smart AppLocker to have full control of your device?"` 点击 `Deny` 返回列表页后，真机 `+2.0s / +5.5s / +10.5s` 探针均确认 `Attention` 弹窗立即重启（`RELAUNCHED_LURE_DIALOG`），顶部通知全程不退。
* **真实诱骗原话 / 界面文案**：

> **【GIF 遮罩按钮、系统服务弱化说明与完全控制警告弹窗文案（源码与真机截图核验）】**
> * `"Get It"`（知道了，全屏 GIF 遮罩底部唯一可读文本按钮 —— `strings.xml#L183`）
> * `"The service for the purpose of Android 4.0.3 and above to lock apps easily."`（本服务用于在 Android 4.0.3 及以上版本轻松锁定应用。—— `android:description`）
> * `"Allow Smart AppLocker to have full control of your device? Full control is appropriate for apps that help you with accessibility needs, but not for most apps."` / `"View and control screen"` / `"View and perform actions"` / `"Allow"` / `"Deny"`（是否允许 Smart AppLocker 完全控制您的设备？……查看和控制屏幕 / 查看和执行操作 / 允许 / 拒绝）

![阶段 3 实景（本机实拍）：Smart AppLocker 8 帧真机动态交互流转图，完整记录 Attention 弹窗、系统无障碍列表、服务详情、全控警告框拒权以及 +2.0s/+10.5s 自动重弹循环](../../../../assets/samples/android/79b0f540de2b_utg_storyboard.png)

#### 阶段 4：定向监听国产 OEM 启动器与系统安装器劫持

* **行为序列与强迫交互**：
  1. 获权后，`MyAccessibilityServiceTmp` 虽在类命名中以 `Tmp` 后缀伪装临时类，实则继承捆绑省电木马基类 `com.luna.powersaver.gp.service.a` 并开启 `typeAllMask`、`canRetrieveWindowContent=true` 与 `canRequestFilterKeyEvents=true`。
  2. 服务的 `packageNames` 白名单并未全局通配，而是精准枚举小米、vivo、OPPO、三星桌面启动器、锁屏应用、Google Play、系统设置及两个系统包安装器（`com.android.packageinstaller`、`com.google.android.packageinstaller`），配合 `SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS` 与 `CAMERA` 实现跨应用遮罩投递、按键过滤窃密、静默安装与防撤权阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **延时重检与强制不可取消弹窗代码特征**：
  * `ApplicationListActivity#onResume` → `k.a(..., 800L)` → `g()`（调用 `getEnabledAccessibilityServiceList(-1)`），800ms 延迟触发以绕过 0ms 启动检测，同时在拒权返回后 `800ms` 自动重弹引导框。
  * `ApplicationListActivity#f()` 构造自定义 `Dialog` `a.b`，写入 `setCancelable(Build.VERSION.SDK_INT < 20)`，强制封堵 Android 5.0 及以上系统的返回键与外触取消。
* **跨窗纯图 GIF 动画遮罩实现**：
  * `ApplicationListActivity#e()` 在发起 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 后紧接调用 `WindowManager.addView` 加载 `res/layout/hint_set_accessibility.xml`。
  * 窗口参数：`TYPE_SYSTEM_ALERT=2005`、全屏 `-1×-1`、`flags=526208`、半透明黑色背景 `#aa000000`，内含以 `1000ms` 节拍循环播放 `pic_accessibility_guide` 的 `GifImageView`，布局文本节点仅余 `Get It`。
* **无障碍组件与定向 OEM/安装器监听清单**：
  * 无障碍服务：`com.goami.applocker.AppLocker.MyAccessibilityServiceTmp`（继承 `com.luna.powersaver.gp.service.a`），启用 `typeAllMask`、`canRetrieveWindowContent=True`、`canRequestFilterKeyEvents=True`。
  * 定向 `packageNames`：`com.miui.home`（小米）、`com.bbk.launcher2`（vivo）、`com.oppo.launcher`（OPPO）、`com.sec.android.app.launcher`（三星）、`com.umiplus.screenlock`、`com.android.vending`（Google Play）、`com.android.settings`（系统设置）、`com.android.packageinstaller`、`com.google.android.packageinstaller`。
  * 共现高危权限（共声明 18 项）：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样深度分析（源于 MalRadar `MR_098` 及趋势科技 Toast Overlay 攻击链同类实样离线逆向与真机动态复测，无新增外部网页报告链接）。
* **真实下载样本**：
  * SHA-256：`79b0f540de2b82075f42725e8ba8ccfc2748ff6f7826bff7920ce18904d14983`
  * 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_79b0f540de2b8207.apk`
