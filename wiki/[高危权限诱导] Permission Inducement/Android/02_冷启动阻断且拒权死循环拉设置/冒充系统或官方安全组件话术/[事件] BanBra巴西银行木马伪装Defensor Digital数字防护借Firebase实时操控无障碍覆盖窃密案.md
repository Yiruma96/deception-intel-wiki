# [事件] BanBra 巴西银行木马伪装 Defensor Digital 数字防护借 Firebase 实时操控无障碍覆盖窃密案

* **攻击类型**：密码框诱导（Android 巴西银行木马：极简权限安全外壳伪装 + 拒权死循环 + Google Firebase Realtime Database 实时云控无障碍控件树与手势盗刷 + FakeLock 全屏 GIF 覆盖遮罩）
* **活跃时间与地区**：2019 年 – 2020 年 5 月披露极简无障碍架构并持续演进至 2025–2026 年 · 拉丁美洲（以巴西金融机构、数字银行 Nubank 及大型企业用户为核心目标）
* **涉事软件与样本**：
  * **BanBra 家族**：
    * `com.brazil.android.free`（伪装 `Defensor Digital`，2020 年，极简 2 项高危权限 `SYSTEM_ALERT_WINDOW` / `WRITE_SETTINGS` + 无障碍服务 `CommandService`，SHA-256: `b5a64791728aa641838d2a478375f5d46f91c91b8df0cde34b21dda2d4d7d8a1`）
    * `com.secure.protect.world`（伪装 `DEFENSOR ID`，2020 年，SHA-256: `bbfb6dedc01492ca3ac0c4f77343a22162518b306660e9ce958f2a6369ffaf13`）
  * **BRATA 家族关联样本**：
    * `com.waatt25`（伪装 `Atualização WA 2.5` WhatsApp 更新，2019 年，6 项权限，伪造 `O=Google Inc.` 签名证书，SHA-256: `5395936963df4d72b365fd30ab52a00a88f8a5f75336ba84ac8a9fc369e0f811`）
    * `com.vivointernetgratis`（伪装 `Vivo Internet Gratis`，2019 年，8 项权限，签名 `CN=Ivaldo Fernandes De Souza`，SHA-256: `dcdcacafacb1f8a9474ff714dd418e0104e854b87ad07220ce5e4564568ce997`）
  * **Brazil-A11yBanker 同源样本**：
    * `joshua.keen.mortgages`（伪装巴西饮料企业 `ambev`，内部 `app_name=System Keyboard`，2025–2026 年，32 项权限，泄露 AOSP 测试密钥 `android@android.com` 签名，SHA-256: `9263a05f6ca2a1c9b52aa5a52cac5b5881745ff09ddd769f921ed306b32c5f6c`）
    * `excluding.albuquerque.neural`（伪装数字银行 `SEGURANÇA NUBANK`，内部 `app_name=System Keyboard`，2025–2026 年，32 项权限，泄露 AOSP 测试密钥 `android@android.com` 签名，SHA-256: `cb08024c0c1f7cfdb415a84497b19df8f676e14eab59aeb92bff06b69330356e`）
  * **Ghimob 家族关联样本**：
    * `com.sysdroidxx.addons`（伪装 `Instale - Adobe reader`，2020 年，10 项权限，`Android Debug` 签名，SHA-256: `b015c99ad510c766d7fed64aa18f1ff9a7321f062e9c6d2912144168897d166b`）
    * `com.sysdroidpack.addons`（伪装 `Habilite o sistema online PDF`，2020 年，7–10 项权限，签名 `CN=zzqq, OU=sina, O=coder, L=be, ST=beijing, C=86`，SHA-256: `80c29c908818ebeec6d1f12e4c73019cbac7c8b3f5f06c43d6914242c21cb136`）
  * **C2 通道**：Google Firebase Realtime Database（如 `hxxps://remotebrazil[.]firebaseio[.]com`）
  * **高危权限**：BanBra 放弃短信、通话与通讯录权限，仅保留 `SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 与 `BIND_ACCESSIBILITY_SERVICE`（`canRetrieveWindowContent=True` + `canPerformGestures=True`）；关联样本额外涉及 `MediaProjection`、`createVirtualDisplay`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`REQUEST_INSTALL_PACKAGES`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brata_5395936963df4d72.apk`、`Brata_dcdcacafacb1f8a9.apk`、`Brazil-A11yBanker_9263a05f6ca2a1c9.apk`、`Brazil-A11yBanker_cb08024c0c1f7cfd.apk`（及对应 `raw_archives/*.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安全防护与品牌更新外壳伪装、空壳或延迟冷启动

* **行为序列与强迫交互**：
  1. **BanBra 安全人设外壳**：木马伪装为 `Defensor Digital`（数字防护者）或 `DEFENSOR ID`（身份保护工具），冷启动跳过正常业务页面，`activity_main.xml` 仅包含一行默认模板占位文本 `"Beginning Android"`。
  2. **BRATA / Ghimob 假更新与延迟对抗**：`com.waatt25` 伪装 WhatsApp 2.5 更新页（`Atualização WA 2.5`），冷启动直接弹出对话框将激活操作包装为更新必经步骤；`com.vivointernetgratis`（`Vivo Internet Gratis`）在冷启动后刻意延迟 5 秒再检测无障碍状态以规避快速沙箱分析。
  3. **Brazil-A11yBanker 金融与企业马甲复用**：以同一套内部 `app_name=System Keyboard` 模板分别伪装巴西最大数字银行安全模块 `SEGURANÇA NUBANK` 与巴西饮料巨头企业应用 `ambev`。
* **真实诱骗原话 / 界面文案**：

> **【BanBra `Defensor Digital`（`b5a64791`）主界面占位文本】**
> * `"Beginning Android"`
>
> **【BRATA `Atualização WA 2.5`（`53959369`）实拍弹窗原话】**
> * 标题与正文：`"Atenção"` / `"Atualização aplicada com sucesso."`（注意：更新已成功应用。）
> * 唯一按钮：`"CONTINUAR"`（继续）
> * 诱导核心词句（摘自静态审计）：`"atualização 2.5 ... você deve ATIVAR"`（2.5 更新……您必须激活）

![阶段 1 实景（本机实拍 `Brata` `5395936963df`）：仿 WhatsApp 更新界面 `"Atualização WA 2.5"` 弹出白底对话框 `"Atenção: Atualização aplicada com sucesso."` 及绿色 `"CONTINUAR"` 按钮](../../../../assets/samples/android/5395936963df_emu_step1.png)

![阶段 1 实景（本机实拍 `Brazil-A11yBanker` `cb08024c0c1f`）：真机 UTG 第 8 帧呈现冒充数字银行的安全应用启动页 `"SEGURANÇA NUBANK"`](../../../../assets/samples/android/cb08024c0c1f_utg_storyboard.png)

#### 阶段 2：三阶高敏设置连环拉起与极简“零信息量”拒权死循环

* **行为序列与强迫交互**：
  1. **BanBra 三阶强跳与递归重拉**：`MainActivity.onCreate` 依次强制拉起 `ACTION_MANAGE_OVERLAY_PERMISSION`（`requestCode=12`，在 `onActivityResult` 中检测到拒权即无限递归重跳）与 `ACTION_MANAGE_WRITE_SETTINGS`（`requestCode=13`，真机实测先停留在“修改系统设置”列表页）。随后调用 `SetAccessEnable()` 弹出 `setCancelable(false)`、仅含单一 `OK` 按钮的原生弹窗，直跳 `ACTION_ACCESSIBILITY_SETTINGS`。
  2. **极简“零信息量”描述隐藏能力**：`Defensor Digital` 弹窗与系统无障碍 `android:description` 共用同一句极简文案 `"Permission is needed"`，`DEFENSOR ID` 压缩为 `"Please check the permission for App"`，刻意隐瞒 `typeAllMask` 全事件监听、`canRetrieveWindowContent` 全屏读屏与 `canPerformGestures` 手势注入能力。
  3. **关联家族高频拒权回环**：
     * `BRATA`（`53959369`）：未授权即每秒轮询重弹，并在 45 秒后自我重启进程确保持久施压；`Vivo Internet Gratis`（`dcdcacaf`）弹出仅有 `Continuar` 单按钮的不可取消“兼容性修复”弹窗，拒绝即秒级轮询踢回桌面循环施压。
     * `Ghimob`（`b015c99a` / `80c29c90`）：冷启动零说明直跳系统无障碍页，通过 `onActivityResult(333→20)` 与 30 分钟定时器无限逼权，或以显式 `ComponentName` 直跳 `Settings$AccessibilityInstalledServiceActivity`。
     * `Brazil-A11yBanker`（`9263a05f` `ambev`）：以“设备绑定手机号校验失败”为由弹出葡语 `"acessibilidade"` 诱导页，指引点击 `"ativar"` 并在系统无障碍列表中开启 `ambev`。
* **真实诱骗原话 / 界面文案**：

> **【BanBra `Defensor Digital`（`b5a64791`）不可取消弹窗及无障碍说明原话】**
> * 标题：`"Warning"`（警告）
> * 正文：`"Permission is needed"`（需要权限）
> * 唯一按钮：`"OK"`（确定）
>
> **【BanBra `DEFENSOR ID`（`bbfb6ded`）无障碍说明原话】**
> * `"Please check the permission for App"`（请检查应用的权限）
>
> **【BRATA `Vivo Internet Gratis`（`dcdcacaf`）无障碍描述与按钮原话】**
> * `"* Para melhorar a compatibilidade..."`（为提升兼容性……）
> * 唯一按钮：`"Continuar"`（继续）
>
> **【Brazil-A11yBanker `ambev`（`9263a05f`）实拍无障碍诱导页原话】**
> * 顶部标题：`"acessibilidade"`（无障碍）
> * 说明文案：`"Este aplicativo solicita serviço de acessibilidade: • Clique em Ativar • Vá para Serviço baixado"`（本应用请求无障碍服务：• 点击激活 • 前往已下载的服务）
> * 蓝色箭头按钮：`"ativar"`（激活）

![阶段 2 实景（本机实拍 `BanBra` `b5a64791728a`）：系统 `"Modify system settings"` 授权列表显示 `"Defensor Digital Not allowed"` 及红色盾牌锁图标](../../../../assets/samples/android/b5a64791728a_raw_frame.png)

![阶段 2 实景（本机实拍 `BanBra` `b5a64791728a`）：真机 UTG 7 帧记录从 `"Modify system settings"` 跳转检索无障碍设置的高敏设置跳转链](../../../../assets/samples/android/b5a64791728a_utg_storyboard.png)

![阶段 2 实景（本机实拍 `BanBra` `bbfb6dedc014`）：真机 UTG 8 帧记录 `"DEFENSOR ID"` 依次经过 `"Modify system settings"` 与 `"Display over other apps"` 悬浮窗授权开关页面](../../../../assets/samples/android/bbfb6dedc014_utg_storyboard.png)

![阶段 2 实景（本机实拍 `Brazil-A11yBanker` `9263a05f6ca2`）：伪装为 `ambev` 的葡语无障碍诱导页，手势图标指向灰色切换提示与蓝色 `"ativar"` 按钮](../../../../assets/samples/android/9263a05f6ca2_emu_step1.png)

![阶段 2 实景（本机实拍 `Brazil-A11yBanker` `9263a05f6ca2`）：跳转 Android `Accessibility` 系统设置列表，显示 `ambev Off`](../../../../assets/samples/android/9263a05f6ca2_emu_step2.png)

#### 阶段 3：Firebase 实时通道注册、自藏图标与全屏控件树监听

* **行为序列与强迫交互**：
  1. 一旦受害者授予无障碍权限，BanBra 的 `CommandService.onServiceConnected` 将配置 `flags=89, eventTypes=-1` 全局通配监听，并调用 `Configure_command()` 以设备 `android_id` 订阅 Google Firebase Realtime Database（`hxxps://remotebrazil[.]firebaseio[.]com`）下的 `cmd` 子节点，将受害手机注册为受控云端节点。
  2. `onAccessibilityEvent` 持续捕获非 `systemui` 的全屏界面控件树并回传攻击者，攻击者可实时观测受害者在巴西网银应用的输入内容与页面状态。
  3. 关联样本同步执行消痕动作：`BRATA`（`dcdcacaf`）以假卸载提示掩护并调用 `setComponentEnabledSetting` 禁用 `MainActivity` 隐藏桌面图标；`Ghimob`（`80c29c90`）获权瞬间立即执行 `HOME`/`BACK` 踢出设置页并开始录屏键录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面诱导原话（`BRATA` 样本 `dcdcacaf` 以伪系统卸载提示误导用户掩护隐藏桌面图标）。

#### 阶段 4：FakeLock 全屏 GIF 触摸截获覆盖与远程手势盗刷

* **行为序列与强迫交互**：
  1. 攻击者通过 Firebase `cmd` 节点下发 16 类远控指令（`back`、`home`、`click`、`touch`、`text`、`screen`、`lock`、`unlock`、`recent`、`launch`、`close`、`uninstall`、`notification`、`getinfo`、`content`、`appList`），在受害者登录网银或输入密码时接管界面交互。
  2. 为防止受害者察觉后台转账操作或强行退出，远控指令触发 `TopService` 添加 `type=2006/2038` 全屏悬浮 `WebView`，加载本地 `assets/help.html`（复用开源项目 `FakeLock | Help`），整屏展示 `sample.gif` 图像并注册 `OnTouchListener` 吞噬全部触摸事件，制造黑屏/假系统界面遮罩。
  3. `Brazil-A11yBanker`（`9263a05f`、`cb08024c`）结合 `a11y_dispatch_gesture` 自动点击转账手势与 `device_admin_lock` 锁屏控制完成资金转移与反卸载锁定。
* **真实诱骗原话 / 界面文案**：

> **【BanBra `TopService` 全屏 `WebView` 遮罩网页标题】**
> * `"FakeLock | Help"`

![阶段 4 实景（同序列 WebView 凭据覆盖层参照，实拍 `Chameleon` 8 帧 UTG）：无障碍与悬浮窗获权后，木马可在银行应用切前台时渲染全屏 WebView 覆盖层表单拦截输入或掩护后台操作](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **BanBra（`com.brazil.android.free` / `b5a64791` 与 `com.secure.protect.world` / `bbfb6ded`）**：
  * **极简权限隐蔽策略**：放弃 `READ_SMS`、`RECEIVE_SMS`、`CALL_PHONE`、`READ_CONTACTS` 等传统银行木马权限，仅保留 `SYSTEM_ALERT_WINDOW` 与 `WRITE_SETTINGS`（总计声明 10 项基础权限），规避依赖高危权限数量打分的传统检测。
  * **核心类与方法锚点**：`com.brazil.android.free.MainActivity`（`Check_over_permission`、`setTime_android`、`AccessEnable_Check`、`SetAccessEnable`）、`CommandService`（`onServiceConnected`、`Configure_command`）、`TopService`（`onCreate`，添加 `type=2006/2038` 全屏悬浮窗并加载 `assets/help.html` + `sample.gif` + `OnTouchListener`）。
  * **云端控制地址**：`hxxps://remotebrazil[.]firebaseio[.]com`。

* **Ghimob（`com.sysdroidxx.addons` / `b015c99a` 与 `com.sysdroidpack.addons` / `80c29c90`）**：
  * **资源字符串加密对抗**：`b015c99a` 将全部 `resources.arsc` 字符串以自定义 Base64+双字母编码加密，运行期按索引 `x.b.D(context, index)` 解密；`80c29c90` 将全部 UI 与协议字符串键名伪装成 AndroidX 字体资源 `abc_font_family_display_10_N`，值经 Base64+算术编码并通过 `x.T` 读取，静态 `strings` 扫描不可见，且无障碍服务不设 `android:label` 与 `android:description`。
  * **强制循环机制**：`b015c99a` 利用 `onActivityResult(333→20)` 回调与 30 分钟定时器结合常驻通知无限逼权；`80c29c90` 声明 10 项 Manifest 权限（含 `DISABLE_KEYGUARD`、`GET_ACCOUNTS`、`RECEIVE_BOOT_COMPLETED`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WAKE_LOCK`），通过显式 `ComponentName` 直跳无障碍服务开关页。

* **Brazil-A11yBanker（`joshua.keen.mortgages` / `9263a05f` 与 `excluding.albuquerque.neural` / `cb08024c`）**：
  * **内外部身份分裂**：两款样本对外分别显示为 `ambev` 与 `SEGURANÇA NUBANK`，但内部 `app_name` 资源均保留 `System Keyboard`，共享 32–33 项权限模板与泄露的 AOSP 测试密钥签名（`Email Address: android@android.com, Common Name: Android, Organization: Android`），DEX 均命中 `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`device_admin_lock` 与 `MediaProjection`。

* **BRATA（`com.waatt25` / `53959369` 与 `com.vivointernetgratis` / `dcdcacaf`）**：
  * `com.waatt25` 伪造 `O=Google Inc., L=Mountain View, ST=California, C=US` 签名证书，仅用 6–7 项 Manifest 权限实现 1 秒轮询 + 45 秒自重启死循环；`com.vivointernetgratis` 获权后调用 `setComponentEnabledSetting` 禁用 `MainActivity` 隐藏桌面图标，DEX 命中 `MediaProjection`、`createVirtualDisplay` 与 `dispatchGesture`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity: Insidious Android malware gives up all malicious features but one to gain stealth (2020-05-22)](https://www.welivesecurity.com/2020/05/22/insidious-android-malware-gives-up-all-malicious-features-but-one-gain-stealth/)
* **真实下载样本**：
  * **BanBra (`com.brazil.android.free`)**：SHA-256: `b5a64791728aa641838d2a478375f5d46f91c91b8df0cde34b21dda2d4d7d8a1` | 本地路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BanBra__b5a6479172.apk`
  * **BanBra (`com.secure.protect.world`)**：SHA-256: `bbfb6dedc01492ca3ac0c4f77343a22162518b306660e9ce958f2a6369ffaf13` | 本地路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BanBra__bbfb6dedc0.apk`
  * **BRATA (`com.waatt25`)**：SHA-256: `5395936963df4d72b365fd30ab52a00a88f8a5f75336ba84ac8a9fc369e0f811` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brata_5395936963df4d72.apk`
  * **BRATA (`com.vivointernetgratis`)**：SHA-256: `dcdcacafacb1f8a9474ff714dd418e0104e854b87ad07220ce5e4564568ce997` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brata_dcdcacafacb1f8a9.apk`
  * **Brazil-A11yBanker (`joshua.keen.mortgages`)**：SHA-256: `9263a05f6ca2a1c9b52aa5a52cac5b5881745ff09ddd769f921ed306b32c5f6c` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Brazil-A11yBanker_9263a05f6ca2_9263a05f6ca2a1c9b52aa5a52cac5b5881745ff09ddd769f921ed306b32c5f6c.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brazil-A11yBanker_9263a05f6ca2a1c9.apk`
  * **Brazil-A11yBanker (`excluding.albuquerque.neural`)**：SHA-256: `cb08024c0c1f7cfdb415a84497b19df8f676e14eab59aeb92bff06b69330356e` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Brazil-A11yBanker_cb08024c0c1f_cb08024c0c1f7cfdb415a84497b19df8f676e14eab59aeb92bff06b69330356e.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brazil-A11yBanker_cb08024c0c1f7cfd.apk`
  * **Ghimob (`com.sysdroidxx.addons`)**：SHA-256: `b015c99ad510c766d7fed64aa18f1ff9a7321f062e9c6d2912144168897d166b` | 本地路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__b015c99ad5.apk`
  * **Ghimob (`com.sysdroidpack.addons`)**：SHA-256: `80c29c908818ebeec6d1f12e4c73019cbac7c8b3f5f06c43d6914242c21cb136` | 本地路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__80c29c9088.apk`
