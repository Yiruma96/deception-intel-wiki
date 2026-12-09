# [sample] Android_Asacub_FakeDeleteToasts_78sLoop_4FieldHomoglyph_eabc604f（Asacub 银行木马「СМС - Послaние」假自毁 Toast 与 78 秒延迟死循环弹窗及四字段同形字混排实样）

* **攻击类型**：移动银行木马 / 安卓无障碍服务滥用与默认短信劫持（冷启动假自毁心理麻痹 + 78 秒延迟后台 10 秒周期不可取消弹窗胁迫 + 全链路西里尔/拉丁同形字混排）
* **活跃时间与地区**：2018 年样本（来源池：`MalRadar_2014_2021`；面向俄语区用户投递，关联 Kaspersky Securelist 2018 年披露的 Asacub 移动银行木马家族活动）；原文未单独披露本单一实样的具体发案数与涉案金额
* **涉事软件与样本**：伪装应用显示名 `СМС - Послaние`（仿俄语「短信 - 消息」）；包名 `com.petty.account`（`targetSdk=25`，单 DEX 文件 `21,452` 字节，无商业加壳）；签名证书主题 `CN=Rza, OU=Vmxzkpg, O=Plco, L=Duf, ST=Qlwvft, C=Ubc`；恶意家族 `Asacub`；伪装无障碍服务 `com.petty.account.PushStable`（列表服务名 `Ocнoвнoй процecс`，配置 `res/xml/wyzqy.xml` 省略 `android:description`）；静态核验 C2 URL `hxxp://myownbehap[.]com/i7ux8p8nhfvt/index[.]php`；高危权限与原语：静态清单实测列 15 项权限（原概要口径统计为 12 项），涵盖 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`BROADCAST_SMS`、`READ_CONTACTS`、`READ_PHONE_STATE`、`CALL_PHONE`，DEX 内命中 `a11y_find_by_id`、`a11y_global_action`、`default_sms_change` 与 `AccessibilityNodeInfo`；SHA-256 `eabc604fe6b5943187c12b8635755c303c450f718cc0c8e561df22a27264f101`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Asacub_eabc604fe6b59431.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动「假自毁」Toast 掩护与桌面图标自禁用

* **行为序列与强迫交互**：
  1. 样本主事件归档关联短信/彩信钓鱼诱装（`[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密`）。受害者首次点击桌面图标启动透明入口组件 `com.petty.account.Broccoli`（`Theme.Translucent.NoTitleBar`）。
  2. `Broccoli.onCreate()` 首先通过 `d.e()` 启动 `Clash`/`Fragrant` 后台服务，随后在屏幕上连续弹出 3 条硬编码俄语 Toast，制造「图片加载失败、应用正在自行删除并已删除」的故障假象，整个过程无任何取消或跳过入口。
  3. 紧接着 `Broccoli.b()` 调用 `PackageManager.setComponentEnabledSetting(a(), 2, 1)` 将自身 `LAUNCHER` 组件禁用并 `finish()`，使桌面及应用抽屉中的 `СМС - Послaние` 图标立刻消失，以此麻痹受害者并切断其对后续弹窗的因果联想。
* **真实诱骗原话 / 界面文案**：

> **【冷启动三连假自毁 Toast（Java 硬编码，含西里尔/拉丁同形字）】**
> * `"К сожалению изобрaжeние не может быть отoбражeно."`（很遗憾，图片无法显示。）
> * `"Удаляем приложeниe..."`（正在删除应用……）
> * `"Приложeниe удaлeнo!"`（应用已删除！）

#### 阶段 2：78 秒潜伏延迟与每 10 秒无限重弹「系统故障」教学弹窗

* **行为序列与强迫交互**：
  1. 后台 `com.petty.account.Fragrant`（`IntentService`）在 `onHandleIntent` 调用 `a()`，首次运行时向 `SharedPreferences("Reproduce")` 写入激活时间戳 `t = now + 78210ms`（约 78.2 秒），在静默期结束后检查 `Settings.Secure.enabled_accessibility_services` 是否已包含 `com.petty.account`。
  2. `Fragrant.a()` 的 `finally` 块每轮执行 `sleep(350ms)`（`d.a(350)`）并调用 `d.d()` 自我重启形成常驻循环；当检测尚未获得无障碍授权时，`d.b(Context, long)` 以 `9951ms`（约 10 秒）为节流周期持续拉起 `com.petty.account.OffsetUser`（`FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TOP`）。
  3. `OffsetUser.onCreate()` 构建原生 `AlertDialog` 并调用 `setCancelable(false)`，既无取消、稍后再说或关闭按钮，也屏蔽返回键退出，仅提供唯一正向按钮诱导受害者前往系统设置开启伪装为「主进程」的无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【不可取消的原生系统故障诱导弹窗（Java 硬编码，含西里尔/拉丁同形字）】**
> * 弹窗标题：`"Cиcтeмная неполадкa"`（系统故障）
> * 弹窗正文：`"Для устраннения прoблемы Вам нeобходимо включить 'Ocнoвнoй процecс'\n1.Для этого перейдитe нa cтрaницу наcтроек\n2.Выберите из спиcка 'Ocнoвнoй процecс'\n3.Включите его."`（为解决该问题，您需要启用「主进程」：1. 为此请前往设置页面；2. 从列表中选择「主进程」；3. 将其启用。）
> * 唯一按钮：`"Перeйти к нacтрoйкам"`（前往设置）

#### 阶段 3：跳转系统无障碍列表与空描述同形字身份伪装

* **行为序列与强迫交互**：
  1. 受害者点击唯一按钮 `"Перeйти к нacтрoйкам"` 后，触发 `OffsetUser$1.onClick` 调用 `OffsetUser.a()`，直接发起 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(FLAG_ACTIVITY_NEW_TASK))` 并执行 `finish()`，应用自身不提供任何透明说明页或独立悬浮教学窗。
  2. 在系统无障碍服务列表中，该服务条目 `com.petty.account.PushStable` 的 `android:label` 伪装为 `"Ocнoвнoй процecс"`（模仿俄语系统术语「Основной процесс / 主进程」），而配置文件 `res/xml/wyzqy.xml` 完全省略 `android:description`，导致系统列表说明栏呈空白状态，隐藏其全局读取窗口内容的能力。
  3. 若受害者未开启服务直接返回或退出设置页，常驻循环中的 `Fragrant` 将在约 10 秒后再次全屏弹出同一「系统故障」对话框，形成强制拒权逼迫回环，无任何良性降级路径。
* **真实诱骗原话 / 界面文案**：

> **【桌面与系统无障碍列表伪装标识（AndroidManifest.xml）】**
> * 应用桌面显示名：`"СМС - Послaние"`（短信 - 消息）
> * 无障碍服务列表项名：`"Ocнoвнoй процecс"`（主进程；描述栏为空）

#### 阶段 4：自点击完成授权、防撤权回环与短信及通讯录窃密

* **行为序列与强迫交互**：
  1. 一旦受害者在列表开启服务，系统回调 `com.petty.account.PushStable.onServiceConnected()` 并立刻通过 `d.e()` 拉起后台主业务。
  2. `PushStable.onAccessibilityEvent()` 在收到 `TYPE_WINDOW_STATE_CHANGED` 或 `TYPE_WINDOW_CONTENT_CHANGED` 后遍历 `AccessibilityNodeInfo` 控件树，自动匹配系统对话框与受限设置确认节点（`android:id/button1`、`android:id/right_button`、`android:id/restricted_action`、`android:id/action_button`、`com.android.settings:id/action_button`、`com.android.settings:id/restricted_action`）以及确认按钮文本（`да` / `ок` / `подтвердить` / `разрешить` / `отправить` / `активировать`），调用 `performAction(16)` 自动点击确认完成自授权（通过 `b` 标志控制）。
  3. 对远端 C2 `hxxp://myownbehap[.]com/i7ux8p8nhfvt/index[.]php` 下发的受控包名列表（`e.b`）命中界面（如杀毒软件或系统设置卸载/撤权页），`PushStable` 持续执行 `performGlobalAction(2)`（`GLOBAL_ACTION_BACK`）强制退回以阻止受害者撤销无障碍权限或卸载应用，同时依托 `default_sms_change` 与短信/联系人/通话权限拦截银行验证码并回传 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的新增诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键入口与强迫弹窗代码锚点**：
  * `com.petty.account.Broccoli#onCreate` / `Broccoli#b`：冷启动连弹 3 条硬编码 Toast 后调用 `setComponentEnabledSetting(..., 2, 1)` 禁用桌面图标。
  * `com.petty.account.Fragrant#a` 与 `com.petty.account.d#b(android.content.Context, long)`：借助 `SharedPreferences("Reproduce").t = 78210 + now` 实现 78.2 秒延时唤醒以规避短时动态沙箱（典型单样本沙箱运行时间 ≤ 60 秒），再以 `9951ms` 节流配合 `finally` 块自重启实现约 10 秒死循环重弹。
  * `com.petty.account.OffsetUser#onCreate` / `OffsetUser#a`：硬编码构建 `setCancelable(false)` 的单按钮 `AlertDialog` 并直接跳转 `android.settings.ACCESSIBILITY_SETTINGS`。
  * `com.petty.account.PushStable#onServiceConnected` / `onAccessibilityEvent` / `PushStable#a(AccessibilityNodeInfo)`：配置无限定 `packageNames` 的全局读屏（`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`），自动点击系统确认节点并对 C2 下发包名列表执行 `GLOBAL_ACTION_BACK`。
* **全链路 4 字段跨脚本同形字混淆**：在应用显示名（`СМС - Послaние`）、无障碍服务名（`Ocнoвнoй процecс`）、弹窗标题（`Cиcтeмная неполадкa`）与正文（`Для устраннения прoблемы...`）中混排拉丁字母 `o`/`c`/`e`/`a`/`p` 替换西里尔字母，规避纯俄语关键字静态规则；同时 `res/xml/wyzqy.xml` 省略 `android:description`，使系统列表用途说明留白。
* **静态结构与证据边界说明**：全包为 `19KB` 级未加壳单 `classes.dex`（`21,452` 字节），无商业壳特征，无 `WebView`、无本地或远端 HTML 覆盖层资产；静态逆向明确证实短信/联系人/通话权限全链路、单一 C2 域名及无障碍服务节点读取与跳转逻辑，静态资产中未包含金融应用覆盖层 HTML 页面，故本单包实样侧重无障碍自授权持久化与短信验证码窃密载体分析。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The rise of mobile banker Asacub (Kaspersky Securelist)](https://securelist.com/the-rise-of-mobile-banker-asacub/87591/)
* **真实下载样本**：
  * `Asacub`（`com.petty.account` / `СМС - Послaние`）：本地 `MalRadar_2014_2021` 实样 SHA-256 `eabc604fe6b5943187c12b8635755c303c450f718cc0c8e561df22a27264f101`（样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Asacub_eabc604fe6b59431.apk`；本地归档备份：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Asacub__eabc604fe6.apk`）
