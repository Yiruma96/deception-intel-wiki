# [sample] Android DoubleLocker 三重身份伪装（Flash/GMS/默认桌面）无障碍自授权与改 PIN 锁机勒索木马实样（79e602a0）

* **攻击类型**：无障碍自授权勒索与锁屏凭据劫持（三重品牌与系统组件身份错配 + 100ms 半透明悬浮窗死循环强迫开权 + 无障碍自动化代点系统授权与反卸载 + 随机篡改锁屏 PIN 勒索）
* **活跃时间与地区**：2017 年 · 欧洲为主（ESET 2017 年 10 月披露的银行木马代码基演化勒索分支） · 单包实样取证
* **涉事软件与样本**：伪装应用桌面名「`Adobe Flash Player`」、无障碍服务名「`Google Play services`」、HOME 入口名「`Android default launcher`」 · 包名 `owd.qusutsqfdo.mbpepvxhxly` · 目标版本 `SDK 16` · 恶意家族 `DoubleLocker` · 签名证书 Subject `Common Name: Putwk Wmonsckt, Organizational Unit: Zdagtbdix, Organization: Cpvmqb, Locality: Iepmcs, State/Province: Tppqwgfcw, Country: US`（随机自签证书） · 声明 19 项（Manifest 实测 21 项）权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` · 无障碍服务类 `.lIllIIIllLlllIIIllIIlllLIlllIllIllIllLllIIILllIllllllIII` · 体积 `368,272` 字节 · SHA-256 `79e602a062d05fbb1409afc16e6d41ac0645576b2b5c1899dc93e6852c30a71f` · 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/DoubleLocker_79e602a062d05fbb.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：三重品牌伪装诱装与冷启动无界面拉起服务

* **行为序列与强迫交互**：
  1. 样本在单一 APK 内构造了三套彼此割裂的身份：桌面 `LAUNCHER` 入口名为「`Adobe Flash Player`」（`@string/app_name`）、系统无障碍服务名称与描述均写为「`Google Play services`」（`@string/acs_desc`）、`HOME` 类别 Activity 名为「`Android default launcher`」（`@string/launcher_desc`，设为 `excludeFromRecents` + 全屏 + `FLAG_SHOW_WHEN_LOCKED | FLAG_DISMISS_KEYGUARD`）。
  2. 用户点击桌面「`Adobe Flash Player`」图标后，入口 Activity `LlIIllllllLlllIlLIlllIllLlIllIlllIIlIIlIlIllIIIIlIIlIlll.onCreate` 不展示任何业务界面，直接强制开启 Wi-Fi（`setWifiEnabled(true)`）、反射开启移动数据网络、拉起两个后台服务后立即调用 `finish()` 退出；在权限审查阶段则以 `Adobe Flash Player` 名义索要电话（`Phone`）、通讯录（`Contacts`）与文件媒体（`Files and media`）访问权。
* **真实诱骗原话 / 界面文案**：

> **【三套割裂伪装身份标识（`res/values/strings.xml`）】**
> * `"Adobe Flash Player"`（桌面入口 `@string/app_name`）
> * `"Google Play services"`（无障碍服务 `@string/acs_desc`）
> * `"Android default launcher"`（HOME 入口 `@string/launcher_desc`）

![阶段 1 实景（本机实拍）：点击 Adobe Flash Player 后呈现的安卓运行时权限审查界面，顶部显示红色 Flash 图标与“Choose what to allow Adobe Flash Player to access”，列出 Phone、Contacts、Files and media 权限开关及 Cancel / Continue 按钮](../../../../assets/samples/android/79e602a062d0_emu_step1.png)

#### 阶段 2：100ms 悬浮窗遮罩死循环逼迫开启无障碍服务

* **行为序列与强迫交互**：
  1. 与教导用户进入设置页的木马不同，全 DEX 未包含 `ACTION_ACCESSIBILITY_SETTINGS` 或 `APPLICATION_DETAILS_SETTINGS` 跳转 URI。样本直接通过 `s.onClick()` 调用 `WindowManager.addView`（`type=2010 TYPE_PHONE`，`dimAmount=0.65`）在屏幕上叠加半透明压暗引导悬浮窗（布局 `2130903041`，正文由 `Html.fromHtml(a[0])` 渲染，标题 `a[1]`，附唯一确认按钮 `E`）。
  2. 定时器 `C`（延迟 `1000ms`、周期 `100ms`）与异常路径定时器 `z`（`1000ms` 周期）高频重建悬浮窗，且遮罩无取消或跳过控件；同时广播接收器 `F.onReceive()` 监听拦截返回事件并直接调用 `performGlobalAction(2)`（`GLOBAL_ACTION_BACK`）顶回用户操作，逼迫用户在系统无障碍列表中启用名为「`Google Play services`」的服务项。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装名称与说明（`res/values/strings.xml`）】**
> * `"Google Play services"`（Google Play 服务——注：悬浮窗遮罩富文本正文 `a[0]`/`a[1]` 与按钮 `E` 文案位于类 `s`/`E` 的 XOR 字符串表中，原文尚未解码）

#### 阶段 3：无障碍自动化代点系统授权与反卸载阻断

* **行为序列与强迫交互**：
  1. 无障碍服务 `.lIllIIIllLlllIIIllIIlllLIlllIllIllIllLllIIILllIllllllIII` 在 `onServiceConnected()` 设置 `flags=91`（含 `RETRIEVE_INTERACTIVE_WINDOWS` 与 `FILTER_KEY_EVENTS`）与 `eventTypes=-1` 全局监听。
  2. `onAccessibilityEvent(TYPE_WINDOW_STATE_CHANGED)` 调用 `getRootInActiveWindow()` 按当前窗口类名自动分派处理：`com.android.packageinstaller.permission.ui.GrantPermissionsActivity`（权限授予）、`com.android.settings.DeviceAdminAdd`（设备管理员激活）、`com.android.internal.app.ResolverActivity`（默认桌面选择）、`com.android.phone.MobileNetworkSettings` 及 `com.android.packageinstaller.UninstallerActivity`（卸载确认）。
  3. 服务直接定位 `android:id/button1`、`android:id/button_always`、`com.android.settings:id/action_button` 与 `android:id/cancel_button` 等控件节点并执行 `performAction(16)` 自动点击，代用户完成设备管理器提权、默认桌面接管与卸载拦截；命中目标窗口后还会调用 `setComponentEnabledSetting` 禁用自身启动器组件隐藏桌面图标，随后拉起 `MAIN+HOME` 并执行 `performGlobalAction(1)` 退回桌面掩人耳目。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的具体弹窗文本（服务内部以静默检索系统控件 ID 并执行自动化点击为主）。

#### 阶段 4：随机重置设备锁屏 PIN 码实施勒索

* **行为序列与强迫交互**：
  1. 当伪装为 `Android default launcher` 的 HOME Activity `IlllIllIlIIlllllIlllllIIllIllIIIIllIlllllLllllLIILLIIIIl` 被激活为默认桌面，或木马进入 `f.onPostExecute()` 收割阶段时，在 `SDK < 24` 设备上直接调用 `resetPassword()` 将设备锁屏密码强制篡改为随机密码，并调用 `disableKeyguard()` 锁死设备实施勒索。
  2. 完成锁机控制后，还可执行 `removeActiveAdmin` 并跳转 `ACTION_APPLICATION_DETAILS_SETTINGS` 应用详情页干扰正常排查或诱导后续操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段勒索界面具体文案。

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列锁屏口令/凭据诱导参照流程（画面实景：多帧展示系统权限复核、旧版兼容弹窗以及挂锁图标配 Choose passphrase / Repeat passphrase 口令输入页）](../../../../assets/samples/android/4e0bcfc83f8a_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **基础包体与全量 XOR 字符串混淆**：未加壳单 DEX（`284,928` 字节），类名高度随机化，内部字符串与配置表采用 XOR 字节异或（密钥 `12, 46, 67, 51, 73`）混淆；签名证书为随机伪造主体信息（`CN=Putwk Wmonsckt, O=Cpvmqb`）。
* **双入口组件与图标隐藏**：
  * `LAUNCHER` 类别 Activity `owd.qusutsqfdo.mbpepvxhxly.LlIIllllllLlllIlLIlllIllLlIllIlllIIlIIlIlIllIIIIlIIlIlll`（`Adobe Flash Player`）冷启动拉起服务后即 `finish()`；
  * `HOME` 类别 Activity `owd.qusutsqfdo.mbpepvxhxly.IlllIllIlIIlllllIlllllIIllIllIIIIllIlllllLllllLIILLIIIIl`（`Android default launcher`）声明 `excludeFromRecents`+全屏+锁屏显示标志位；
  * 无障碍命中窗口后通过 `setComponentEnabledSetting(..., DISABLED)` 关闭启动器图标。
* **高频悬浮遮罩与无障碍自动化点击核心**：
  * 悬浮窗：`WindowManager.addView(type=2010 TYPE_PHONE, dimAmount=0.65)` 加载布局 `2130903041`，配合 `C(1000ms, 100ms)` 与 `z(1000ms, 1000ms)` 定时器循环重建；
  * 自动化点击目标表（XOR 解密后 `c[]` 字符串表）：`GrantPermissionsActivity`、`DeviceAdminAdd`、`ResolverActivity`、`MobileNetworkSettings`、`UninstallerActivity` 及控件 `android:id/button1`、`android:id/button_always`、`com.android.settings:id/action_button`、`android:id/cancel_button`；
  * 关键代码锚点：`s.onClick`、`F.onReceive`、`lIllIIIllLlllIIIllIIlllLIlllIllIllIllLllIIILllIllllllIII#onServiceConnected` / `onAccessibilityEvent`、`f#onPostExecute`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DoubleLocker: innovative Android malware (ESET WeLiveSecurity)](https://www.welivesecurity.com/2017/10/13/doublelocker-innovative-android-malware/)
* **真实下载样本**：
  * 样本家族：`DoubleLocker`（`MalRadar_2014_2021` 样本池）
  * 完整 SHA-256：`79e602a062d05fbb1409afc16e6d41ac0645576b2b5c1899dc93e6852c30a71f`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/DoubleLocker_79e602a062d05fbb.apk`
  * 本地分析归档路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/DoubleLocker__79e602a062.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/DoubleLocker__79e602a062/静态审计报告.md`
