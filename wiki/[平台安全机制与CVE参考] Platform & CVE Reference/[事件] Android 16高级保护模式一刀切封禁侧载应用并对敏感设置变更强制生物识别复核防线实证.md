# [事件] Android 16高级保护模式一刀切封禁侧载应用并对敏感设置变更强制生物识别复核防线实证

* **攻击类型**：高危权限诱导与防卸载对抗（恶意软件以“保护手机安全”话术骗取 `BIND_DEVICE_ADMIN` 设备管理员权限锁死自身卸载按钮，结合侧载 APK、浏览器通知垃圾弹窗与谷歌备份回流持久化；对抗 Android 16 高级保护模式全面禁绝侧载及敏感设置生物识别/PIN 强制复核防线）
* **活跃时间与地区**：2025 年至 2026 年 8 月（2026 年 3 月安全补丁、2026 年 8 月指南发布） · 全球 · 原文披露定量指标：Google Play Protect 2025 年全年拦截超过 **2,700 万+** 个恶意侧载应用；2025 年 Android 银行木马同比激增 **56%**；仅 **1%** 的感染案例需执行恢复出厂设置（**99%** 可通过安全模式、Play Protect 与撤销设备管理员解决）；2026 年 3 月 Android 安全补丁共修复 **129** 个漏洞；AV-TEST 2025 实测 Play Protect 检出率达 **99.8%**（付费杀软达 **99.9%+**，年费 **15–40 美元**）
* **涉事软件与样本**：常见伪装应用类型与通用名称包括 `"System Update"`（系统更新）、`"Cleaner"`（清理工具）、`"PDF Viewer"`（PDF 阅读器）、伪装手电筒与游戏应用；提及持久化家族代表 `xHelper`（可通过 Google 备份还原复活）；涉及系统关键权限、组件与机制包括 `android.permission.BIND_DEVICE_ADMIN`、`DeviceAdminReceiver`、`DevicePolicyManager`（`ACTION_ADD_DEVICE_ADMIN`、`EXTRA_DEVICE_ADMIN`、`EXTRA_ADD_EXPLANATION`、`lockNow()`、`wipeData()`、`setMaximumFailedPasswordsForWipe()`、`setCameraDisabled()`）、Android 16 `Advanced Protection` 模式、Google Play Protect（`Improve harmful app detection` 开关）、Chrome/Samsung Internet 通知站点权限与 Service Worker 缓存、VirusTotal 70+ 引擎查杀；无单一归属恶意样本哈希与本地样本归档

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：侧载伪装投放与浏览器通知授权诱导

* **行为序列与强迫交互**：
  1. 绝大部分 Android “病毒”感染事件本质上是用户被诱导自行安装的木马，主要通过非 Google Play 商店渠道的 **APK 侧载（Sideloading）** 投放——恶意软件常伪装成手电筒、游戏、PDF 阅读器或使用 `"System Update"`、`"Cleaner"`、`"PDF Viewer"` 等通用名称混淆视听。
  2. 另一高发平行路径为**浏览器通知垃圾弹窗（Browser notification spam）**：恶意或低俗网站诱导用户在浏览器弹窗中点击“允许（Allow）”通知权限，虽未安装 APK，却在通知栏持续推送虚假病毒告警、赌博广告与电池损坏诈骗，并在浏览器本地存储中写入持久化的 Service Worker、Local Storage 与缓存脚本以反复注入弹窗。
* **真实诱骗原话 / 界面文案**：

> **【虚假弹窗与恶意伪装应用名（原文引述）】**
> * 浏览器欺诈通知典型话术：`"your battery is damaged"`（直译：“您的电池已损坏”），以及伪造病毒告警通知。
> * 恶意侧载应用常用伪装名：`"System Update"`（直译：“系统更新”）、`"Cleaner"`（直译：“清理工具”）、`"PDF Viewer"`（直译：“PDF 阅读器”）。

#### 阶段 2：安装期借“保护设备”话术骗取 `Device Admin` 权限锁死卸载

* **行为序列与强迫交互**：
  1. 恶意侧载 APK 在安装或启动阶段通过 `DevicePolicyManager.ACTION_ADD_DEVICE_ADMIN` Intent 拉起系统设备管理激活界面，并借助 `EXTRA_ADD_EXPLANATION` 附加诱导性文字说明。
  2. 攻击者谎称应用需要管理员权限来“保护手机安全”，诱骗受害者点击“允许 / 激活（Allow）”。
  3. 一旦用户激活 `DeviceAdminReceiver` 权限，恶意应用即依据 Android Device Administration API 获得强制锁屏（`lockNow()`）、修改或重置锁屏密码、禁用摄像头（`setCameraDisabled()`）、配置输错密码达上限后自动恢复出厂擦除（`setMaximumFailedPasswordsForWipe()` / `wipeData()`）等控制权，并**在系统架构层面直接阻断自身卸载**——根据官方规范，任何已激活的设备管理应用在注销其管理员身份前均无法被常规卸载。
  4. 与此同时，部分恶意应用还会叠加索取读取短信 OTP 验证码（SMS）、通讯录（Contacts）、位置（Location）、麦克风/摄像头、媒体文件以及用于覆盖层攻击的“显示在其他应用上层（Appearance on top / Display over other apps）”等越权权限（例如银行木马在真实银行应用上覆盖伪造登录界面并拦截短信 OTP）。
* **真实诱骗原话 / 界面文案**：

> **【安装期诱导激活设备管理员（Device Admin）弹窗原话】**
> * `“This app needs admin access to secure your phone”`（直译：“此应用需要管理员访问权限以保护您的手机安全”）。

#### 阶段 3：受害者常规卸载受阻与多级人工解绑排查

* **行为序列与强迫交互**：
  1. 当受害者因手机异常弹窗、耗电激增或发现未知应用而尝试卸载时，进入系统应用列表会发现**“卸载（Uninstall）”按钮处于灰化不可用状态**。
  2. 受害者必须先长按电源键或重启进入**安全模式（Safe Mode）**（仅加载系统应用，阻断第三方木马运行并释放锁定），随后深入系统多层菜单撤销设备管理员授权：
     * 原生 Android / Pixel / OnePlus / Nothing / Motorola 路径：`Settings -> Security and privacy -> More security settings -> Device admin apps` → 选择恶意应用 → 点击 `Deactivate this device admin app` 并确认；
     * 三星 Galaxy 路径：`Settings -> Biometrics and security -> Other security settings -> Device admin apps` → 停用并确认。
  3. 撤销权限后需重启一次设备清除缓存的管理员令牌，方可返回 `Settings -> Apps` 正常执行卸载，并配合 Google Play Protect 手动扫描（同时开启 `Improve harmful app detection` 将未知侧载 APK 上传云端深度分析）及清理 Chrome/浏览器站点的通知权限与全部站点数据/Service Worker 缓存。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方进一步阻止操作的具体话术（注：在代码机制层面，恶意软件可通过重写 `DeviceAdminReceiver#onDisableRequested()` 返回自定义警告文本拖延用户取消激活）。

#### 阶段 4：极端持久化回流与 Android 16 高级保护模式（AAPM）源头硬封堵

* **行为序列与强迫交互**：
  1. 对于约 1% 的顽固案例（如低端/杂牌机预装固件级木马，或像 `xHelper` 家族那样通过 Google 备份自动恢复复活的感染），需执行恢复出厂设置（Factory Reset）并在 Google One 恢复向导中取消勾选 `"Apps"`（仅选择性恢复照片、联系人、短信与通话记录），防止木马随备份重新装回。
  2. 为从源头彻底终结上述“诱导侧载 + 欺骗激活 Device Admin 锁死卸载 + 篡改敏感安全设置”的对抗循环，**Android 16（2025–2026 基线）** 在 `Settings -> Security and privacy -> Advanced Protection` 推出面向高风险用户的系统级 **高级保护模式（Advanced Protection Mode）**，开启后同步强制执行四项硬隔离防线：
     * **一刀切彻底封禁侧载应用（Blocks sideloaded apps entirely）**：完全阻断浏览器、聊天工具等一切非 Google Play 商店渠道的 APK 安装请求（仅开发/测试人员需自行关闭该模式并配合 VirusTotal 70+ 引擎扫描）。
     * **敏感设置变更强制生物识别或 PIN 复核（Requires biometric or PIN for sensitive settings changes）**：任何试图修改敏感安全设置、关闭防护开关或调整高危权限的行为均强制触发硬件级指纹/人脸或 PIN 二次核验，防止被社工诱导误触或恶意自动化模拟拆盾。
     * **强制增强型 Play Protect 扫描（Enhanced Play Protect scanning）** 与 **更严格的证书校验（Stricter certificate validation）**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：三星设备（samsung/j4lteser/j4lte）Android Recovery 界面实拍，展示含 Wipe data/factory reset 在内的底层恢复与擦除控制菜单](../assets/report_screenshots/p1_perm/techdaily-ai-9bbf6804d6_780c78f7.png)

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 中 `DeviceAdminReceiver` 声明与防卸载核心配置（Android Developers 官方技术规范）**：
  * 任何启用设备管理员能力以阻断常规卸载并接管锁屏/擦除策略的 APK，必须在清单中声明受 `android.permission.BIND_DEVICE_ADMIN` 保护的 `<receiver>` 与 `<meta-data>` 策略文件：
  ```xml
  <receiver
      android:name=".app.DeviceAdminSample$DeviceAdminSampleReceiver"
      android:label="@string/sample_device_admin"
      android:description="@string/sample_device_admin_description"
      android:permission="android.permission.BIND_DEVICE_ADMIN">
      <meta-data
          android:name="android.app.device_admin"
          android:resource="@xml/device_admin_sample" />
      <intent-filter>
          <action android:name="android.app.action.DEVICE_ADMIN_ENABLED" />
      </intent-filter>
  </receiver>
  ```
* **`device_admin_sample.xml` 高危策略声明集合**：
  ```xml
  <device-admin xmlns:android="http://schemas.android.com/apk/res/android">
      <uses-policies>
          <limit-password />
          <watch-login />
          <reset-password />
          <force-lock />
          <wipe-data />
          <expire-password />
          <encrypted-storage />
          <disable-camera />
      </uses-policies>
  </device-admin>
  ```
* **诱导激活与设备管理对抗关键 API 调用（Kotlin 示例）**：
  * 拉起系统设备管理员授权框并注入诱骗解释文案：
  ```kotlin
  val intent = Intent(DevicePolicyManager.ACTION_ADD_DEVICE_ADMIN).apply {
      putExtra(DevicePolicyManager.EXTRA_DEVICE_ADMIN, deviceAdminSample)
      putExtra(
          DevicePolicyManager.EXTRA_ADD_EXPLANATION,
          activity.getString(R.string.add_admin_extra_app_text)
      )
  }
  startActivityForResult(intent, REQUEST_CODE_ENABLE_ADMIN)
  ```
  * 激活后可通过 `DevicePolicyManager` 执行立即锁屏、设置密码失败自动擦除或静默擦除出厂设置，并在用户尝试撤销管理员时通过 `onDisableRequested()` 弹出拦截警告：
  ```kotlin
  override fun onDisableRequested(context: Context, intent: Intent): CharSequence =
      context.getString(R.string.admin_receiver_status_disable_warning)

  // 强制立即锁屏与恢复出厂擦除接口
  dpm.lockNow()
  dpm.setMaximumFailedPasswordsForWipe(deviceAdminSample, maxFailedPw)
  dpm.wipeData(0)
  ```
  * 注：Android 9（API 级别 28）起部分由普通 Device Admin 调用的管理策略已被官方标记为废弃（Deprecated），但激活状态下的防卸载机制与基础锁屏/擦除回调仍长期被在野恶意 APK 滥用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AndroidDevice Admin Anti-Uninstall Mechanics & New Android 16 Advanced Protection Sideload Block - TechDaily Security](https://techdaily.ai/blog/how-to-remove-malware-from-android)
  * [Android Enterprise Device Administration API & BIND_DEVICE_ADMIN Security Policies - Android Developers](https://developer.android.com/work/device-admin?hl=ja)
