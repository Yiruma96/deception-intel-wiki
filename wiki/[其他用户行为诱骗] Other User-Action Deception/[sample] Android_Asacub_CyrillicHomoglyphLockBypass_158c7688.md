# [sample] Android_Asacub_CyrillicHomoglyphLockBypass_158c7688（俄罗斯银行木马 Asacub 样本 Послание：RC4 加密诱导文案、西里尔/拉丁同形字与 10 秒越锁屏循环弹窗）

* **攻击类型**：Android 银行木马无障碍强迫授权与短信劫持 · 桌面图标自禁用、RC4 密文存储诱导话术、西里尔/拉丁同形字伪装系统应用及 10.04 秒越锁屏强制弹窗循环
* **活跃时间与地区**：2018 年在野样本（`MalRadar_2014_2021`） · 面向俄语区移动用户（Kaspersky Securelist 披露 `Asacub` 家族）；单样本未披露独立感染量与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`Послание`（包名 `com.recover.scan`，`targetSdk=25`，`minSdk=16`，极限精简体积 `19,210` 字节，单 `classes.dex` 无加壳、无 `.so`、无本地 HTML 资产）
  * **签名证书**：`META-INF/CERT.RSA`，随机化字段自签名证书（Subject：`Common Name: Yezl, Organizational Unit: Wsr, Organization: Oddo, Locality: Zap, State/Province: Nxvnio, Country: Ysmt`；SHA-256：`D6B495EEAE3D4EC89B0D50DE0F8C8F9096DD711F2E9ABCEEF0BBA62AB7F4AD19`）
  * **无障碍服务组件**：`com.recover.scan.DriverNuance`（系统无障碍列表显示名称 `@string/access_name` 为 `"Cистeмноe приложение"`，配置文件 `res/xml/lkpglf.xml` 完全缺失 `android:description`；`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听未限定包名）
  * **恶意家族**：`Asacub`
  * **远程 C2 接口（已去活）**：`hxxp://whyadvhot[.]com/wagaocu19eq0o0h/index[.]php`
  * **高危权限与能力**：Manifest 仅声明 `11` 项权限——`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_PHONE_STATE`、`CALL`、`INTERNET`、`RECEIVE_BOOT_COMPLETED`、`WAKE_LOCK`、`com.android.alarm.permission.SET_ALARM`
  * **SHA-256**：`158c7688877853ffedb572ccaa8aa9eff47fa379338151f486e46d8983ce1b67`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Asacub_158c7688877853ff.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿讯息应用冷启动与桌面图标即时自禁用

* **行为序列与强迫交互**：
  1. 样本以 `"Послание"`（“讯息/信件”）为桌面应用名称，诱导受害者安装仅 19KB 的极小安装包。
  2. 用户首次点击桌面图标启动 `LAUNCHER` Activity `com.recover.scan.Mine`（`android:noHistory="true"`）时，`Mine.onCreate()` 先调用 `d.d()` 完成初始化，随后立即调用 `setComponentEnabledSetting(getComponentName(), 2, 1)` 将自身入口组件禁用并执行 `finish()`，使桌面图标瞬间消失。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名称】**
> * `"Послание"`（俄语：“讯息 / 信件”）

#### 阶段 2：延时首弹与每 10.04 秒越锁屏解密拉起透明弹窗

* **行为序列与强迫交互**：
  1. Application 类 `com.recover.scan.Wrap` 在 `onCreate()` 启动 `HandlerThread`，经 `Wrap.b()` 与 `Wrap.c()` 在首次启动后延时 `50282ms`（约 50 秒）投递任务 `Wrap$3`，以规避动态沙箱的短时冷启动监测；此后 `Wrap$3.run()` 进入 `10040ms`（约 10 秒）周期的自循环（同时 `Wrap$1` 每 `1000ms` 检查并跳转 `ACTION_CHANGE_DEFAULT` 抢占默认短信应用）。
  2. 只要无障碍服务未启用（`a.a == false`），后台即拉起透明 Activity `com.recover.scan.RelativeAcute`（主题 `Theme.Translucent.NoTitleBar`，声明 `showWhenLocked="true"`、`turnScreenOn="true"`）。`RelativeAcute.onCreate()` 先后执行 `requestDismissKeyguard()`、`setShowWhenLocked(true)` 与 `setTurnScreenOn(true)` 解除锁屏遮挡并点亮屏幕，接着调用 `RelativeAcute.b()` 离线 RC4 解密硬编码字符串常量并弹出 `setCancelable(false)` 的不可取消 `AlertDialog`。
* **真实诱骗原话 / 界面文案**：

> **【RC4 解密后的越锁屏“系统故障”弹窗原文（密钥 `06cfec17a337`，混排西里尔/拉丁同形字符）】**
> * 弹窗标题：`"Cистeмнaя нeполадкa"`（“系统故障”）
> * 弹窗正文：
>   `"Для уcтраннeния прoблeмы Вaм нeобходимо включить 'Cистeмноe приложение' 1.Для этого перeйдите на стрaницу нacтрoек 2.Выберитe из cпиcкa 'Cистeмноe приложение' 3.Включитe eгo."`
>   （“为消除该问题，您需要启用‘系统应用’：1. 为此请前往设置页面；2. 从列表中选择‘系统应用’；3. 启用它。”）
> * 唯一按钮：`"Пeрeйти к настройкaм"`（“前往设置”）

#### 阶段 3：跳转无障碍列表伪装“系统应用”与 10 秒拒权死循环

* **行为序列与强迫交互**：
  1. 弹窗屏蔽了返回键与点击空白区域取消的出口，受害者只能点击唯一按钮 `"Пeрeйти к настройкaм"`。回调 `RelativeAcute$1.onClick` 触发 `RelativeAcute.c()`，从常量 `b.a` RC4 解密出跳转目标 `"android.settings.ACCESSIBILITY_SETTINGS"`，配合 `NEW_TASK | CLEAR_TASK` 直跳系统无障碍服务列表并退出自身。
  2. 在系统列表中，恶意服务仅显示为无任何用途说明（`android:description` 缺失）的 `"Cистeмноe приложение"`（“系统应用”），借此伪装成系统原生组件诱使开启。
  3. 若用户未启用服务即按返回键退出设置页，后台 `Wrap$3` 每 `10.04` 秒（配合 `Fleet` 广播与 60 秒周期 `AlarmManager` 唤醒）无限重新拉起 `RelativeAcute` 弹窗，直至授予权限为止。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装服务名称（`res/values/strings.xml` `@string/access_name`，混排同形字符）】**
> * `"Cистeмноe приложение"`（“系统应用”）

#### 阶段 4：静默接管、云控节点点击与短信凭据窃取

* **行为序列与强迫交互**：
  1. 用户开启 `"Cистeмноe приложение"` 后，`DriverNuance.onServiceConnected()` 将连接标志 `a.a` 置为 `true` 停止引导弹窗循环，随即进入静默接管状态。
  2. `DriverNuance.onAccessibilityEvent()` 根据从 C2 接口 `hxxp://whyadvhot[.]com/wagaocu19eq0o0h/index[.]php` 获取的目标过滤配置与控件 `ViewId` 列表，在指定应用内调用 `performAction(16)` 执行自动化点击（事件类型 32 命中特定包名时执行 `performGlobalAction(1)` 返回主页掩盖界面），同时依托 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS` 与默认短信抢占能力窃取银行短信验证码并外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术（APK 内无本地 HTML 覆盖层资产）。

---

### 真实样本静态逆向与代码对抗特征

* **RC4 密文混淆与跨字符集同形字双层对抗**：
  * **RC4 常量加密**：关键引导弹窗标题（`com.recover.scan.b#c`）、三步教学正文（`com.recover.scan.b#b`）及设置跳转 URI（`com.recover.scan.b#a`）均以 Base64 编码的 RC4 密文硬编码存储，运行期通过 `c.a("06cfec17a337")` 动态解密，使原始文本不直接暴露于明文字符串表中。
  * **西里尔/拉丁同形字混排**：解密后的原文 `Cистeмнaя нeполадкa`、`Cистeмноe приложение` 与 `Пeрeйти к настройкaм` 刻意交替使用拉丁字符与西里尔字符，进一步规避文本关键词规则匹配。
* **19KB 极简结构与核心代码锚点**：
  * 全包仅 `19,210` 字节、7 个 ZIP 条目、单个未加壳 `classes.dex` 与 `11` 项 Manifest 权限。
  * `com.recover.scan.Mine#onCreate` / `#a`：桌面入口冷启动自禁用并销毁。
  * `com.recover.scan.Wrap#c` / `Wrap$3#run` / `Wrap$1#run`：首启延时 `50282ms`、后续 `10040ms` 周期拉起 `RelativeAcute`；1000ms 轮询抢占默认短信应用。
  * `com.recover.scan.RelativeAcute#onCreate` / `#b` / `#c`：越锁屏透明 Activity、不可取消 `AlertDialog` 构建及 `android.settings.ACCESSIBILITY_SETTINGS` 跳转。
  * `com.recover.scan.DriverNuance#onServiceConnected` / `#onAccessibilityEvent`（配置 `res/xml/lkpglf.xml`，缺失 `android:description`）：无障碍事件监听与节点自动化执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The rise of mobile banker Asacub (Kaspersky Securelist)](https://securelist.com/the-rise-of-mobile-banker-asacub/87591/)
* **真实下载样本**：
  * **来源池**：`MalRadar_2014_2021` / `Pool03_StaticOnly`
  * **SHA-256**：`158c7688877853ffedb572ccaa8aa9eff47fa379338151f486e46d8983ce1b67`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Asacub_158c7688877853ff.apk`
  * **本地历史归档样本与静态审计路径**：[Asacub__158c768887.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__158c768887.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Asacub__158c768887/静态审计报告.md)
