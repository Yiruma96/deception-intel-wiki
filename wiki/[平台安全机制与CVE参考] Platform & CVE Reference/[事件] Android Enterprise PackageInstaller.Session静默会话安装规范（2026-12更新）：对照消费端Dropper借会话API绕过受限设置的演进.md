# [事件] Android Enterprise PackageInstaller.Session静默会话安装规范（2026-12更新）：对照消费端Dropper借会话API绕过受限设置的演进

* **攻击类型**：高危安装与权限拆盾诱导 · 消费端两阶段 Dropper 仿效 Android Enterprise `PackageInstaller.Session` 会话式安装 API 绕过 Android 13+「受限设置（Restricted Settings）」封锁
* **活跃时间与地区**：2026-12（Android Enterprise《专用设备实战宝典》更新于 2026-12-01；`PackageInstaller.Session` 免交互安装能力支持 Android 6.0 / API 23+ 完全受管设备及 Android 9.0 / API 28+ 关联次要用户与工作资料）· 全球 · 涉及官方设备政策控制器（DPC）静默安装规范与消费端银行木马释放器（Dropper）绕过演进对照（原文为官方开发规范与已知消费端对抗模式对照档案，未披露特定单一事件发案统计）
* **涉事软件与样本**：官方规范涉及接口与组件为 `android.content.pm.PackageInstaller`、`PackageInstaller.Session`（`createSession` / `openSession` / `openWrite` / `commit`）、`PackageInstaller.SessionParams.MODE_FULL_INSTALL`、`DevicePolicyManager`（`setKeepUninstalledPackages` / `installExistingPackage` / `setDelegatedScopes` / `addPersistentPreferredActivity` / `addUserRestriction`）、示例管理员组件 `com.example.dpc/.MyDeviceAdminReceiver` 及示例包名 `com.example.android.myapp`、`com.example.tools.kept_app_assist`；消费端对抗中典型两阶段释放器家族包括 `SecuriDropper`、`Zombinder` 等；涉及高危权限为 `REQUEST_INSTALL_PACKAGES`（允许安装未知应用）及二阶段释放后索取的无障碍服务（Accessibility Service）与通知监听权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传统直接侧载受阻与两阶段投毒拆分

* **行为序列与强迫交互**：
  1. 自 Android 13 起，系统对直接通过浏览器、即时通讯工具或文件管理器点击 APK 安装的消费端侧载应用强制施加「受限设置（Restricted Settings）」保护，默认封锁其无障碍服务与通知监听等高敏权限开关，迫使用户前往应用信息页手动解锁，大幅增加了木马劝诱成本。
  2. 为规避这一硬拦截，消费端恶意软件开发者将单包架构拆分为轻量级 **Dropper 外壳**与**内嵌二阶段 Payload（银行木马/远控木马）**，Payload 通常加密或打包隐藏在 Dropper 的 `res/raw` 或 `assets` 资源目录中。
  3. Dropper 自身在落地初期不直接申请无障碍服务或敏感监控权限，以伪装应用或更新器形态进入终端，降低安全拦截与用户戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导授予「允许安装未知应用」权限（拆盾前置）

* **行为序列与强迫交互**：
  1. Dropper 启动后以假冒浏览器、Play 服务、核心插件更新或组件安装为由，引导用户前往系统设置开启 `REQUEST_INSTALL_PACKAGES`（「允许来自此来源的应用 / 允许安装未知应用」）权限。
  2. 一旦用户开启该权限，Dropper 即具备代表用户发起应用安装会话的能力（对照企业场景：在 Android Enterprise 完全受管设备下，DPC 管理员无需用户交互即可完成静默安装，而在消费端非 DPC 环境下仍需借系统会话安装界面引导用户确认）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（原档案归纳其常用借口为假冒浏览器、Play 服务或核心插件更新提示，前置引导开启「允许安装未知应用」）。

#### 阶段 3：调用 `PackageInstaller.Session` 会话式 API 释放二阶段木马

* **行为序列与强迫交互**：
  1. Dropper 解密内部嵌入的 APK 资源后，仿效正规应用商店及 Android Enterprise 专用设备规范，通过 `context.packageManager.packageInstaller` 创建 `PackageInstaller.SessionParams(MODE_FULL_INSTALL)` 并调用 `createSession()` 与 `openSession()`。
  2. 随后调用 `session.openWrite("apk", 0, -1)` 将内存/资源流（如 `res/raw` 或内部存储中的二阶段 APK 二进制流）写入会话流并关闭 I/O 流，再构造 `PendingIntent` 作为状态接收器（`statusReceiver`）调用 `session.commit(statusReceiver)` 提交安装请求。
  3. 借由部分系统/版本对基于 `PackageInstaller.Session` 会话式安装器来源的判定差异，Dropper 将二阶段银行木马伪装成由“会话安装器”正常安装的应用（部分消费端 Dropper 如 `SecuriDropper`、`Zombinder` 即采用此类路径规避 Android 13+ 受限设置限制），诱导用户单次确认安装弹窗后，释放出的二阶段 Payload 即可直接绕过受限设置封锁。
  4. （官方企业场景机制对照）在企业完全受管设备（`Device Owner` 模式，Android 6.0+）或受管次要用户/工作资料（Android 9.0+）中，DPC 管理员执行同一套 `session.commit(statusReceiver)` 流程时，**无需任何用户交互或批准（不触发 `STATUS_PENDING_USER_ACTION`）** 即可直接完成静默安装，仅向设备用户展示“该应用已由其管理员安装或更新”的系统通知；此外企业管理员还可通过 `PackageInstaller.uninstall()` 静默卸载应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：二阶段木马获权与端侧持久控制

* **行为序列与强迫交互**：
  1. 绕过受限设置封锁后，二阶段银行木马启动并直接将用户导流至无障碍服务与通知监听授权界面，不再触发 Android 13+“处于受限制的设置状态”灰色拦截框。
  2. 对比企业专用设备（Dedicated Devices）的官方接管能力，若攻击者进一步诱骗或利用工程/ADB 手段将恶意应用置为 Device Owner（`adb shell dpm set-device-owner`），还可配合 `addPersistentPreferredActivity()` 劫持 `CATEGORY_HOME` 主屏幕启动器，并下发 `DISALLOW_FACTORY_RESET`、`DISALLOW_SAFE_BOOT`、`DISALLOW_MOUNT_PHYSICAL_MEDIA`、`DISALLOW_ADJUST_VOLUME`、`DISALLOW_ADD_USER`、`DISALLOW_SYSTEM_ERROR_DIALOGS` 等用户限制实现终端锁死与异常对话框隐藏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`PackageInstaller.Session` 会话式安装标准实现（源自 Android Enterprise《专用设备实战宝典》Kotlin & Java 官方示例）**：
  * 核心特征为从本地 `res/raw` 或文件存储读取 APK 流，通过 `createSession` → `openSession` → `openWrite` → `commit` 完成安装队列提交（消费端 Dropper 高度复用该 API 范式读取加密/内嵌 APK 资产）：
  ```kotlin
  // First, create a package installer session.
  val packageInstaller = context.packageManager.packageInstaller
  val params = PackageInstaller.SessionParams(
      PackageInstaller.SessionParams.MODE_FULL_INSTALL
  )
  val sessionId = packageInstaller.createSession(params)
  val session = packageInstaller.openSession(sessionId)

  // Add the APK binary to the session. The APK is included in our app binary
  // and is read from res/raw but file storage is a more typical location.
  // The I/O streams can't be open when installation begins.
  session.openWrite("apk", 0, -1).use { output ->
      getContext().resources.openRawResource(R.raw.app).use { input ->
          input.copyTo(output, 2048)
      }
  }

  // Create a status receiver to report progress of the installation.
  val intent = Intent(context, activity.javaClass)
  intent.action = "com.android.example.APK_INSTALLATION_ACTION"
  val pendingIntent = PendingIntent.getActivity(context, 0, intent, 0)
  val statusReceiver = pendingIntent.intentSender

  // Start the installation. Because we're an admin of a fully managed device,
  // there isn't any user interaction.
  session.commit(statusReceiver)
  ```
  ```java
  PackageInstaller packageInstaller = context.getPackageManager().getPackageInstaller();
  PackageInstaller.SessionParams params = new PackageInstaller.SessionParams(
      PackageInstaller.SessionParams.MODE_FULL_INSTALL
  );
  int sessionId = packageInstaller.createSession(params);
  PackageInstaller.Session session = packageInstaller.openSession(sessionId);

  try (
      OutputStream output = session.openWrite("apk", 0, -1);
      InputStream input = getContext().getResources().openRawResource(R.raw.app);
  ) {
      byte[] buffer = new byte[2048];
      int n;
      while ((n = input.read(buffer)) >= 0) {
          output.write(buffer, 0, n);
      }
  }

  Intent intent = new Intent(context, getActivity().getClass());
  intent.setAction("com.android.example.APK_INSTALLATION_ACTION");
  PendingIntent pendingIntent = PendingIntent.getActivity(context, 0, intent, 0);
  IntentSender statusReceiver = pendingIntent.getIntentSender();
  session.commit(statusReceiver);
  ```
* **受管设备高危锁定与委派接口对照（官方 DPC 能力边界）**：
  * **状态码差异**：企业完全受管设备管理员提交会话后直接由 `EXTRA_STATUS` 返回安装结果，**不会收到 `STATUS_PENDING_USER_ACTION`**；消费端应用提交则会收到 `STATUS_PENDING_USER_ACTION` 唤起用户确认框。
  * **委托范围扩展**：管理员可通过 `DevicePolicyManager.setDelegatedScopes(adminName, delegatePackageName, listOf(DevicePolicyManager.DELEGATION_KEEP_UNINSTALLED_PACKAGES))` 将缓存保留与安装权限委派给第三方辅助应用（触发 `ACTION_APPLICATION_DELEGATION_SCOPES_CHANGED` 广播），配合 `setKeepUninstalledPackages()` 与 `installExistingPackage()` 保留并重装本地缓存 APK。
  * **专用设备强锁定与主屏幕劫持能力**：
    * 通过 `DevicePolicyManager.addPersistentPreferredActivity()` 绑定 `ACTION_MAIN` + `CATEGORY_HOME` + `CATEGORY_DEFAULT` 接管系统桌面；
    * 通过 `dpm.addUserRestriction()` 批量下发 `DISALLOW_FACTORY_RESET`（禁恢复出厂）、`DISALLOW_SAFE_BOOT`（禁安全模式）、`DISALLOW_MOUNT_PHYSICAL_MEDIA`（禁外接存储）、`DISALLOW_ADJUST_VOLUME`（禁调音量）、`DISALLOW_ADD_USER`（禁添用户）及 `DISALLOW_SYSTEM_ERROR_DIALOGS`（API 28+ 隐藏系统崩溃/ANR 弹窗并静默重启）；
    * 通过 `WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON` 与 `Settings.Global.STAY_ON_WHILE_PLUGGED_IN` 保持屏幕常亮不休眠。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [专用设备实战宝典 | Android Enterprise](https://developer.android.com/work/dpc/dedicated-devices/cookbook?hl=zh-cn)
