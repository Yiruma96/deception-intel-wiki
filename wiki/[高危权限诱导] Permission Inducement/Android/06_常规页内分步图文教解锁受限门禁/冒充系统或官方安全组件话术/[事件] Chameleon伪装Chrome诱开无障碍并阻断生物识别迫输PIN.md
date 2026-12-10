# [事件] Chameleon伪装Chrome诱开无障碍并阻断生物识别迫输PIN

* **攻击类型**：移动银行木马与设备接管（Device Takeover, DTO / Account Takeover, ATO） · 钓鱼侧载分发 × 受限设置图文引导开启无障碍 × 阻断生物识别强制回退 PIN 码窃密 × 覆盖层凭据注入
* **活跃时间与地区**：2023 年 1 月首次在野出现（早期集中针对澳大利亚与波兰）；2023 年 12 月披露的新变种将攻击目标扩展至英国、意大利等欧洲地区。
* **涉事软件与样本**：
  * **恶意家族**：Chameleon（常通过 Zombinder 分发器以两阶段载荷形式投放，早期常与 Hook 木马同源分发）
  * **伪装应用**：Google Chrome（`Chrome`）、澳大利亚税务局（Australian Taxation Office, ATO）、波兰主流银行应用；关联本地实样外壳伪装为 `DirtyMeets`（交友诱饵）及高等数学计算器前端，并在 Manifest 声明 `GmailNew`、`Facebook`、`Chrome`、`Youtube`、`Play` 等 21 个大厂桌面入口
  * **报告披露样本与包名**：
    * `Chrome`（包名 `Z72645c414ce232f45.Z35aad4dde2ff09b48`，SHA-256：`2211c48a4ace970e0a9b3da75ac246bd9abaaaf4f0806ec32401589856ea2434`）
    * `Chrome`（包名 `com.busy.lady`，SHA-256：`0a6ffd4163cd96d7d262be5ae7fa5cfc3affbea822d122c0803379d78431e5f6`）
  * **关联本地实测样本**：
    * 包名 `com.because.toe`（`minSdk=16`，`targetSdk=26`，大小 `3,629,925` 字节，SHA-256：`15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d`，签名证书为 AOSP 测试公钥 `CN=Android, Email=android@android.com`）
    * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Chameleon_155697571719_15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Chameleon_15569757171999c1.apk`
  * **高危权限与系统组件**：`BIND_ACCESSIBILITY_SERVICE`（无障碍服务，本地实样组件 `cb8f0fc53340b`）、`BIND_DEVICE_ADMIN`（设备管理器，本地实样组件 `c31f33d270b03`）、通知监听服务（Notification Listener）、`PACKAGE_USAGE_STATS`（应用使用情况权限）、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、通话控制、悬浮窗及按键记录等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装引流与两阶段侧载投放

* **行为序列与强迫交互**：
  1. 攻击者搭建钓鱼页面将木马伪装为合法应用（早期针对澳大利亚与波兰用户冒充澳大利亚税务局 ATO 及当地银行应用，2023 年底新变种在英国、意大利等地重点冒充 `Google Chrome` 浏览器），并借助合法 CDN 链接进行分发。
  2. 投放链路结合更新后的 `Zombinder` 分发器采用两阶段载荷机制：诱导用户下载并运行外层诱饵安装包后，通过 Android `PackageInstaller` 的 `SESSION_API` 在端侧安装释放内层 Chameleon 恶意载荷。
  3. 在本地捕获的同家族实样（`com.because.toe`）中，应用主桌面名称伪装为交友应用 `DirtyMeets`，同时内置高等数学计算器 Web 前端作为静态掩护，并在 `AndroidManifest.xml` 中注册了多达 21 个伪造主流应用（含 `GmailNew`、`Facebook`、`Chrome`、`Youtube`、`Play`）的桌面启动入口，启动后在主界面退回系统桌面并隐蔽触发内部伪装 Activity 跳转。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼分发页及伪装安装包在英国、意大利等地以 `Google Chrome` 浏览器更新或下载作为诱饵；早期在澳大利亚和波兰则冒充澳大利亚税务局（ATO）及当地银行客户端引导用户下载安装。

![阶段 1 实景（本机实拍）：Chameleon 实样 155697571719 运行时 UTG 截图，主入口启动后停留在系统桌面并依次尝试跳转 GmailNew、Facebook、Chrome、Youtube、Play 等 21 个伪装入口](../../../../assets/samples/android/155697571719_utg_storyboard.png)

#### 阶段 2：检测 Android 13 受限设置与 HTML 图文诱开无障碍

* **行为序列与强迫交互**：
  1. 恶意应用安装后向远端 C2 服务器注册，当收到 C2 下发的 `"android_13"` 指令时，检查本地系统版本（`Build.VERSION.SDK_INT >= 33`）及 `"restrict_opened"` 状态标志，判断是否处于 Android 13+ 侧载应用的“受限设置（Restricted Settings）”拦截状态。
  2. 一旦确认设备存在 Android 13 受限设置，木马立即启动带 `"action": "restriction"` 参数的 Activity，在界面加载一张定制的 HTML 图文操作指引页面。
  3. 该 HTML 页面分步骤图文引导受害者手动前往系统设置解除受限设置限制，并进一步诱导其为恶意应用开启 Android 无障碍服务（Accessibility Service），从而为后续按键记录、自动解锁与设备接管获取最高交互权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 确认设备存在 Android 13 受限设置后，木马加载定制 HTML 网页，向受害者分步展示手动解除受限限制并开启无障碍服务的操作指引（"guiding users through a manual step-by-step process to enable the Accessibility Service on Android 13 and higher"）。

#### 阶段 3：主动阻断生物识别认证，迫使回退输入 PIN 码

* **行为序列与强迫交互**：
  1. 获取无障碍权限后，C2 向木马下发 `"interrupt_biometric"` 指令，激活 `interruptBiometric` 方法。
  2. 木马通过 `KeyguardManager.isKeyguardSecure()` 及屏幕状态变量实时监测设备锁屏状态，同时遍历无障碍窗口节点树，检查当前界面是否已存在图形锁（`"lockPatternView"`）、PIN 码输入框（`"pinEntry"`）或密码输入框（`"passwordEntry"`）。
  3. 当系统或目标应用弹出指纹/人脸生物识别认证弹窗、且尚未进入标准密码输入界面时，木马利用 `AccessibilityEvent` 执行界面操作，强制中断并打断生物识别认证流程，迫使系统从指纹/人脸回退至传统锁屏验证（PIN 码、密码或图形解锁）。
  4. 由于生物识别特征无法被第三方应用直接读取，攻击者通过这种强制降级手段逼迫受害者手动输入 PIN 码或密码，并同步利用无障碍键盘记录（Keylogger）捕获明文解锁凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方主动弹出的额外诱导文字，强迫交互通过无障碍事件打断系统生物识别弹窗、迫使用户面对系统原生 PIN/密码输入界面完成。

#### 阶段 4：前景任务调度与 HTML 覆盖层注入（ATO/DTO）

* **行为序列与强迫交互**：
  1. 2023 年底新变种新增基于 `AlarmManager` 的周期性任务调度机制（每 60 秒轮询唤醒），结合新指令 `"inejction_type"` [原文如此] 动态切换目标应用探测通道：当无障碍服务开启且策略为 `"a11y"` 时，直接通过无障碍监听前台应用并拉起 `"Injection"` 注入 Activity 覆盖目标银行或加密应用；若无障碍被关闭或指令切换为 `"usagestats"`，则自动降级调用 Android 应用使用情况统计接口（UsageStats，适配 API 23 及以上）获取当前前台包名并触发覆盖层注入。
  2. 受害者在目标银行/金融应用或同家族 WebView 覆盖层（如本地实测 Chameleon 变种 `b8ea74902684` 中的高仿登录表单）中输入账号、口令及卡密信息后，数据被立即回传至 C2 服务器。
  3. 获取锁屏 PIN 码与银行凭据后，攻击者可利用无障碍远程操作配合木马内置 SOCKS 代理在受害者设备本地执行自动解锁与设备接管（DTO），同时借助短信/通知拦截、通话控制与防卸载/禁止关机机制掩盖盗刷痕迹。
* **真实诱骗原话 / 界面文案**：

> **【本机实测 Chameleon 同家族覆盖层实景（`b8ea74902684`）】**
> * `"Hey, Login Now"`（嘿，立即登录）
> * `"Employee ID"` / `"Next"` / `"Forgot password?"`（员工 ID / 下一步 / 忘记密码？）

![阶段 4 实景（报告原图）：ThreatFabric 总结的 Chameleon Android 银行木马全能力矩阵，涵盖钓鱼分发、短信/Push拦截、覆盖层/按键记录、无障碍远程操控、SOCKS 代理与防卸载机制](../../../../assets/report_screenshots/p2_cred/www-threatfabric-com-59f7637e18_117f2bf6.png)

![阶段 4 实景（本机实拍）：Chameleon 实样 b8ea74902684 运行期 WebView 覆盖登录页实拍（显示 "Hey, Login Now"、"Employee ID"、"Next" 与 "Forgot password?" 表单）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

1. **Android 13 受限设置探测与 HTML 引导拉起逻辑（ThreatFabric 逆向）**：
   * 当服务端指令 `"android_13"` 为真、系统为 Android 13+（`Build.VERSION.SDK_INT >= 33`）且尚未完成 `"restrict_opened"` 标记时，跳转至内置 HTML 操作指引 Activity：
```java
if (!class.devicebuild() && (class2.commandlist("android_13", Boolean.valueOf(true)) && Build.VERSION.SDK_INT >= 33 && !class2.commandlist("restrict_opened", Boolean.FALSE))
{
    this.startActivity(new Intent(this, class0).putExtra("action", "restriction"));
}
```

2. **生物识别阻断与强制回退 PIN 码逻辑（ThreatFabric 逆向）**：
   * `interruptBiometric` 结合 `KeyguardManager.isKeyguardSecure()` 与无障碍根节点视图查找，确认未处于 `"lockPatternView"`、`"pinEntry"` 或 `"passwordEntry"` 状态时通过无障碍动作强行切回传统口令认证：
```java
public final void interruptBiometric(AccessibilityEvent accessibilityEvent0) {
    if (accessibilityEvent0.getPackageName() != null) {
        if (bCBFNOgmB2372b7065b5f58f8f9f.screenstatus != 1 && (KeyguardManager != null && (KeyguardManager.isKeyguardSecure()))) {
            if (getInstance.findViewByContainsID(getInstance.getRootInActiveWindow(), "lockPatternView") != null) {
                return;
            }
            if (getInstance.findViewByContainsID(getInstance.getRootInActiveWindow(), "pinEntry") != null) {
                return;
            }
            if (getInstance.findViewByContainsID(getInstance.getRootInActiveWindow(), "passwordEntry") != null) {
                return;
            }
        }
```

3. **AlarmManager 调度与 `a11y` / `usagestats` 双模式前景覆盖注入（ThreatFabric 逆向）**：
   * 通过 `AlarmManager` 每 60 秒循环唤醒，在无障碍服务被关闭或下发 `"usagestats"` 策略时自动切换至 `UsageStats` 获取前台包名并启动覆盖层：
```java
public final void run() {
    ((AlarmManager)class.this.getApplicationContext().getSystemService("alarm")).set(0, System.currentTimeMillis() + 60000L, PendingIntent.getBroadcast(class.this.getApplicationContext(), 5333, new Intent(class.this.getApplicationContext(), class2.class), 0xC000000));
    if (!class.accessibility_enabled(class2.class) || (class.list("inejction_type", "a11y").equals("usagestats"))) {
        if (class.usage_stats()) {
    String s = class.this.currentActivity();
            if ((class.commandlist("injection", Boolean.TRUE)) && (class.config(s)) && !false) {
                new Handler(Looper.getMainLooper()).post(new Runnable() {
    @Override
                    public final void run() {
                    ActivityThread.startActivity(new Intent(ActivityThread, class2.class).putExtra("app", this.val$lastPackage).addFlags(0x10000000).addFlags(0x8000));
                }
```

4. **本地实样 `com.because.toe`（`15569757`）静态解包与对抗特征**：
   * **多入口伪装与合法资产混杂**：主桌面名伪装为 `DirtyMeets`，同时声明 21 个 Launcher Activity（冒充 `GmailNew`、`Facebook`、`Chrome`、`Youtube`、`Play` 等主流应用）；包内塞入 120 份 HTML/Lottie 资产（包含 `assets/keyboard.html` 高等数学计算器界面，提供 `Basic Math / Pre-Algebra / Algebra / Calculus` 菜单，以及 `assets/history_loading.json`）稀释恶意特征，并通过 `dynamic_dex_loader` 隐藏核心载荷。
   * **三联特权组件与未加壳明文特征**：APK 含 1 个未加壳 DEX（`1,252,384` 字节），类名采用十六进制随机混淆（如 `cb8f0fc53340b`、`c31f33d270b03`），同时注册无障碍服务（无 label）、设备管理器与通知监听服务，声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES` 等高危权限，使用 AOSP 公开测试密钥 `CN=Android, Email=android@android.com` 签名。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Android Banking Trojan Chameleon can now bypass any Biometric Authentication](https://www.threatfabric.com/blogs/android-banking-trojan-chameleon-is-back-in-action)
* **真实下载样本**：
  * `Chameleon`（包名 `com.because.toe`，SHA-256：`15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d`）：
    * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Chameleon_155697571719_15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.zip`
    * 样本总库解包 APK：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Chameleon_15569757171999c1.apk`
    * 本地样本剖析：[samples/[sample] Chameleon_com.because.toe_15569757.md](../../../../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/Android%E4%B8%8EWeb/%5Bsample%5D%20Chameleon_com.because.toe_15569757.md)
