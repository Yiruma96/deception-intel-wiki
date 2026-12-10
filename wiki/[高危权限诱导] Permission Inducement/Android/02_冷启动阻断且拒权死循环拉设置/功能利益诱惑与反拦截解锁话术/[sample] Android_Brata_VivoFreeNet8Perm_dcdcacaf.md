# [sample] BRATA 8 权限假 Vivo 免费上网木马实样（5 秒延迟单按钮逼权 · 假卸载提示藏图标）

* **攻击类型**：密码框诱导（Android 假运营商福利应用强迫开启无障碍服务 + 伪卸载隐匿图标 + 远控与网银覆盖层窃密）
* **活跃时间与地区**：2019 年在野捕获（MalRadar 数据集与巴西银行业木马浪潮） · 巴西（葡萄牙语诱骗界面，冒用巴西主流运营商 Vivo 免费上网福利主题） · 核心仅申请 8 项高危权限（Manifest 总声明 11 项）
* **涉事软件与样本**：伪装应用名 `Vivo Internet Gratis` · 包名 `com.vivointernetgratis`（`targetSdk=27`，体积 `1,097,952` 字节） · 签名证书主题：`Common Name: Ivaldo Fernandes De Souza` · 恶意家族：`BRATA` · 核心组件：`com.vivointernetgratis.MainActivity`（`excludeFromRecents=true`）、无障碍服务 `com.vivointernetgratis.AccService`（未单独设置 `android:label`，在系统列表回退显示 `Vivo Internet Gratis`）、`GeneralService`、`Permissions$RequestActivity` · 高危权限与 API：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`、`MediaProjection`（`createVirtualDisplay`） · 实样 SHA-256：`dcdcacafacb1f8a9474ff714dd418e0104e854b87ad07220ce5e4564568ce997` · 本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brata_dcdcacafacb1f8a9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借 Vivo 免费上网外壳诱导安装与 5 秒静默延迟规避

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为巴西电信运营商 Vivo 的「免费上网」福利工具 `Vivo Internet Gratis`（包名 `com.vivointernetgratis`），诱骗用户侧载安装。
  2. 入口 `MainActivity.onCreate()` 冷启动时并不立即弹窗，而是先启动子线程 `MainActivity$1(this, 5000)` 固定休眠 `5000ms`（5 秒），以此规避短时动态沙箱的行为检测。
  3. 延时结束后调用 `MainActivity.n()` 读取 `Settings.Secure.getInt("accessibility_enabled")` 进行状态门控分流：未开启无障碍则进入强制授权循环，已开启则直接跳转伪装卸载收尾流程。
* **真实诱骗原话 / 界面文案**：应用桌面显示名为 `Vivo Internet Gratis`（Vivo 免费上网）；冷启动首屏 5 秒延迟期无对话文案。

#### 阶段 2：「提升兼容性」单按钮不可取消弹窗与系统无障碍授权

* **行为序列与强迫交互**：
  1. 未授权分支立即通过 `MainActivity$a.b(Context)` 构造 `setCancelable(false)` 的原生 `AlertDialog`，屏蔽返回键与弹窗外点击退出，仅提供唯一正向按钮 `Continuar`，无任何取消、跳过或降级使用路径。
  2. 弹窗以「提升应用兼容性」为借口，将全局无障碍权限包装成必需的兼容性配置；点击 `Continuar` 后，`MainActivity$a$1.onClick` 携带 `FLAG_ACTIVITY_NEW_TASK`（`268435456` / `32768` / `8388608`）直接跳转系统无障碍设置页 `android.settings.ACCESSIBILITY_SETTINGS`。
  3. 在系统无障碍服务列表中，`AccService` 故意省略 `android:label` 使其名称直接继承为 `Vivo Internet Gratis`，同时 `accessibility_description` 复用相同的「兼容性」命令式说辞，形成应用弹窗与系统说明的双重背书。
* **真实诱骗原话 / 界面文案**：

> **【冷启动不可取消原生弹窗原文（`MainActivity$a.b`，葡萄牙语）】**
> * 标题：`"Alerta"`（警告）
> * 正文：`"Para maior compatibilidade do App você deve ativar o serviço de acessiblidade em Serviços > Vivo Internet Gratis"`（为了更好的应用兼容性，你必须在「服务 > Vivo Internet Gratis」中激活无障碍服务）
> * 唯一按钮：`"Continuar"`（继续）
>
> **【系统无障碍服务列表描述原文（`strings.xml#accessibility_description`，葡萄牙语）】**
> * `"* Para melhorar a compatibilidade você deve ATIVAR."`（* 为了提升兼容性你必须启用。）

![阶段 2 实景（同序列机制参照）：Android 系统无障碍服务列表项点击进入后弹出系统「Allow ... to have full control of your device?」授权确认弹窗（图中为同序列参照样本实拍：Protezione Cliente 引导跳转 Android Accessibility 授权流转过程）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：拒权后秒级轮询监测与超限强制回退

* **行为序列与强迫交互**：
  1. 引导分支在弹窗的同时启动定时器 `MainActivity$c`（周期 `1000ms`），每秒轮询检查 `accessibility_enabled` 开关状态。
  2. 若用户未授权并停留在设置页或返回应用，在持续 `45,000ms`（45 秒）未获权后，`MainActivity.k()` 自动关闭当前引导页；一旦用户再次打开桌面图标，应用重新执行「5 秒延迟 → 不可取消弹窗」循环施压。
  3. 一旦检测到 `accessibility_enabled == 1`，定时器立即下发 `ACTION_MAIN` / `CATEGORY_HOME` Intent 强制将屏幕切回系统桌面，阻止用户停留在设置页面反悔或关闭开关。

#### 阶段 4：伪系统「设备不兼容将被卸载」弹窗掩护隐藏桌面图标

* **行为序列与强迫交互**：
  1. 获权后 5 秒（或已开启无障碍状态下重启），`MainActivity$2.run` 调用 `MainActivity$b.b` 弹出第二条不可取消原生弹窗，伪造系统兼容性报错称「本应用与设备不兼容，将被卸载」，诱导受害者点击唯一的 `OK` 按钮。
  2. 点击 `OK` 仅调用 `finish()` 结束界面；与此同时，后台在获权 15 秒后由 `GeneralService.a(ctx)` 拉起常驻服务，并执行 `PackageManager.setComponentEnabledSetting(MainActivity, COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 彻底禁用桌面启动图标，使受害者误以为软件已自动卸载，实则木马仍在后台持久运行并难以被找到或手动撤权。
* **真实诱骗原话 / 界面文案**：

> **【获权后伪系统卸载弹窗原文（`MainActivity$b.b`，葡萄牙语）】**
> * 标题：`"Alerta"`（警告）
> * 正文：`"O App é incompatível com este dispositivo e será desinstalado."`（本应用与设备不兼容，将被卸载。）
> * 唯一按钮：`"OK"`（确定）

#### 阶段 5：远控投屏与网银覆盖层账密/卡密窃密

* **行为序列与强迫交互**：
  1. 常驻后台后，`AccService` 凭借 `typeAllMask`、`flagRetrieveInteractiveWindows` 与 `canRetrieveWindowContent=true` 全局通配能力实时监控前台银行/金融应用窗口及屏幕内容。
  2. 结合 `MediaProjection`（`createVirtualDisplay`）屏幕投屏与全屏 WebView 账密及银行卡信息覆盖层（含登录后二阶段银行卡号与 CVV 核验表单），窃取受害者网银登录凭据与支付要素完成盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露远端下发银行覆盖层的具体文本内容。

![阶段 5 实景（同序列机制参照）：侦测目标金融应用切入前台后压栈注入全屏 WebView 登录覆盖层表单（图中为另一样本实拍：Hey, Login Now / Employee ID / Next / Forgot password? 交互流转参照）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 5 实景（同序列机制参照）：移动网银木马在套取基础口令后常串联二阶段银行卡核验 WebView 覆盖层（图中为同序列参照样本实拍：Enter card details / 卡组织图标 / Card number 输入框 / Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **精简权限与完整明文逻辑**：该样本未加壳（1 个 `classes.dex`，大小 `1,085,832` 字节），全部冷启动延时、权限门控、强制弹窗、Home 抢占与桌面图标禁用逻辑均以明文 Java 代码与 `res/values/strings.xml` 资源形式存在，无远端 HTML 引导依赖。
* **关键代码与配置锚点**：
  * `com.vivointernetgratis.MainActivity.onCreate` / `MainActivity$1.run`：冷启动固定 `sleep(5000)` 延时规避沙箱。
  * `com.vivointernetgratis.MainActivity.n` & `com.vivointernetgratis.f.e(Context)`：检查 `Settings.Secure.accessibility_enabled`。
  * `com.vivointernetgratis.MainActivity$a.b(Context)`：通过 `Html.fromHtml` 拼接应用名构造不可取消弹窗，跳转 `android.settings.ACCESSIBILITY_SETTINGS`。
  * `com.vivointernetgratis.MainActivity$c.run` & `MainActivity.k`：1000ms 周期轮询，授权即跳 `CATEGORY_HOME`，45 秒未授权关闭当前引导页。
  * `com.vivointernetgratis.MainActivity$b.b` & `MainActivity$3.run` & `GeneralService.a(Context)`：假卸载提示弹窗掩护 15 秒后禁用 `MainActivity` 组件隐藏桌面图标。
  * `res/xml/accessibility_service_config.xml`：声明 `typeAllMask`、`flagRetrieveInteractiveWindows` 与 `canRetrieveWindowContent=true`，实现无包名限制的全局窗口内容读取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原始样本来源线索（记录于本地静态审计报告）：[gbhackers.com/brata-android-rat](https://gbhackers.com/brata-android-rat/)
  * 关联事件档案：[BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导]%20Credential%20Phishing/[事件]%20BanBra巴西银行木马伪装Defensor%20Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md)
* **真实下载样本**：
  * 来源池：`MalRadar_2014_2021`（本地静态审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__dcdcacafac\静态审计报告.md`）
  * 实样 SHA-256：`dcdcacafacb1f8a9474ff714dd418e0104e854b87ad07220ce5e4564568ce997`
  * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brata_dcdcacafacb1f8a9.apk`
  * 本地样本实存路径：[Brata__dcdcacafac.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__dcdcacafac.apk)
