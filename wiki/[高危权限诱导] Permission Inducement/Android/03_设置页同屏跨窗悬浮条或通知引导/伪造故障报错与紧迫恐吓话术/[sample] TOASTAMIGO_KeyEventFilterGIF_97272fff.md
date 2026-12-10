# [sample] TOASTAMIGO 伪装应用锁隐蔽申请全键盘过滤并压栈 GIF 遮罩实测样本（com.goami.applocker / 97272fff）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（`canRequestFilterKeyEvents` 全键盘过滤 + `TYPE_SYSTEM_ALERT` 全屏半透明 GIF 压栈）
* **活跃时间与地区**：2017 年（MalRadar `MR_058` 在野样本）· 面向英语用户的 Android 设备生态
* **涉事软件与样本**：伪装应用 `Smart AppLocker`（应用锁工具，自称 `App Locker` / `Appz Lock Preference`）；包名 `com.goami.applocker`；无障碍服务类名 `com.goami.applocker.AppLocker.MyAccessibilityServiceTmp`（实际继承 `com.luna.powersaver.gp.service.a`）；恶意家族 `TOASTAMIGO`；高危权限与能力（声明 18 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`，无障碍配置含 `typeAllMask`、`canRetrieveWindowContent=true`、`canRequestFilterKeyEvents=true` 及全局手势/全局操作 `PERFORM_GLOBAL_ACTION`）；SHA-256 `97272fffe08226996d1ccffc7bc6d6e77125117dc5244504790de5c161bba4ee`（APK 体积 `9,822,963` 字节）；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_97272fffe0822699.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装应用锁工具入驻

* **行为序列与强迫交互**：
  1. 样本以带「2017」角标蓝盾锁图标的 `Smart AppLocker` 应用锁工具身份诱骗下载安装，代码层未做商业加壳，实际绑定了 `com.luna.powersaver.gp.service.a` 恶意省电框架基类。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冷启动零步弹窗阻断与版本借口引导

* **行为序列与强迫交互**：
  1. 冷启动进入应用列表页后立即检测本包无障碍服务状态，未启用则当场弹出不可取消的白色 `Attention` 说明框（含 `Cancel` 与 `Confirm` 按钮）。
  2. 以设备版本高于 Android 4.0.3 为借口，要求用户进入系统设置开启 `App Locker` 无障碍服务；点击 `Cancel` 将直接退出应用，点击 `Confirm` 后跳转系统设置并伴随状态栏常驻服务运行图标。
* **真实诱骗原话 / 界面文案**：

> **【冷启动 Attention 阻断弹窗文案（真机实测截图核验）】**
> * `"Attention"`（注意，弹窗标题）
> * `"This device version is above Android 4.0.3 .Please Go Setting->AccessibilityService->App Locker and Open it."`（本设备版本高于 Android 4.0.3。请进入 设置->无障碍服务->App Locker 并将其打开。）
> * `"Cancel"` / `"Confirm"`（取消 / 确认，底部按钮）

![阶段 2 实景（本机实拍）：Smart AppLocker 列表页冷启动弹出白色 Attention 诱导弹窗，以 Android 4.0.3+ 借口引导前往系统无障碍开启 App Locker](../../../../assets/samples/android/97272fffe082_raw_frame.png)

#### 阶段 3：系统无障碍页 GIF 遮罩覆盖与拒权死循环重弹

* **行为序列与强迫交互**：
  1. 跳转系统 `Accessibility` 设置页（`DOWNLOADED APPS` 中显示 `Smart AppLocker Off`）瞬间叠加 `TYPE_SYSTEM_ALERT` 全屏半透明 GIF 教学遮罩指引开启操作。
  2. 进入 `Smart AppLocker` 服务详情页可见其描述刻意弱化为「方便 Android 4.0.3 以上版本锁应用」；用户拨动开关触发系统 `"Allow Smart AppLocker to have full control of your device?"` 高危警告框。
  3. 真机探针在系统警告框点 `Deny` 并返回应用列表后，在 `+2.0s` 与 `+10.5s` 时刻均监测到 `Attention` 弹窗立即重新弹出（`RELAUNCHED_LURE_DIALOG`），持续逼迫用户授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表详情弱化说明与系统全控警告框文案（真机实测截图核验）】**
> * `"The service for the purpose of Android 4.0.3 and above to lock apps easily."`（本服务用于在 Android 4.0.3 及以上版本轻松锁定应用。）
> * `"Allow Smart AppLocker to have full control of your device? Full control is appropriate for apps that help you with accessibility needs, but not for most apps."` / `"View and control screen"` / `"View and perform actions"` / `"Allow"` / `"Deny"`（是否允许 Smart AppLocker 完全控制您的设备？……查看和控制屏幕 / 查看和执行操作 / 允许 / 拒绝）

![阶段 3 实景（本机实拍）：Smart AppLocker 8 帧真机动态交互流转图，完整记录从 Attention 诱导框、系统无障碍列表、服务详情、全控警告框点 Deny 到 +2.0s/+10.5s 重弹诱导循环的全链条](../../../../assets/samples/android/97272fffe082_utg_storyboard.png)

#### 阶段 4：静默全键盘过滤与全局交互劫持

* **行为序列与强迫交互**：
  1. 一旦授权，`MyAccessibilityServiceTmp` 即可激活 `canRequestFilterKeyEvents=true`、`canRetrieveWindowContent=true`、`typeAllMask` 与 `PERFORM_GLOBAL_ACTION` 全局能力，静默截获用户物理/系统按键事件、读取全屏内容并执行跨应用点击或返航控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简良性借口与极端能力超配**：
  * 无障碍服务名为 `App Locker`（实现类 `com.goami.applocker.AppLocker.MyAccessibilityServiceTmp`），但实际继承于 `com.luna.powersaver.gp.service.a`（所属外部模块与包名 `goami` 不一致）。
  * 对外在系统无障碍列表与弹窗中仅宣称「用于 Android 4.0.3 及以上版本轻松锁定应用」，却在底层配置文件中开启 `typeAllMask`、`canRetrieveWindowContent=true`、`canRequestFilterKeyEvents=true` 及全局操作能力，违反最小必要原则。
* **混合对抗机制**：
  * 未加壳明文 DEX，静态声明 18 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`）。
  * 结合不可取消弹窗、点击取消直接退出的强迫逻辑、`TYPE_SYSTEM_ALERT` 全屏半透明 GIF 遮罩以及拒权返回死循环重拉策略协同施压。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样深度分析（源于 MalRadar `2014–2021` 样本池 `MR_058` 离线静态逆向与真机动态复测，无新增外部网页报告链接）。
* **真实下载样本**：
  * SHA-256：`97272fffe08226996d1ccffc7bc6d6e77125117dc5244504790de5c161bba4ee`
  * 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_97272fffe0822699.apk`
