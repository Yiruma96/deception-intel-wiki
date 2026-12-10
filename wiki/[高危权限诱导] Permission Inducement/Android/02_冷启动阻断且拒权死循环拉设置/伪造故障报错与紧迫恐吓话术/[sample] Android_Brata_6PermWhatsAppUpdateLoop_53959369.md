# [sample] BRATA 极简 6 权限假 WhatsApp 2.5 更新木马实样（伪 Google Inc. 签名 · 每秒轮询与 45 秒自重启死循环）

* **攻击类型**：密码框诱导（Android 假应用更新强迫开启无障碍服务 + 拒权死循环 + 实时远控与移动网银覆盖层窃密）
* **活跃时间与地区**：2019 年在野捕获（MalRadar 数据集与巴西银行业木马浪潮） · 巴西（葡萄牙语诱骗界面） · 极简权限路线仅需 6 项核心 Manifest 权限（Manifest 总声明 7 项）即可实现强硬拒权循环与远程控屏盗刷
* **涉事软件与样本**：伪装应用名 `Atualização WA 2.5`（资源 `app_store_title` 为 `Atualização Whats App v2.5`） · 包名 `com.waatt25`（`targetSdk=28`，体积 `1,110,624` 字节） · 伪造签名证书主题：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` · 恶意家族：`BRATA` · 远端目标配置 C2：`https://ps.jclapp.net/android` · 核心组件：`com.vera.MainActivity`、`com.vera.AccService`（无障碍服务，继承应用名 `Atualização WA 2.5`）、`RegisterReceiverService` · 高危权限与 API：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`、`MediaProjection`（`createVirtualDisplay`）、`dispatchGesture` · 实样 SHA-256：`5395936963df4d72b365fd30ab52a00a88f8a5f75336ba84ac8a9fc369e0f811` · 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brata_5395936963df4d72.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 WhatsApp 2.5 更新包落地与冷启动阻断

* **行为序列与强迫交互**：
  1. 样本以仿冒 WhatsApp 图标和名称「Atualização WA 2.5」（`Atualização Whats App v2.5`）诱导受害者侧载安装，并使用伪造的 `Google Inc.` 自签名证书包装身份。
  2. 唯一入口 `com.vera.MainActivity`（配置 `excludeFromRecents=true` 隐藏最近任务栏记录）冷启动加载 `res/layout/activity_main.xml`，界面仅展示仿冒图标、标题 `Atualização WA 2.5` 与一个初始不可见（`visibility="invisible"`）的 `Ativar` 按钮，无任何真实即时通讯或升级业务功能。
  3. `MainActivity.onCreate()` 立即启动后台线程调用 `MainActivity#c()`，向远端配置接口 `https://ps.jclapp.net/android` 拉取目标银行/钱包包名列表，并读取 `Settings.Secure.accessibility_enabled` 判断无障碍权限是否已开启。
* **真实诱骗原话 / 界面文案**：

> **【应用主界面与商店伪装标题原文（葡萄牙语）】**
> * 应用桌面显示名：`Atualização WA 2.5`（WA 2.5 更新）
> * 商店/列表标题（`app_store_title`）：`"Atualização Whats App v2.5"`（WhatsApp v2.5 更新）
> * 界面主按钮（`activity_main.xml`）：`"Ativar"`（激活）

#### 阶段 2：不可取消原生弹窗强迫跳转系统无障碍授权

* **行为序列与强迫交互**：
  1. 若检测到无障碍服务尚未启用，主线程立即通过 `MainActivity$a#b(Context)` 构造 `setCancelable(false)` 的原生 `AlertDialog` 阻断首屏。
  2. 该对话框不提供「取消」「跳过」或「以后再说」按钮，且屏蔽系统返回键与弹窗外点击关闭操作，仅保留唯一正向按钮 `Continuar`，并以命令式加粗文本指明下一步设置路径。
  3. 用户点击 `Continuar` 后，`MainActivity$a$1#onClick` 携带 `FLAG_ACTIVITY_NEW_TASK`（`268435456` / `32768` / `8388608`）直接拉起系统设置页 `android.settings.ACCESSIBILITY_SETTINGS`。
  4. 由于 `AccService` 未单独声明 `android:label`，系统无障碍服务列表直接继承显示应用名 `Atualização WA 2.5`，配合 `accessibility_description` 话术将全窗口读取权限包装为更新流程的必经步骤。
* **真实诱骗原话 / 界面文案**：

> **【冷启动不可取消原生弹窗原文（`MainActivity$a#b`，葡萄牙语）】**
> * 标题：`"Atenção"`（注意）
> * 正文：`"Para atualizar você precisa ativar o serviço de acessiblidade em Serviços > Atualização WA 2.5 na proxima tela."`（要更新，你需要在下一屏的「服务 > Atualização WA 2.5」中开启无障碍服务。）
> * 唯一按钮：`"Continuar"`（继续）
>
> **【系统无障碍服务列表项描述原文（`strings.xml#accessibility_description`，葡萄牙语）】**
> * `"Para continuar o processo de atualização 2.5 você deve ATIVAR."`（要继续 2.5 更新流程，你必须开启。）

#### 阶段 3：拒权后每秒轮询重弹与 45 秒自重启死循环

* **行为序列与强迫交互**：
  1. 在未授权分支中，样本同步启动 `Timer` 任务 `MainActivity$c#run`，以 `1000ms` 为周期每秒轮询检查 `Settings.Secure.accessibility_enabled` 状态。
  2. 若受害者在系统设置页拒绝授权并按返回键退回应用，主界面原先隐藏的 `Ativar` 按钮已被置为可见，点击后（`MainActivity$5$1#onClick`）立即再度弹出同一不可取消对话框。
  3. 若持续 `45 秒` 仍未完成无障碍授权，`MainActivity.a()` 置位标志并调用 `finish()` 主动销毁自身，随后在 `onDestroy()` 内触发 `postDelayed(MainActivity$2, 100L)` 执行 `startActivity(getIntent())`，在 100 毫秒内自我重启并重走冷启动弹窗逻辑，形成「重弹—自杀重启—再重弹」的持久施压闭环。
* **真实诱骗原话 / 界面文案**：同阶段 2，在拒权循环中反复重弹 `"Atenção"` / `"Para atualizar você precisa ativar o serviço de acessiblidade em Serviços > Atualização WA 2.5 na proxima tela."` / `"Continuar"`。

#### 阶段 4：假「更新成功」弹窗掩护隐藏图标并实施远控覆盖窃密

* **行为序列与强迫交互**：
  1. 一旦 `Timer` 监测到 `accessibility_enabled == 1`，样本立即发送 `ACTION_MAIN` / `CATEGORY_HOME` Intent 强制将屏幕切回手机桌面，防止受害者继续停留在设置页撤销权限；同时 `AccService#onServiceConnected()` 立即拉起后台组件与广播注册服务 `RegisterReceiverService.a(ctx)`。
  2. 随后 `MainActivity$3` 弹出第二个不可取消原生弹窗，谎称「更新已成功应用」，诱导用户点击 `Continuar` 退场；15 秒后 `MainActivity$4` 调用 `PackageManager.setComponentEnabledSetting(MainActivity, COMPONENT_ENABLED_STATE_DISABLED=2, DONT_KILL_APP=1)` 禁用桌面启动图标，消除可见卸载入口。
  3. 后台驻留后，木马依据 `https://ps.jclapp.net/android` 下发的目标银行包名列表实时监测前台应用切换，结合 `MediaProjection`（`createVirtualDisplay`）投屏截屏、`dispatchGesture` 远程手势点击以及移动网银账号密码/银行卡信息覆盖层表单实施实时盗刷与凭据窃密。
* **真实诱骗原话 / 界面文案**：

> **【获权后虚假更新完成弹窗原文（`MainActivity$b#b`，葡萄牙语）】**
> * 标题：`"Atenção"`（注意）
> * 正文：`"Atualização aplicada com sucesso."`（更新已成功应用。）
> * 唯一按钮：`"Continuar"`（继续）

![阶段 4 实景（本机实拍）：样本运行画面，深色背景隐约可见「Atualização WA 2.5」与仿 WhatsApp 标识轮廓，前景弹出白底原生 AlertDialog「Atenção / Atualização aplicada com sucesso.」及单按钮「CONTINUAR」](../../../../assets/samples/android/5395936963df_emu_step1.png)

![阶段 4 实景（同序列机制参照）：移动银行木马在监测到目标金融应用切入前台后压栈注入全屏 WebView 登录覆盖层表单（图中为另一样本实拍：Hey, Login Now / Employee ID / Next / Forgot password? 交互流转参照）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列机制参照）：移动网银木马二阶段银行卡详情采集 WebView 覆盖层（图中为同序列参照样本实拍：Enter card details / 卡组织图标 / Card number 输入框 / Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **极简权限与无加壳明文逻辑**：该样本未加壳（1 个 `classes.dex`，大小 `921,044` 字节），全部引导文案、C2 接口地址与循环控制流均以明文硬编码于 Java 类与 `res/values/strings.xml`、`res/layout/activity_main.xml` 中，仅用 7 项 Manifest 声明权限（核心高危 6 项）即具备全窗口读取、屏幕录制与远程手势控制能力。
* **关键代码与生命周期锚点**：
  * `com.vera.MainActivity#onCreate` / `com.vera.MainActivity#c`：入口判断远端配置 `https://ps.jclapp.net/android` 与 `Settings.Secure.accessibility_enabled`。
  * `com.vera.MainActivity$a#b(Context)`：构造 `setCancelable(false)`、使用 `Html.fromHtml()` 渲染加粗引导路径、仅设 `setNeutralButton("Continuar")` 的强制弹窗。
  * `com.vera.MainActivity$a$1#onClick`：拉起 `Intent("android.settings.ACCESSIBILITY_SETTINGS")`。
  * `com.vera.MainActivity$c#run` & `com.vera.MainActivity$2#run`：1000ms `Timer` 轮询、`45s` 超时 `finish()` 并在 `onDestroy` 后 `100ms` 自我重启（`startActivity(getIntent())`）。
  * `com.vera.MainActivity$4#run`：授权 15 秒后禁用 `MainActivity` 组件隐藏桌面图标；`com.vera.AccService#onServiceConnected` 绑定全局通配无障碍监听（未限定 `packageNames`）并启用远程控屏能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原始样本来源线索（记录于本地静态审计报告）：[gbhackers.com/brata-android-rat](https://gbhackers.com/brata-android-rat/)
  * 关联事件档案：[BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导]%20Credential%20Phishing/[事件]%20BanBra巴西银行木马伪装Defensor%20Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md)
* **真实下载样本**：
  * 来源池：`MalRadar_2014_2021`（本地静态审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__5395936963\静态审计报告.md`）
  * 实样 SHA-256：`5395936963df4d72b365fd30ab52a00a88f8a5f75336ba84ac8a9fc369e0f811`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brata_5395936963df4d72.apk`
  * 本地样本实存路径：[Brata__5395936963.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__5395936963.apk)
