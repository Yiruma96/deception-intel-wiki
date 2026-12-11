# [事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan / MaaS）· 仿冒多国政府税务、电子身份、电力缴费与航空服务官方应用，采用 DPT 加壳、二进制 Manifest 畸形属性污染、伪造 `isAccessibilityTool="true"`、不可见 Unicode 字符（`U+2064`）桌面别名隐身、透传无痕 Activity 诱权及 LiveKit 实时音视频/录屏与网银覆盖窃密。
* **活跃时间与地区**：2025–2026 年持续活跃；核心针对东南亚多国政务与金融用户（印度尼西亚 `CORETAX`/`M-Pajak`/`Identitas Kependudukan Digital`、越南 `THUẾ ĐIỆN TỬ`、泰国 `PEA SMART PRO`、菲律宾 `eGOVph`），并已跨洲横向扩展至拉美航空消费者（智利 `SKY Airline`、南美 `LATAM Airlines`）；样本资源及代码中遗留简体/繁体中文校验规则与权限教学明文，指向华语背景 GoldFactory/GoldDigger 商业化木马团伙（原档案未披露总体感染量与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger` / `GoldFactory`
  * **关联实样与伪装载体全量枚举**（均统一采用 `CN=Th` + 32 位十六进制哈希 OU/O 模板签名证书，`minSdk=26` / `targetSdk=32` 左右）：
    1. **印尼税务新门户 `CORETAX`（并涉 `M-Pajak` 主题）**：包名 `com.vwyu.fvdgms`（18.1 MB，47 权限），证书 `CN=Th, OU=40d48a151b884613b8d45f7cccd5810a`，SHA-256 `cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb`（总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GoldDigger_cd265fdd6e67_cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_cd265fdd6e67fc10.apk`）
    2. **印尼官方电子身份证 `Identitas Kependudukan Digital`（IKD）**：包名 `com.udadwn.dnfenu.jjmck.dismo`（`18,089,669` 字节），SHA-256 `9dcd3f15b7212de5b1163404fee57ea292abd0bb5992c7ba2b054fe384a2b93b`（本地实体：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__9dcd3f15b7.apk`）
    3. **菲律宾数字政务平台 `eGOVph`**：包名 `com.jrsx.dkeczy.okgpu.jie`（`17,491,665` 字节，49 权限），证书 `CN=Th, OU=f238a43607d64834b84e8d4c69bd814c`，SHA-256 `1f2cd0269f8cde9f431e19bbada71cbf7cb85998b1576b3a297ad9d03ee8a904`（总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_1f2cd0269f8cde9f.apk`）
    4. **越南国家电子税务 `THUẾ ĐIỆN TỬ`**：包名 `com.dgzk.nrfy.hxn.ikl`（`41,430,123` 字节，50 权限），证书 `CN=Th, OU=20c299364ae9411582991d83ff389974`，SHA-256 `e5bf54c845007cd902c4523bd24c0089662d0bd041ac736bfdf870162ab097b0`（总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_e5bf54c845007cd9.apk`）
    5. **泰国地方电力局 `PEA SMART PRO`**：包名 `com.lavju.pigfcb.lrymx.lhl`（`16,354,547` 字节），SHA-256 `518a2fd1bca2e4c5d4db5f41c0230f0986ce3ca3bbdc4d1b211a949b0631abb7`（本地实体：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__518a2fd1bc.apk`）
    6. **智利低成本航司 `SKY Airline`**：包名 `com.tfwyp.ghdtyi.jwrr.dhak`（`17,589,624` 字节，49 权限），证书 `CN=Th, OU=1cbb1730e65c478da3fce0e23cf2ee9f`，SHA-256 `ba43c41c76fae43f7063240a13d6c7b0dfbd69cab4ec83ff3d8e3afb19965daa`（总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_ba43c41c76fae43f.apk`）
    7. **南美航司 `LATAM Airlines`**：包名 `com.vswttx.wjg.jvxbk.lefk`（`18,847,021` 字节，49 权限），证书 `CN=Th, OU=bbd580a8a7ed44e4a7495ee869cf1a7f`，SHA-256 `97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b`（本地实体：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\97b9c4233a6889df\97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.apk`）
  * **核心高危组件与原生库**：无障碍服务 `FocusService`、设备管理器 `asd.kkalive.com.daemon.receiver.DeviceReceiver`、原生库 `libdpt.so`、`libgod.so`、`libASDFGHJ.so`、`libwechatbacktrace.so`、`libtrace-canary.so`、`libface_detector_v2_jni.so`、`libimage_processing_util_jni.so`，以及 `DisplayService`、`CameraService`、`AudioService`、`ScreenRecordService`、`LiveKitService` 与 `RemoteService`（action `com.action.myapp.need.switch`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借多国政务税务与航空品牌高仿投放侧载包

* **行为序列与强迫交互**：
  1. 攻击团伙利用同一套模块化 MaaS 构建器批量换皮，在东南亚集中伪装为各国官方税务、电子身份证与公用事业门户（印尼 `CORETAX` / `M-Pajak` / `Identitas Kependudukan Digital`、越南 `THUẾ ĐIỆN TỬ`、菲律宾 `eGOVph`、泰国 `PEA SMART PRO`），并跨洲换皮冒充拉美航司 `SKY Airline` 与 `LATAM Airlines` 投放恶意 APK。
  2. 应用安装后于桌面呈现官方同名名称与高仿图标，但在安装包内部植入 DPT 加壳保护与 `asd.kkdaemon` 守护设施以对抗静态解析与沙箱环境（真机 UTG 测得部分加壳实样在测试环境中仅停留于启动器桌面而不触发后续窗口）。
* **真实诱骗原话 / 界面文案**：原文未披露外部引流短信或落地页原文；应用桌面名称直接使用被仿冒官方机构与品牌名（`"CORETAX"`、`"Identitas Kependudukan Digital"`、`"eGOVph"`、`"THUẾ ĐIỆN TỬ"`、`"PEA SMART PRO"`、`"SKY Airline"`、`"LATAM Airlines"`）。

![阶段 1 实景（本机实拍）：菲律宾 eGOVph 仿冒样本（1f2cd0269f8c）真机桌面应用抽屉展示官方图标及全局搜索界面](../../../../assets/samples/android/1f2cd0269f8c_utg_storyboard.png)

![阶段 1 实景（本机实拍）：越南电子税务 THUẾ ĐIỆN TỬ 仿冒样本（e5bf54c84500）真机应用抽屉实测图标界面](../../../../assets/samples/android/e5bf54c84500_utg_storyboard.png)

![阶段 1 实景（本机实拍）：印尼电子身份证 Identitas Kependudukan Digital 仿冒样本（9dcd3f15b721）真机应用抽屉实测图标界面](../../../../assets/samples/android/9dcd3f15b721_utg_storyboard.png)

![阶段 1 实景（本机实拍）：泰国地方电力局 PEA SMART PRO 仿冒样本（518a2fd1bca2）真机应用抽屉实测图标界面](../../../../assets/samples/android/518a2fd1bca2_utg_storyboard.png)

![阶段 1 实景（本机实拍）：智利航司 SKY Airline 仿冒样本（ba43c41c76fa）真机应用抽屉实测图标界面](../../../../assets/samples/android/ba43c41c76fa_utg_storyboard.png)

#### 阶段 2：冷启动假“激活验证”与中文密码规则暴露

* **行为序列与强迫交互**：
  1. 受害者点击启动后，`ProxyApplication` 先解密加载 `assets/OoooooOooo` 二阶段载荷，随后按 `SplashActivity` → `ActivationActivity` / `LoginActivity`（或航司模板的 `AirLinesRegisterFirst` / `Second` / `SettingInquirePwd`）顺序推进。
  2. 界面要求受害者输入“激活码”或设置六位登录密码/安全密码完成所谓“首次内部身份验证”，借此完成木马激活与初步凭据套取；在 `CORETAX`（`cd265fdd`）与跨洲换皮的 `LATAM Airlines`（`97b9c423`）中，`account_no_number` 校验提示均未清理干净而直接泄露简体中文口令规则。
* **真实诱骗原话 / 界面文案**：

> **【`eGOVph`（`1f2cd026`）激活与内部核验界面原文（`resources.arsc` 实测）】**
> * 激活提示：「请激活软件进行首次验证。」
> * 设密提示：「请设置登录密码。」 / 「请设置六位登录密码」
> * 伪政府监管话术：「根据社会保障办公室规定 需要内部身份验证 设置日期和时间」
>
> **【`CORETAX`（`cd265fdd`）与 `LATAM Airlines`（`97b9c423`）共现简体中文密码校验规则原文】**
> * `account_no_number` 提示：「请输入6–12位，最少1个字母+数字组合」

#### 阶段 3：`CheckPermissionActivity` 分步诱导与透明页死循环逼开 `FocusService`

* **行为序列与强迫交互**：
  1. 激活或登录后进入 `CheckPermissionActivity` 权限检查清单页，以“不开权限会影响部分功能正常使用”施压，并以 `ssoconnect 安全系统` 编号式分步教学引导用户开启无障碍、录屏、悬浮窗与短信权限，同时提示“检查权限 请不要触摸手机屏幕”为后续自动化代点做准备。
  2. 当用户拒绝授权限时，应用拉起透明无痕中转页 `TransplentPermissionActivity`（`noHistory`、`excludeFromRecents`、`singleTask`），弹出分步指引教用户前往『设置 → 应用程序 → 当前App → 权限』手动勾选，并在 `CheckPermissionActivity` 中持续通过 `AccessibilityManager` 与应用内“无状态服务对象”双重校验开关状态，未开启则判定失败并反复回跳。
  3. 跳转系统无障碍设置时，部分变体直接硬编码厂商子设置页（如三星 `com.samsung.accessibility.core.winset.activity.subsettings`、`com.oppo.launcher:id/btn_negative`、vivo `SoftPermissionDetailActivity`）；无障碍配置中将 `android:label` 设为被冒充官方名，并在 `eGOVph`、`IKD`、`SKY Airline` 与 `PEA SMART PRO` 中伪造 `android:isAccessibilityTool="true"` 抑制 Android 13+ 系统隐私风险警告；`PEA SMART PRO` 更在系统无障碍详情页以泰文长段保证“绝不侵犯个人隐私”诱导放心开启。
* **真实诱骗原话 / 界面文案**：

> **【`eGOVph`（`1f2cd026`）与 `SKY Airline`（`ba43c41c`）`resources.arsc` 实测编号式分步教学与施压原文】**
> * 步骤 1（伪装安全系统引导）：「1. 给出“ssoconnect 安全系统“辅助功能”辅助功能模式“启用访问”」
> * 步骤 2–5（机翻引导链）：「2. 打开手机上的录音功能或内容信息。」 / 「3. 让我们建立联系 安全性“打开”允许访问屏幕截图窗口。」 / 「4.“检查”然后“打开”发送消息。 “开放获取」 / 「5. 检查并打开相机。 “开放获取」
> * 点击与功能施压话术：「请单击以启用辅助功能。」 / 「如果没有开启权限 会影响部分功能的正常使用。」 / 「检查权限 请不要触摸手机屏幕。」
> * 拒权后分步手动放行教学（含繁/简双版）：「1.取得权限失败，无法执行操作。 2.若因先前拒绝了权限授予，而没有出现权限请求画面，请『设置 → 应用程序 → 当前App → 权限』，将「%s」勾选允许。」
>
> **【`PEA SMART PRO`（`518a2fd1`）系统无障碍详情页泰文隐私承诺原文】**
> * `android:description`：`"เป็น Application ของการไฟฟ้าส่วนภูมิภาค ที่ผ่านการตรวจสอบเเล้ว ต้องได้รับอนุญาตจากการเข้าถึง ข้อเเนะนำ:เมื่อคุณเปิดสวิตซ์ฟังก์ชั่นรักษาความปลอดภัยแล้ว คุณจะได้รับการเเจ้งเตือนจากระบบ PEA SMART PRO ยืนยันจะไม่ละเมิดสิทธิส่วนบุคคลของผู้ใช้ โปรดวางใจในการเปิดใช้งาน"`（这是泰国地方电力局已通过审核的应用程序，必须获得访问授权。提示：当您打开安全功能开关后，您将收到来自 PEA SMART PRO 系统的通知。我们确认不会侵犯用户的个人隐私，请放心开启使用。）

#### 阶段 4：不可见 `U+2064` 别名隐身、网银覆盖窃密与 LiveKit 音视频/人证推流

* **行为序列与强迫交互**：
  1. **不可见字符别名与透明页面隐身**：感染并获权后，木马可切换预先埋置的 `activity-alias`——例如 `asd.fgh.component.AliasTmpActivity` 刻意将 `android:label` 设为不可见 Unicode 数学运算符 `U+2064`（Invisible Plus，`\u2064`）使桌面图标变为无名隐形状态，或启用 `AliasGoogleActivity` 换标伪装 Google，同时借助全透明 `asd.fgh.thaw.TA/BA`（`excludeFromRecents`）隐匿后台活动。
  2. **网银覆盖与黑屏助手数据收集**：`FocusService` 获权后实时上报无障碍状态，待收到远端 `"27"` 指令即开始收集“黑屏助手”数据；通过 `login`、`cvv` 凭据采集界面及短信读取拦截银行登录账号、卡密与验证码。
  3. **LiveKit 实时音视频监控与人证劫持**：配合 `ScreenRecordService`、`DisplayService`、`CameraService`、`AudioService`、商业实时音视频框架 `LiveKitService` 以及 `UploadIDPhotosActivity` / `FaceActivity`（附带 `libface_detector_v2_jni.so` 人脸检测库），应用在后台实时推流受害者屏幕画面、麦克风与摄像头，并直接以假政务/核身界面索取身份证照片与人脸活体信息。
* **真实诱骗原话 / 界面文案**：

> **【`eGOVph`（`1f2cd026`）与 `SKY Airline`（`ba43c41c`）人证采集与指令状态文案】**
> * 身份证与人脸核验页原文：「请上传身份证照片」 / 「请将您的脸放入框内」
> * 内部状态与远控指令日志串：「系统检测无障碍是否开启: %s,app内无状态服务对象是否允许: %s」 / 「客户端收到27指令开始获取黑屏助手数据,检测到无障碍状态为：%s」 / 「发送黑屏助手数据时检测到无障碍状态为false」

---

### 真实样本静态逆向与代码对抗特征

1. **DPT Shell 加壳与多 ABI 伪装存放**：
   * 样本 `classes.dex` 仅保留 `com.nashsiqiu.shell.ProxyApplication`、`ProxyComponentFactory`、`JniBridge` 与 `com.nash.dpt.MainActivity` 等 6–7 个壳桩类；真实 Application 类名明文藏于 `assets/app_name`（或 `assets/app_acf` 劫持 `CoreComponentFactory`），业务 DEX 整体加密存放于 `assets/OoooooOooo`（约 1.98–2.9 MB 高熵密文），运行期由 `assets/vwwwwwvwww/{arm,arm64,x86,x86_64}/libdpt.so` 解密装载（其中 `arm64` 版附带 syscall 级 `anti_hook`）。
2. **二进制 Manifest 畸形属性污染与 `isAccessibilityTool` 伪造**：
   * `AndroidManifest.xml` 中大量节点被注入非法污染属性名（如 `________manifest____android_name="false"`、`________application____android_name="false"`、`________activity____android_name="false"`），以此干扰静态解析器提取。
   * 无障碍配置 `touch_accessibility_service_config.xml` 在多个 2025 年实样（`eGOVph`、`IKD`、`SKY Airline`、`PEA SMART PRO`）中显式声明 `android:isAccessibilityTool="true"`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`（部分 `accessibilityFlags="0x0000005A"`），以合法读屏辅助工具名义压制系统隐私警示；同时存在两套平行同名业务 Activity（如 `fdaffmfdaf.dfdafafdf.gfgfgfg.*` 与三段 32 位哈希包名 `ui.*` 并存，或 `ngodanao.fdsnofdno.fdsnso.LoginActivity` 与 `ui.LoginActivity` 并存）以及残留模板包名 `com.phkjscam.activity.LoginActivity`。
3. **不可见 `U+2064` 别名与华语团伙基础设施指纹**：
   * 桌面别名配置：`asd.fgh.component.AliasTmpActivity` 设置 `android:label="\u2064"`，配合 `AliasGoogleActivity`、`AliasActivity` 及透明 `asd.fgh.thaw.TA/BA`（`taskAffinity=:TA`）实现图标隐藏与换标。
   * 原生库与守护组件：随包携带 `libgod.so`、`libASDFGHJ.so`、腾讯 Matrix 栈（`libwechatbacktrace.so`、`libtrace-canary.so`、自定义权限 `*.manual.dump` / `*.matrix.permission.PROCESS_SUPERVISOR`）以及 `asd.kkdaemon` / `asd.kkalive.com.daemon.receiver.DeviceReceiver` 保活守护；`CORETAX` 样本加密字符串自带特征后缀 `[.WBh]`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报道 URL（本档案依据既有事件档案及 7 例关联本地在野 APK 样本实测审计与逆向取证整理）。
* **真实下载样本**：
  * **实样 1：`GoldDigger`（印尼税务 `CORETAX` / `com.vwyu.fvdgms`）**（来源池：`live_malwarebazaar`，`2025-2026`）
    * 完整 SHA-256：`cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GoldDigger_cd265fdd6e67_cd265fdd6e67fc10aa0de3e2622762bbb5333bc1d782d57b4cf79434b2764abb.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_cd265fdd6e67fc10.apk`
  * **实样 2：`GoldDigger-GoldFactory`（菲律宾政务 `eGOVph` / `com.jrsx.dkeczy.okgpu.jie`）**（`2025`）
    * 完整 SHA-256：`1f2cd0269f8cde9f431e19bbada71cbf7cb85998b1576b3a297ad9d03ee8a904`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_1f2cd0269f8cde9f.apk`
  * **实样 3：`GoldDigger-GoldFactory`（智利航司 `SKY Airline` / `com.tfwyp.ghdtyi.jwrr.dhak`）**（`2025`）
    * 完整 SHA-256：`ba43c41c76fae43f7063240a13d6c7b0dfbd69cab4ec83ff3d8e3afb19965daa`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_ba43c41c76fae43f.apk`
  * **实样 4：`GoldDigger-GoldFactory`（越南电子税务 `THUẾ ĐIỆN TỬ` / `com.dgzk.nrfy.hxn.ikl`）**（`2025`）
    * 完整 SHA-256：`e5bf54c845007cd902c4523bd24c0089662d0bd041ac736bfdf870162ab097b0`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_e5bf54c845007cd9.apk`
  * **实样 5：`GoldDigger`（印尼电子身份证 `Identitas Kependudukan Digital` / `com.udadwn.dnfenu.jjmck.dismo`）**（`2025`）
    * 完整 SHA-256：`9dcd3f15b7212de5b1163404fee57ea292abd0bb5992c7ba2b054fe384a2b93b`
    * 本地实验库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__9dcd3f15b7.apk`
  * **实样 6：`GoldDigger`（泰国电力局 `PEA SMART PRO` / `com.lavju.pigfcb.lrymx.lhl`）**（`2025`）
    * 完整 SHA-256：`518a2fd1bca2e4c5d4db5f41c0230f0986ce3ca3bbdc4d1b211a949b0631abb7`
    * 本地实验库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__518a2fd1bc.apk`
  * **实样 7：`GoldDigger`（南美航司 `LATAM Airlines` / `com.vswttx.wjg.jvxbk.lefk`）**（`2025-2026`）
    * 完整 SHA-256：`97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b`
    * 本地实验库路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\97b9c4233a6889df\97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.apk`
