# [sample] Asacub 银行木马伪装俄语短信应用「Пoсланиe」借全链路拉丁-西里尔同形字对抗 OCR 与 9.7 秒节流不可取消故障弹窗诱导开启无障碍服务案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、隐匿桌面入口、字符级同形字混淆与节流循环强制弹窗
* **活跃时间与地区**：2018 年（归档于 `MalRadar_2014_2021` 样本池） · 俄语区（面向俄语用户伪装系统短信应用） · 样本未加壳，APK 体积 `20,450` 字节（单一 `classes.dex` 体积 `21,104` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：`Пoсланиe` / `org.baseball.pie`（`versionCode=1`、`versionName=5.460.402`、`minSdkVersion=16`、`targetSdkVersion=25`）
  * **伪装无障碍服务名 / 服务类**：`Cистемный прoцесс` / `org.baseball.pie.MakeIntroduction`
  * **签名证书**：`Common Name: Lyzob, Organizational Unit: Dtigcf, Organization: Iia, Locality: Syxukpq, State/Province: Lxecpb, Country: Qrg`（SHA-256：`D27BBC6C8B1BCF5A6C79589C58D485BB77A5C3454F3C196EC1EA4D656C09FBA6`）
  * **恶意家族**：`Asacub`
  * **远端 C2 端点**：`http://whengoup.com/fjufyv6rc9kos8ragua4/index.php`
  * **声明高危权限（12 项）**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`READ_PHONE_STATE`、`RECEIVE_BOOT_COMPLETED`、`WAKE_LOCK`、`INTERNET`、`SET_ALARM`
  * **样本 SHA-256**：`df61a75b7cfa128d4912e5cb648cfc504a8e7b25f6c83ed19194905fef8624c8`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Asacub_df61a75b7cfa128d.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动桌面图标自隐匿与多事件唤醒调度

* **行为序列与强迫交互**：
  1. 样本以短信应用「Пoсланиe」（其中拉丁字母 `o`、`e` 混排替换西里尔字母）身份诱导安装后，用户首次点击桌面图标启动主入口 `org.baseball.pie.Feature`（声明 `MAIN/LAUNCHER` 及 `android:noHistory="true"`）。
  2. `Feature#onCreate` 不加载任何可见布局，立即依次执行三步静默操作：调用 `b.f(getApplicationContext())` 编排唤醒锁与常驻后台服务；调用 `b.a(ctx, 当前时间)` 触发弹窗调度；调用 `Feature#a()` 通过 `PackageManager.setComponentEnabledSetting(Feature, 2, 1)` 禁用自身 `LAUNCHER` 组件并调用 `finish()`，使应用图标在首启瞬间从桌面消失。
  3. 同时，样本通过 `Investment`（监听 `BOOT_COMPLETED`、`USER_PRESENT`、`PHONE_STATE`）、`FeverGround`（监听 `SMS_DELIVER`、`SMS_RECEIVED`）、`Addicted`（监听 `WAP_PUSH_DELIVER`）及 `ExplosionBeg`（`JobService`）等 7 处以上触发源持续调用 `b.f()`，确保跨重启、解锁、来电、收发短彩信场景下均能再次唤醒诱导链。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面显示名称（AndroidManifest.xml `application@android:label`）】**
> * `"Пoсланиe"`（“消息”，其中 `o`、`e` 为拉丁字母混排替换西里尔字母，首启后随 `Feature` 组件禁用而隐藏）

#### 阶段 2：后台跨应用弹窗强迫交互与全链路同形字规避

* **行为序列与强迫交互**：
  1. 后台逻辑 `org.baseball.pie.b#a(Context, long)` 先读取 `Settings.Secure.enabled_accessibility_services`，检查是否已包含 `org.baseball.pie`。若尚未获权，则通过 `b#b(Context, long)` 以 `j - a > 9709`（约 9.7 秒）作为最小节流间隔，携带标志位 `0x70000000`（含 `FLAG_ACTIVITY_NEW_TASK`）从后台跨应用拉起透明活动 `org.baseball.pie.CommonEscape`（`Theme.Translucent.NoTitleBar`）。
  2. `CommonEscape.onCreate` 调用 `CommonEscape#a()` 硬编码构建原生 `AlertDialog`，并显式调用 `setCancelable(false)` 且不提供任何负向取消/跳过按钮，仅保留单一正向确认按钮。返回键与对话框外点击均无法关闭，用户被迫只能点击“前往设置”或按 Home 键暂时退出。
  3. 弹窗标题、三步开启指引正文与按钮文案全部采用**拉丁字母（`o`/`e`/`a`/`c`/`п`/`т`）替换西里尔字母**的混合同形字编码，用以规避基于关键词与传统 OCR 的文字检测规则。
* **真实诱骗原话 / 界面文案**：

> **【原生不可取消故障恐吓弹窗标题（`org.baseball.pie.CommonEscape#a` `setTitle`）】**
> * `"Системная неполaдка"`（“系统故障”）
>
> **【原生弹窗三步分步引导正文（`org.baseball.pie.CommonEscape#a` `setMessage`）】**
> * `"Для устрaннения проблемы Вам нeoбходимо включить 'Cистемный прoцесс'\n1.Для этoго пeрeйдите на cтрaницу наcтроeк\n2.Выберите из cпиcка 'Cистемный прoцесс'\n3.Включитe егo."`（“为排除该问题，您需要开启『系统进程』：1. 为此请前往设置页；2. 从列表中选择『系统进程』；3. 将其开启。”）
>
> **【弹窗唯一正向确认按钮（`org.baseball.pie.CommonEscape#a` `setPositiveButton`）】**
> * `"Пeрейти к наcтрoйкaм"`（“前往设置”）

#### 阶段 3：跳转系统无障碍设置页与缺失描述的伪装诱导

* **行为序列与强迫交互**：
  1. 用户点击唯一的「前往设置」按钮后，触发 `CommonEscape$1.onClick` 调用 `CommonEscape.b()`，通过 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")` 叠加 `addFlags(268435456)` 跳转至系统无障碍设置页面，并立即调用 `finish()` 销毁弹窗载体（使用户回退时无法直接返回弹窗，也不叠加悬浮遮罩）。
  2. 在系统无障碍服务列表中，服务 `org.baseball.pie.MakeIntroduction` 展示为同形字冒充系统组件的 `Cистемный прoцесс`。由于其无障碍配置文件 `res/xml/zvyfvfp.xml` 刻意未声明 `android:description`，列表页不展示任何能力用途说明，使用户无法知晓该服务具备读取全屏窗口内容（`canRetrieveWindowContent="true"`）的高危权限。
  3. 若用户未开启服务直接离开设置页，下次设备触发开机、亮屏解锁、来电、收到短信/彩信或 `JobService` 调度时，`b#b` 在满足 9,709 ms 节流条件后会再次弹出相同的「Системная неполaдка」不可取消对话框，直至成功开启无障碍权限才终止重弹。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装服务名（`AndroidManifest.xml` `service@android:label`）】**
> * `"Cистемный прoцесс"`（“系统进程”；`res/xml/zvyfvfp.xml` 缺失 `android:description`，列表说明为空白）

#### 阶段 4：获权后自动点击授权确认、强制退栈与后台窃密收割

* **行为序列与强迫交互**：
  1. 一旦用户手动开启 `Cистемный прoцесс`，`MakeIntroduction#onServiceConnected()` 立即回调 `b.f()`，拉起 `Staff`、`MorselLawyer`、`ExplosionBeg` 等常驻组件并持有 `PowerManager` 唤醒锁（Tag 为 `Husband`）。
  2. 当样本执行发短信等敏感操作（`b.a(String, String, PendingIntent)`）前调用 `MakeIntroduction.a(true)` 置位静态标志后，`onAccessibilityEvent` 会递归遍历当前窗口节点，匹配 `android:id/button1`、`right_button`、`restricted_action`、`action_button`、`com.android.settings:id/action_button`、`com.android.settings:id/restricted_action` 以及俄语确认关键词白名单，自动调用 `performAction(16)`（`ACTION_CLICK`）静默代点确认授权或发送弹窗。
  3. 同时，若前台窗口包名命中内置受保护/监控包名列表，`MakeIntroduction` 直接执行 `performGlobalAction(2)`（`GLOBAL_ACTION_BACK`）强制退出目标界面，并由 `Wriggle`、`FeverGround`、`MorselLawyer` 配合远端 `http://whengoup.com/fjufyv6rc9kos8ragua4/index.php` 开展短信拦截、转发与通讯录窃取（远端具体指令内容静态不可还原）。
* **真实诱骗原话 / 界面文案**：

> **【获权后无障碍自动点击确认关键词白名单（`org.baseball.pie.MakeIntroduction` 静态字段 `a`）】**
> * `"да"` / `"ок"` / `"подтвердить"` / `"разрешить"` / `"отправить"` / `"активировать"`（“是 / 确定 / 确认 / 允许 / 发送 / 激活”）

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 隐藏入口、伪装短信组件与无障碍服务声明**：

```xml
<application android:label="Пoсланиe" ...>
  <!-- 首次启动即自我禁用并 finish()，实现桌面图标隐身 -->
  <activity android:name="org.baseball.pie.Feature" android:noHistory="true">
    <intent-filter>
      <action android:name="android.intent.action.MAIN"/>
      <category android:name="android.intent.category.LAUNCHER"/>
    </intent-filter>
  </activity>
  <!-- 透明弹窗 Activity，无 LAUNCHER 入口，仅由后台 FLAG_ACTIVITY_NEW_TASK 拉起 -->
  <activity android:name="org.baseball.pie.CommonEscape"/>
  <!-- 无障碍服务名采用拉丁/西里尔同形字混排冒充“系统进程” -->
  <service android:label="Cистемный прoцесс"
           android:name="org.baseball.pie.MakeIntroduction"
           android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">
    <meta-data android:name="android.accessibilityservice" android:resource="@7F030000"/>
    <intent-filter>
      <action android:name="android.accessibilityservice.AccessibilityService"/>
    </intent-filter>
  </service>
</application>
```

* **`res/xml/zvyfvfp.xml` 无障碍配置（刻意省去 `android:description` 隐藏权限说明）**：

```xml
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:accessibilityEventTypes="0x00400820"
    android:accessibilityFeedbackType="0xFFFFFFFF"
    android:notificationTimeout="100"
    android:accessibilityFlags="0x00000011"
    android:canRetrieveWindowContent="true"/>
```

* **关键 DEX 代码锚点与对抗机制**：
  * **同形字全链路混淆**：`CommonEscape#a` 中未使用 `strings.xml`，直接硬编码拉丁字母 `o`/`e`/`a`/`c` 替换西里尔字母的俄语引导文案（如 `Пoсланиe`、`Cистемный прoцесс`、`Системная неполaдка`、`нeoбходимо`、`cтрaницу наcтроeк`、`Включитe`、`Пeрейти к наcтрoйкaм`），规避关键字匹配与常规 OCR。
  * **9.7 秒节流后台重弹**：`org.baseball.pie.b#a(Context, long)` 与 `b#b(Context, long)` 通过 `b#h(Context)` 轮询 `Settings.Secure.enabled_accessibility_services`，未含 `org.baseball.pie` 且距上次弹窗大于 `9709` ms 时即重新拉起 `CommonEscape`。
  * **自动点击与强退**：`org.baseball.pie.MakeIntroduction#onAccessibilityEvent` 与 `MakeIntroduction#a(AccessibilityNodeInfo)` 支持按 `restricted_action`、`action_button`、`button1`、`right_button` 及关键词列表自动触发 `performAction(16)`，并对特定包名触发 `performGlobalAction(2)`（`BACK`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The rise of mobile banker Asacub (Securelist / Kaspersky)](https://securelist.com/the-rise-of-mobile-banker-asacub/87591/)
* **真实下载样本**：
  * 样本 SHA-256：`df61a75b7cfa128d4912e5cb648cfc504a8e7b25f6c83ed19194905fef8624c8`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Asacub_df61a75b7cfa128d.apk`
