# [事件] Android 16目标应用行为变更规范（2026-12更新）：固定费率工作安排优化与高版本目标APK后台调度合规收敛

* **攻击类型**：平台行为约束与后台调度/意图解析对抗（Android 16 API 36 目标应用收紧 `scheduleAtFixedRate` 补跑机制、禁用无边框豁免、强制自适应大屏布局、推行接收端 Safer Intents 与本地网络/细粒度健康权限，压制高版本目标应用后台高频轮询与界面/意图越权）
* **活跃时间与地区**：2025 年 Q2（25Q2 Beta 3 起开放兼容标志测试）至 2026 年 12 月（26Q2 推进 LNP 强制化，文档更新至 2026-12） · 全球 · 适用于所有以 Android 16（API 级别 36）或更高版本为目标平台（`targetSdkVersion >= 36`）的应用程序
* **涉事软件与样本**：涉及平台机制与关键 API/属性包括 Android 16（API 级别 36）、`scheduleAtFixedRate` 与兼容标志 `STPE_SKIP_MULTIPLE_MISSED_PERIODIC_TASKS`、`R.attr#windowOptOutEdgeToEdgeEnforcement`、`android:enableOnBackInvokedCallback`、`elegantTextHeight`、`PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY` 与 `UNIVERSAL_RESIZABLE_BY_DEFAULT`、`android.permissions.health`（`READ_HEART_RATE`、`READ_HEALTH_DATA_IN_BACKGROUND`）、`ACTION_KEY_MISSING` / `ACTION_ENCRYPTION_CHANGE` / `CompanionDeviceManager#removeBond(int)`、`MediaStore#getVersion()`、`android:intentMatchingFlags`（`enforceIntentFilter` / `none` / `allowNullAction`）、Mali GPU IOCTL SELinux 过滤（`/dev/mali0`）、本地网络保护（`RESTRICT_LOCAL_NETWORK` / `NEARBY_WIFI_DEVICES`）；无单一归属恶意样本哈希与本地样本归档

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高版本目标应用面临的固定费率后台调度收敛

* **行为序列与强迫交互**：
  1. 在以 Android 16（API 级别 36）为目标平台之前，若应用使用 `scheduleAtFixedRate` 注册固定速率周期性任务，当进程因离开有效生命周期（Process Lifecycle）而错过多次计划执行后，一旦应用重新回到有效生命周期，系统会立即将**所有**错过的执行任务一次性补跑完毕——这一机制在性能开销之外，也易被依赖高频定时轮询执行后台探测或广告触发的灰产组件利用。
  2. 自以 Android 16 为目标平台起，**固定费率工作安排优化（Fixed-rate scheduling optimization）** 正式生效：当应用返回有效进程生命周期时，系统最多仅立即执行 **1 次** 错过的 `scheduleAtFixedRate` 任务，其余历史积压的错过执行全部跳过（开发者可通过启用 `STPE_SKIP_MULTIPLE_MISSED_PERIODIC_TASKS` 兼容性标志提前验证影响）。
  3. 随着应用商店持续要求新建及更新包对齐最新年度主 `targetSdkVersion`（Android 16 为 API 36），试图驻留正规分发渠道的广告欺诈、代理 SDK 或轻量窃密模块无法再通过 `scheduleAtFixedRate` 在进程唤醒后爆发式补执行高频定时任务，被迫转向申请额外后台豁免或特殊调度权限维持活跃。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：界面显示与返回键拦截规范化压缩视觉锁定空间

* **行为序列与强迫交互**：
  1. **移除无边框（边到边）设计停用选项**：Android 15 引入的 `R.attr#windowOptOutEdgeToEdgeEnforcement` 在面向 Android 16 且运行于 Android 16 设备的场景下被废弃并停用，应用无法再关闭全屏边到边布局。
  2. **强制迁移预测性返回并停用旧式返回拦截**：针对目标 API 36+ 且运行在 Android 16+ 的应用，系统默认启用预测性返回系统动画（返回主屏幕、跨 Activity 与跨任务），不再调用 `onBackPressed`，也不再分发 `KeyEvent.KEYCODE_BACK`。除非应用在清单 `<application>` 或 `<activity>` 中显式设置 `android:enableOnBackInvokedCallback="false"` 暂缓迁移，否则恶意弹窗无法再通过传统 `onBackPressed` / `KEYCODE_BACK` 钩子粗暴锁死系统返回键。
  3. **大屏设备强制自适应布局（`sw600dp` 以上）**：对于最小宽度 `>= 600dp` 的平板、折叠屏与桌面窗口环境，系统默认忽略应用对方向（`screenOrientation`、`setRequestedOrientation()`）、尺寸调整（`android:resizeableActivity="false"`）与宽高比（`minAspectRatio`、`maxAspectRatio`）的限制，强制铺满显示窗口且取消邮筒模式（仅游戏、用户手动设置及 `<600dp` 屏幕除外；临时豁免属性 `PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY` 将在未来 API 37 彻底取消），削弱固定竖屏小窗遮罩或强锁屏方向的界面适配假设。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：健康传感器细粒度授权与媒体预选撤权机制倒逼显式合规

* **行为序列与强迫交互**：
  1. **健康与健身权限细粒度化与强制隐私政策声明**：针对目标 API 36+ 应用，原有笼统的 `BODY_SENSORS` 与 `BODY_SENSORS_BACKGROUND` 被替换为 `android.permissions.health` 命名空间下的细粒度权限（如使用中读取心率/血氧/体温需申请 `READ_HEART_RATE`，后台读取传感器需申请 `READ_HEALTH_DATA_IN_BACKGROUND`，同时覆盖 `Wear OS` 健康服务、`Sensor.TYPE_HEART_RATE`、`ProtoLayout` 及 `FOREGROUND_SERVICE_TYPE_HEALTH`）。
  2. 迁移至上述细粒度健康权限的移动应用**必须额外声明一个用于向用户展示应用隐私权政策的 Activity**；若未能在移动应用中提供明确合规依据与隐私界面，系统将直接**撤销其健康传感器权限**。
  3. **应用拥有的照片预选与可逆撤权**：在面向 SDK 36+ 的应用请求照片和视频权限且用户选择“限制访问所选媒体”时，系统照片选择器会预先勾选该应用自身创建/拥有的照片，允许用户直接取消勾选并**立即撤销**该应用对这些媒体的访问权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：本地网络、蓝牙链路感知、Intent 校验与硬件系统调用全方位收敛

* **行为序列与强迫交互**：
  1. **本地网络保护（Local Network Protection）**：计划在 25Q2–26Q2 期间部署、并在后续版本强制执行的新运行时权限（当前测试阶段需通过 `NEARBY_WIFI_DEVICES` 并在 `设置 > 应用 > [应用名称] > 权限 > 附近的设备 > 允许` 放行），在网络栈底层拦截仅具 `INTERNET` 权限的应用对 LAN（`10.0.0.0/8`、`172.16.0.0/12`、`192.168.0.0/16`、`100.64.0.0/10`、`169.254.0.0/16`、IPv6 链路本地/直连/桩网络及多播/广播地址）发起的一切未授权 TCP/UDP 通信，直接返回 `EPERM` 或 `ECONNABORTED`。
  2. **Safer Intents 与指纹/GPU 加固**：接收端应用可通过 `android:intentMatchingFlags="enforceIntentFilter"` 拒绝不匹配 `<intent-filter>` 或无 Action 的跨应用 Intent 攻击；`MediaStore#getVersion()` 变为单应用唯一以阻断指纹追踪；搭载 Mali GPU 的 Pixel 6–9 生产机拦截非调试/非 Shell 进程对 `/dev/mali0` 敏感开发/插桩 IOCTL 的调用。
  3. **蓝牙配对丢失与解除规范化**：新增 `ACTION_KEY_MISSING` 与 `ACTION_ENCRYPTION_CHANGE` Intent 精确感知远端蓝牙设备配对密钥丢失及链路加密变更，并向配套设备应用开放 `CompanionDeviceManager#removeBond(int)` 公共 API 与 `ACTION_BOND_STATE_CHANGED` 广播监听。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **固定费率调度与返回/自适应布局关键清单及测试标志**：
  * **固定速率任务补跑限制兼容标志**：`STPE_SKIP_MULTIPLE_MISSED_PERIODIC_TASKS`（启用后 `scheduleAtFixedRate` 在应用返回有效生命周期时最多补执行 1 次）。
  * **预测性返回临时停用配置（`<application>` 或 `<activity>` 标签）**：`android:enableOnBackInvokedCallback="false"`。
  * **大屏自适应限制临时停用清单配置（将在 API 37 失效）**：
  ```xml
  <application ...>
      <property
          android:name="android.window.PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY"
          android:value="true" />
  </application>
  ```
* **本地网络保护（LNP）ADB 测试与错误返回**：
  ```bash
  adb shell am compat enable RESTRICT_LOCAL_NETWORK <package_name>
  adb shell am compat disable RESTRICT_LOCAL_NETWORK <package_name>
  ```
  ```text
  sendto failed: EPERM (Operation not permitted)
  sendto failed: ECONNABORTED (Operation not permitted)
  ```
* **Safer Intents 清单强校验配置与 Logcat 拦截特征**：
  ```xml
  <application android:intentMatchingFlags="enforceIntentFilter">
      <receiver
          android:name=".MyBroadcastReceiver"
          android:exported="true"
          android:intentMatchingFlags="none">
          <intent-filter>
              <action android:name="com.example.MY_CUSTOM_ACTION" />
          </intent-filter>
      </receiver>
  </application>
  ```
  ```text
  tag=:PackageManager & (message:"Intent does not match component's intent filter:" | message: "Access blocked:")
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [行为变更：以 Android 16 或更高版本为目标平台的应用 - Android Developers](https://developer.android.com/about/versions/16/behavior-changes-16?hl=zh-cn)
