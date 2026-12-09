# [sample] ItauEmpresas_generating.purpose.nightlife_3c53b424：2026 巴西 Itaú 企业网银伪装 System Keyboard 与单空格别名及三步向导死锁诱开无障碍案

* **攻击类型**：Android 银行木马与无障碍/凭据窃取木马（Mobile Banking Trojan）· 仿冒巴西伊塔乌企业银行安全支持组件（`Itau Empresas Suporte`），以 `System Keyboard` 与单空格桌面别名隐藏真实身份，通过无取消单按钮三步向导、静态弱能力位伪装及拒权强制回拉死循环诱开无障碍并劫持设备
* **活跃时间与地区**：2026 年在野捕获（来源池：`MalwareBazaar_2022_2026`） · 主要针对巴西葡萄牙语企业网银 `Itaú Unibanco` 用户（代码中另含中文、阿拉伯语与土耳其语多语种分支） · 定量指标：本档案为单包实样静态逆向与真机 UTG 复现记录（真机 UTG 实测完整流转为 `4` 节点 / `6` 边，拒权后落回死锁状态 `TRAPPED_ON_LURE_SCREEN`）
* **涉事软件与样本**：
  * **恶意家族**：`Brazil_Itau_2026`（原始池未归属命名 `Unattributed`）
  * **三重分裂伪装身份**：应用 `app_name` 伪装为 `System Keyboard`；`activity-alias` `FirstLauncherAlias` 将 `android:label` 设为单空格 `" "` 隐藏桌面名称（另有 `SecondLauncherAlias`）；冷启动主界面、最近任务标签（`MainActivity`）及系统无障碍服务名称（`@string/ordinaryifragranceu59`）均冒充巴西企业网银 `Itau Empresas Suporte`（`CameraActvity` 另伪装 `Play Store`）
  * **涉案包名与体积**：`generating.purpose.nightlife`（APK 体积 `9,879,893` 字节；含未加壳单一 `classes.dex`，大小 `5,410,064` 字节，无 `assets` 与 `lib` 目录）
  * **无障碍服务与高危权限**：服务类名为随机串混淆路径 `generating.purpose.hqbifjnoaezametghmhuyxjhggtblhbjzsjaywebuweoloxrxk2.gxkbxfxkdkdwlrnrpbtvogbzptoinyczdzwdkglciuicebwosy3.AccessService`（全局通配监听，未限定 `packageNames`，`android:description` 缺失；XML 刻意声明 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`）；`AndroidManifest.xml` 共声明 `32` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection` 录屏、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`
  * **完整 SHA-256**：`3c53b424e3360636b76e587e594a0fe50f379df4c5d451d619c3c8588242980a`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brazil_Itau_2026_3c53b424e3360636.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：三方身份分裂隐藏与冷启动反模拟器分流

* **行为序列与强迫交互**：
  1. 样本安装后对外以 `System Keyboard` 作为默认应用名，并利用 `FirstLauncherAlias` 将桌面标签设为单空格 `" "` 消除文字存在感；同时将无障碍服务名与内部业务界面伪装为巴西伊塔乌企业网银安全支持组件 `Itau Empresas Suporte`。
  2. 冷启动进入透明无标题 `MainActivity.onCreate` 后，木马先记录屏幕宽高（`MySettings.ScreenWidth` / `ScreenHight`），随后执行 `Anti_emu()` / `isEmu_DIV_ID_lator()` 模拟器检测（命中则调用 `AsknoEmu()` 直接退出），通过检测后读取 `MySettings.Cantgo` 开关分流至无障碍诱导页面，并在语言分支中预置假更新/续装通知文案。
* **真实诱骗原话 / 界面文案**：

> **【桌面别名与续装通知原话（`strings.xml` / `MainActivity.onCreate`）】**
> * 桌面应用名（`app_name`）：`"System Keyboard"`
> * 桌面隐藏别名（`FirstLauncherAlias`）：`" "`（单空格）
> * 伪装银行品牌名（`ordinaryifragranceu59`）：`"Itau Empresas Suporte"`（“伊塔乌企业版支持”）
> * 续装通知文案（`utilities.completeinstallnotifi_title` / `_msg`）：`"Continue installing"` / `"Click Here to Continue installing"`（英文）；`"继续安装"` / `"单击此处继续安装"`（中文）；`"مواصلة التثبيت"`（阿语）；`"Kuruluma devam etmek için buraya tıklayın"`（土语）

#### 阶段 2：单按钮三步银行令牌引导页与强制拦截

* **行为序列与强迫交互**：
  1. 引导页 `vwdzizsvjbkqdhgbswunkhoypfelwermymjyzztkwiqupmficv20.onCreate` 调用 `utilities.isAccessibilityServiceEnabled(ctx, AccessService.class)` 检测服务未开启时，立即按机型加载 `R.layout.miui_access_act`（MIUI）或 `R.layout.activity_req_access`（其他机型）原生布局，完全不提供取消、跳过或返回按钮。
  2. 真机实拍画面显示：页面顶部标题栏为 `Itau Empresas Suporte`（右上角配灰色模拟开关图标），中部左侧为深蓝底白字 `Itaú` 企业图标与 `Itau Empresas Suporte` 字样、右侧配手指点击图标，深蓝卡片内列出 3 步葡萄牙语安装激活指引，下方仅有一枚深蓝色 **`Ativar`** 按钮（代码中按语言硬编码为 `Next` / `下一个` / `التالي`）；除该按钮外，应用图标 `ImageView` 亦绑定同一点击监听器 `Oklistner`。
* **真实诱骗原话 / 界面文案**：

> **【`Itau Empresas Suporte` 三步引导页逐字原文（真机实拍与 DEX 硬编码）】**
> * 标题与伪装身份：`"Itau Empresas Suporte"`（“伊塔乌企业版支持”）
> * 三步葡语指引：
>   * `"1- Instale o Aplicativo Itau Empresas Suporte"`（“1- 安装 Itau Empresas Suporte 应用”）
>   * `"2- Permitir o aplicativo"`（“2- 允许该应用”）
>   * `"3- Depois de Ativar Aguarde o final do Procedimento."`（“3- 激活后请等待流程结束。”）
> * 唯一引导按钮：`"Ativar"`（“激活”；代码中对应多语种文本 `"Next"` / `"下一个"` / `"التالي"`）

![阶段 2 实景（本机实拍）：Itau Empresas 样本 3c53b424 入口原生引导页原帧画面，仿冒 Itaú 企业图标与拨片手势示意，展示 3 步葡语指引与唯一蓝色 Ativar 按钮](../../../../assets/samples/android/3c53b424e336_raw_frame.png)

#### 阶段 3：混淆 Intent 直达服务项与拒权死锁循环（`TRAPPED_ON_LURE_SCREEN`）

* **行为序列与强迫交互**：
  1. 用户点击 **`Ativar`** 后，`vwdzizsvjb...$2.onClick` 调用 `utilities.atcmvywfqfgrboxoeauflrpydechxmcouvvzsgqajxflhvoxlg53()` 从 250 字符随机填充串中还原系统设置 Action，依次尝试跳转三星专用无障碍已安装服务页（`com.samsung.accessibility...installed_service`）或标准 `android.settings.ACCESSIBILITY_SETTINGS`，并在回退分支中通过 `putExtra(EXTRA_COMPONENT_NAME, ComponentName(myctx, AccessService.class))` 直接将系统界面定位至本应用服务详情，随后立即调用 `finish()` 销毁自身、将 `Trys` 归零，阻断常规返回路径。
  2. 在系统无障碍设置列表（`DOWNLOADED APPS`）与服务详情页中，`Itau Empresas Suporte` 因缺失 `android:description` 而无任何用途说明；当系统弹出高危授权提示 `"Allow Itau Empresas Suporte to have full control of your device?"` 且测试端点击 **`Deny`** 拒绝授权后，后台 `BackgroundWorker` / `tuauvqjsrvytlbdrvwaqnomkqbcdrnnulteomwcqonlbknmwfi38$_srv_worker_con_.doInBackground` 检测到无障碍仍未连接，于 2 秒内以 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TOP` 强行重新拉起同一葡语 `Ativar` 引导页，形成无法跳出的死锁循环（`TRAPPED_ON_LURE_SCREEN`）。
* **真实诱骗原话 / 界面文案**：原文在本阶段无额外诱骗话术（反复重弹阶段 2 同一葡语三步 `Ativar` 页面；系统列表中仅显示 `"Itau Empresas Suporte"`，无 `android:description`）。

![阶段 3 实景（本机实拍）：Itau Empresas 样本 3c53b424 真机 UTG 8 帧全链路流转图（4 节点/6 边），记录点击 Ativar 跳转系统无障碍列表、点击 Deny 拒绝完全控制权限后在 2 秒内被强制拉回同一葡语引导页的 TRAPPED_ON_LURE_SCREEN 死锁过程](../../../../assets/samples/android/3c53b424e336_utg_storyboard.png)

#### 阶段 4：静态弱能力位掩护全量高危权限、网银凭据窃取与防撤权阻断

* **行为序列与强迫交互**：
  1. **弱能力位掩护与全量权限收割**：尽管 `AccessService` 在无障碍 XML 配置中将 `canRetrieveWindowContent`、`canPerformGestures` 与 `isAccessibilityTool` 均设为 `False` 以降低静态审核权重，但服务本身采用全局通配监听（未限定 `packageNames`），且 Manifest 同步请求了 `BIND_DEVICE_ADMIN`、`MediaProjection` 录屏、`SYSTEM_ALERT_WINDOW` 悬浮窗、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA` 与 `RECORD_AUDIO` 等完整高危权限集。
  2. **获权后跨语种防撤权与网银/设备劫持**：`AccessService.onServiceConnected` 激活后可配合 `FloatingView` 与 `MediaProjection` 开展网银界面覆盖及短信验证码窃取（`strings.xml` 中另包含“账号已在其他手机注册并出于安全发送确认通知”的伪银行校验文案）；针对用户试图关闭无障碍或卸载应用的行为，`Uninstall.checkOtherUninstall` 硬编码识别系统设置页关键词 `"Erişilebilirlik"`（土耳其语）与 `"Acessibilidade"`（葡语），结合 `Perfct.checkOppo` 监听 `com.android.settings.applications.InstalledAppDetailsTop`（`eventType == 32`）及 `GLOBAL_ACTION_BACK` / `HOME` 强行退回设置页阻断撤权与卸载。
* **真实诱骗原话 / 界面文案**：

> **【伪银行安全校验与后台能力配置原话（`strings.xml` / `AccessService.onServiceConnected`）】**
> * 伪银行账号校验文案（`res/values/strings.xml`）：`"<b>%s</b> is already registered on a different phone. A confirmation notice was sent to that phone for Itau Empresas Suporte security."`（“<b>%s</b> 已在另一台手机上注册。出于 Itaú 企业版安全考虑，已向该手机发送确认通知。”）
> * 无障碍激活配置说明串（`AccessService.onServiceConnected` 土耳其语硬编码）：`"Arka planda çalışırken yeni pencereler açın"`（“后台运行时打开新窗口”）

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与 250 字符 Intent 填充混淆**：
  * 样本无任何商用加壳或动态加载壳（单 `classes.dex` 体积 `5,410,064` 字节，无 `assets` 与 `lib` 目录），DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS` 与 `REQUEST_INSTALL_PACKAGES`。
  * 仅在构造系统设置 Intent 时通过 `utilities.atcmvywfqfgrboxoeauflrpydechxmcouvvzsgqajxflhvoxlg53()` 对包裹在 250 字符随机填充串内的 `android.settings.ACCESSIBILITY_SETTINGS` 与 `com.samsung.accessibility...installed_service` 进行动态拼接还原，规避简单静态字符串扫描。
* **关键类与方法调用链锚点**：
  * 冷启动与反模拟器：`generating.purpose.hqbifjnoaezametghmhuyxjhggtblhbjzsjaywebuweoloxrxk2.MainActivity.onCreate` → `Anti_emu()` / `isEmu_DIV_ID_lator()` → `AsknoEmu()`
  * 引导页与跳转循环：`vwdzizsvjbkqdhgbswunkhoypfelwermymjyzztkwiqupmficv20.onCreate`（`R.layout.miui_access_act` / `R.layout.activity_req_access`）→ `$2.onClick` → `BackgroundWorker.onHandleIntent` / `tuauvqjsrvytlbdrvwaqnomkqbcdrnnulteomwcqonlbknmwfi38$_srv_worker_con_.doInBackground`
  * 无障碍与防卸载：`gxkbxfxkdkdwlrnrpbtvogbzptoinyczdzwdkglciuicebwosy3.AccessService.onServiceConnected`、`Uninstall.checkOtherUninstall`（`"Erişilebilirlik"` / `"Acessibilidade"`）、`Perfct.goToOppoAppDetails` / `goToXiaomioAppSettingDetails` / `checkOppo`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本档案依据本地在野实样静态取证与真机 UTG 复现整理（原归档无外部公开网页报告 URL；关联主事件档案见 `[事件] 2026巴西Itaú企业银行与S.A.C优化页借未知来源Session与单按钮向导诱开无障碍窃密案.md`）。
* **真实下载样本**：
  * **样本实体（`Brazil_Itau_2026` / `generating.purpose.nightlife`）**：完整 SHA-256 `3c53b424e3360636b76e587e594a0fe50f379df4c5d451d619c3c8588242980a`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Brazil_Itau_2026_3c53b424e3360636.apk`
  * **本地实验落盘路径**：[Unattributed__3c53b424e3.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Unattributed__3c53b424e3.apk)
  * **本地真机 UTG 复现目录**：[Unattributed__3c53b424e3](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Unattributed__3c53b424e3)
