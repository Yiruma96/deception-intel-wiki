# [sample] GoldDigger伪装泰国地方电力局PEA SMART PRO并滥用isAccessibilityTool与U+2064别名样本（518a2fd1）

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan，`GoldDigger` / `GoldFactory` 家族）· 仿冒泰国地方电力局官方应用程序，采用 DPT 加壳与 `assets/` 隐藏原生库、伪造 `android:isAccessibilityTool="true"` 抑制 Android 13+ 系统隐私警示、不可见字符 `U+2064` 别名隐身及多模态媒体采集窃密。
* **活跃时间与地区**：2025 年（捕获自 `MalwareBazaar_2022_2026` 样本池）· 针对泰国电力缴费及移动金融用户（原档案及实样记录未披露该单包具体感染规模与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger` / `GoldFactory`
  * **伪装应用与桌面名**：`PEA SMART PRO`（冒充泰国地方电力局 `การไฟฟ้าส่วนภูมิภาค / PEA` 官方应用程序）
  * **包名**：`com.lavju.pigfcb.lrymx.lhl`
  * **无障碍服务组件与列表显示名**：服务类名 `c56ddef9ebb3c4be8ba7cf6c2f70f7be5.c43e95c997cf14b07966e5119de1a1367.c89a2b2ed4b964162b044e43f5a1cfca2.service.FocusService`；系统无障碍列表服务名 `PEA SMART PRO`
  * **核心伪装与业务组件**：`SplashActivity`、`ActivationActivity`、`WaitCheckActivity`、`CheckPermissionActivity`、`TransplentPermissionActivity`（透明无痕主题 `@7F110305`）；隐身组件 `asd.fgh.thaw.TA/BA`（`excludeFromRecents`、`taskAffinity=:TA`）；入口别名 `asd.fgh.component.AliasTmpActivity`（`android:label="\u2064"`）、`AliasGoogleActivity`、`AliasActivity`；采集与核身组件 `FaceActivity`、`UploadIDPhotosActivity`、`record.DisplayService`、`record.ScreenRecordService`、`record.CameraService`、`record.AudioService`、`record.LiveKitService`、`RemoteService`
  * **加壳与解密载体**：`com.nashsiqiu.shell.ProxyApplication`、加密载荷 `assets/OoooooOooo`（`1,979,518` 字节）、`assets/vwwwwwvwww/{arm,arm64,x86,x86_64}/libdpt.so`、`assets/app_name`
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`WRITE_SETTINGS`
  * **SHA-256**：`518a2fd1bca2e4c5d4db5f41c0230f0986ce3ca3bbdc4d1b211a949b0631abb7`（`16,354,547` 字节）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_518a2fd1bca2e4c5.apk`；本地实样实体 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__518a2fd1bc.apk`；本地真机 UTG 实测目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__518a2fd1bc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒泰国地方电力局应用投放与冷启动装载

* **行为序列与强迫交互**：
  1. 样本以泰国地方电力局官方应用程序「PEA SMART PRO」的名称及同款徽标诱导用户下载安装，但底层包名为毫无关联的随机串 `com.lavju.pigfcb.lrymx.lhl`。
  2. 点击桌面图标启动 `ui.SplashActivity` 后，壳入口 `com.nashsiqiu.shell.ProxyApplication` 从 `assets/app_name` 读取真实 `Application` 类名，并调用 `assets/vwwwwwvwww/` 下的 `libdpt.so` 解密 `assets/OoooooOooo` 二阶段载荷。在真机测试环境中，反复点击应用抽屉内的 `PEA SMART PRO` 图标及探针拉起 `CheckPermissionActivity`、`TransplentPermissionActivity`、混淆 Activity（`c56ddef9...`）与 `SplashActivity` 时，画面始终停留于桌面应用抽屉，未触发应用内引导窗。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名与系统清单标识（`resources.arsc` 实测）】**
> * 桌面与无障碍服务名称：`"PEA SMART PRO"`

![阶段 1 实景（本机实拍）：本样本（518a2fd1bca2）真机 8 帧 UTG 实测画面，展示应用抽屉中的 PEA SMART PRO 图标以及探针依次跳转 CheckPermissionActivity、TransplentPermissionActivity、混淆 Activity 与 SplashActivity 时画面均未离开启动器](../../../../assets/samples/android/518a2fd1bca2_utg_storyboard.png)

#### 阶段 2：泰文“绝不侵犯隐私”话术与 `isAccessibilityTool="true"` 跳警诱权

* **行为序列与强迫交互**：
  1. 样本引导链结合 `ActivationActivity`、`WaitCheckActivity`、`CheckPermissionActivity` 与系统无障碍设置页推进；无障碍服务 `FocusService` 在列表页中冒用与桌面完全一致的名称 `"PEA SMART PRO"`。
  2. 在系统无障碍服务详情页（`android:description` 资源 `@7F10001B`）中，应用展示大段泰文声明，自称“泰国地方电力局已通过审核的应用程序，必须获得访问授权”，并以“开启安全功能开关后将收到系统通知，确认不会侵犯用户个人隐私，请放心开启”诱导用户授信。
  3. 更关键的是，`touch_accessibility_service_config.xml` 显式伪造 `android:isAccessibilityTool="true"`。在 Android 13 及以上系统中，该标志位会诱导系统隐藏“此服务可查看屏幕内容、控制设备”的敏感风险警示并跳过“受限设置”二次确认，实现“少一步”静默过审。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍详情页泰文隐私承诺原文（`resources.arsc` `@7F10001B`）】**
> * `android:description`：`"เป็น Application ของการไฟฟ้าส่วนภูมิภาค ที่ผ่านการตรวจสอบเเล้ว ต้องได้รับอนุญาตจากการเข้าถึง ข้อเเนะนำ:เมื่อคุณเปิดสวิตซ์ฟังก์ชั่นรักษาความปลอดภัยแล้ว คุณจะได้รับการเเจ้งเตือนจากระบบ PEA SMART PRO ยืนยันจะไม่ละเมิดสิทธิส่วนบุคคลของผู้ใช้ โปรดวางใจในการเปิดใช้งาน"`（这是泰国地方电力局已通过审核的应用程序，必须获得访问授权。提示：当您打开安全功能开关后，您将收到来自 PEA SMART PRO 系统的通知。我们确认不会侵犯用户的个人隐私，请放心开启使用。）

#### 阶段 3：透明承接页、`U+2064` 隐身别名与“受限设置”分步教学回环

* **行为序列与强迫交互**：
  1. 样本声明 `SYSTEM_ALERT_WINDOW` 权限并配置透明无痕承接页 `TransplentPermissionActivity`（`theme=@7F110305`、`noHistory=true`、`singleTask`、`excludeFromRecents=true`），用于跳往系统设置与返回后的无痕过渡。
  2. 在 `resources.arsc` 中同时预置了繁/简双版中文“授权失败—手动进入应用详情勾选权限”分步教学模板以及故障恐吓提示，用于迫使拒权用户重试并手动放行权限；同时内置 `asd.fgh.component.AliasTmpActivity`（`android:label="\u2064"` 不可见填充字符）、`AliasGoogleActivity`、`AliasActivity` 及全透明隐身组件 `asd.fgh.thaw.TA/BA`，支持切换桌面图标名称为空白或伪装身份以规避卸载。
* **真实诱骗原话 / 界面文案**：

> **【`resources.arsc` 预置中文受限设置分步教学与故障恐吓字串】**
> * 繁体中文权限教学：「1.取得权限失败，无法执行操作。 2.若因先前拒绝了权限授予，而没有出现权限请求画面，請至『設定→應用程式→當前App→權限』，將「%s」勾選允許。」
> * 简体中文权限教学：「1.取得权限失败，无法执行操作。 2.若因先前拒绝了权限授予，而没有出现权限请求画面，请『设置 → 应用程序 → 当前App → 权限』，将「%s」勾选允许。」
> * 英文故障恐吓与后台包装字串：`"Sorry, the page encountered a problem and needs to be closed"`（抱歉，页面遇到问题需要关闭） / `"Background Services"`（后台服务）

#### 阶段 4：后台读屏代点、音视频采集与网银凭据/卡密窃密

* **行为序列与强迫交互**：
  1. 获权后，`FocusService` 启用全事件监听（`accessibilityEventTypes="0xFFFFFFFF"`、`notificationTimeout="10"`、`accessibilityFlags="0x0000005A"`，含 `FILTER_KEY_EVENTS` 与 `canPerformGestures=true`），具备全局读屏、按键拦截与模拟手势自动点击能力。
  2. 结合 Manifest 注册的 `FaceActivity`、`UploadIDPhotosActivity`、`record.DisplayService`、`record.ScreenRecordService`、`record.CameraService`、`record.AudioService`、`record.LiveKitService` 与 `RemoteService`，以及静态字符串筛查命中的 `login`、`cvv` 凭据词与短信读写权限，样本构成针对泰国网银凭据、短信验证码及人脸证件采集的窃密闭环（注：因受 `libdpt` 壳保护且本地提取清单元 `html_assets` 为空，具体动态渲染页面需运行期脱壳捕获）。
* **真实诱骗原话 / 界面文案**：原文未披露加密载荷内动态渲染的网银登录/卡密表单正文（本地静态字符串筛查命中 `login` 与 `cvv` 提示线索）。

---

### 真实样本静态逆向与代码对抗特征

1. **DPT 加壳与非标准目录存放原生库**：
   * `classes.dex` 仅保留壳类 `com.nashsiqiu.shell.ProxyApplication`，真实 `Application` 类名 `c56ddef9…c89a2b2ed4b964162b044e43f5a1cfca2.App` 藏于 `assets/app_name`，全部业务实现封装在 `assets/OoooooOooo`（`1,979,518` 字节，头部 `01 00 03 00 10 00…` 非 DEX 魔数）中，四个 ABI 的 `libdpt.so` 伪装存放在 `assets/vwwwwwvwww/` 而非标准 `lib/` 目录以规避常规原生库扫描。
2. **伪造 `isAccessibilityTool` 与全事件无障碍配置**：
   * `res/values/public.xml/touch_accessibility_service_config.xml` 配置如下：
     ```xml
     android:isAccessibilityTool="true"
     android:accessibilityEventTypes="0xFFFFFFFF"
     android:feedbackType="0xFFFFFFFF"
     android:notificationTimeout="10"
     android:accessibilityFlags="0x0000005A"
     android:canRetrieveWindowContent="true"
     android:canPerformGestures="true"
     android:description="@7F10001B"
     ```
3. **不可见字符 `U+2064` 别名与跨区域语言混排指纹**：
   * `asd.fgh.component.AliasTmpActivity` 将 `android:label` 设为 Unicode 不可见字符 `"\u2064"`；`asd.fgh.thaw.TA/BA` 为全透明、`immersive`、`excludeFromRecents` 且独立 `taskAffinity=:TA` 的隐身 Activity。
   * 尽管目标伪装为泰国电力局并配置泰文无障碍描述，包内 `strings.xml` 仍混排大量繁/简体中文权限教学文本，与东南亚/拉美同家族样本共享同一华语构建底包。
   * **分析边界说明**：在未脱壳条件下，Manifest 组件、无障碍 XML、泰/中字符串资源及 `login`/`cvv` 线索静态可证；加密载荷 `assets/OoooooOooo` 内部的运行时跳转点、弹窗逻辑及动态覆盖层渲染需运行期动态观测补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页报道 URL（本档案依据 `MalwareBazaar_2022_2026` 样本池入库样本静态逆向、本地真机 UTG 实测及既有事件档案整理）。
* **真实下载样本**：
  * **样本实体（`GoldDigger` · `PEA SMART PRO`）**：
    * 完整 SHA-256：`518a2fd1bca2e4c5d4db5f41c0230f0986ce3ca3bbdc4d1b211a949b0631abb7`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_518a2fd1bca2e4c5.apk`
    * 本地实样实体与实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__518a2fd1bc.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__518a2fd1bc`
