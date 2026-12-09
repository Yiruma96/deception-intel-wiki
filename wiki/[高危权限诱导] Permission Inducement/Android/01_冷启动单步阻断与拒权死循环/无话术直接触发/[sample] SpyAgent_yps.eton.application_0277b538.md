# [sample] SpyAgent 阿拉伯语来电识别工具零文案串联设备管理员与无障碍全量键盘记录样本剖析（0277b538）

* **攻击类型**：高危权限诱导（Android 零引导文案透明 Activity 强跳链 · 设备管理器拒权无条件直跳无障碍 · 全量输入事件监听窃密）
* **活跃时间与地区**：2018 年样本 · 面向阿拉伯语用户群体（桌面伪装为阿拉伯语来电识别工具） · 关联母事件：[SpyAgent 伪装实用工具窃密案](<./[事件] SpyAgent伪装政务银行与流媒体应用诱授相册权限并用OCR窃助记词.md>)
* **涉事软件与样本**：伪装应用名（阿拉伯语）`كشف رقم واسم المتصل المجهول`（意为「识别未知来电号码与姓名」） · 包名 `yps.eton.application` · 恶意家族 `SpyAgent` · 体积 `2,493,422` 字节 · `res/raw` 内嵌二阶段合法诱饵 APK（`كشف المتصل المجهول_8.0_apk-dl.com`） · 无障碍服务类 `yps.eton.application.k` · C2 `samire[.]ddns[.]net:2020` · 共现高危权限包括 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`（Manifest 共 33 项权限） · SHA-256 `0277b5385bcc033e01966990d356dc643814828e23c4a51be3bc7d1629545c5c` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyAgent_0277b5385bcc033e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明空 Activity 启动、批量权限复核与内嵌诱饵释放

* **行为序列与强迫交互**：
  1. 样本以阿拉伯语“识别未知来电号码与姓名”工具为名诱骗安装，入口 `yps.eton.application.M` 使用 `Theme.Translucent.NoTitleBar` 透明主题且完全不调用 `setContentView()`，全包不存在任何 Dialog、WebView 或应用内文字引导（Zero-Text Jump）。
  2. 真机冷启动首先由系统弹出旧版应用批量权限复核页 `ReviewPermissionsAct`（`Choose what to allow كشف رقم واسم المتصل المجهول to access`），一次性默认开启 `Camera`、`Files and media`、`Call logs`、`SMS`、`Contacts`、`Microphone`、`Phone`、`Location` 共 8 项高敏权限并引导点击 `Continue`。
  3. 同时冷启动在后台线程 `M$1` 中尝试从 `res/raw` 目录释放并拉起安装内嵌的二阶段合法诱饵 APK（`كشف المتصل المجهول_8.0_apk-dl.com`），以此转移受害者注意力。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装名称（全包无应用内自建引导文案，仅在桌面与系统授权标题呈现伪装名）】**
> * `"كشف رقم واسم المتصل المجهول"`（阿拉伯语应用伪装名，直译：「识别未知来电号码与姓名」）

![阶段 1 实景（本机实拍）：SpyAgent 样本（0277b5385bcc）在系统权限复核页 ReviewPermissionsAct 批量请求相机、文件媒体、通话记录、短信、联系人、麦克风、电话与位置 8 项权限的原图](../../../../assets/samples/android/0277b5385bcc_raw_frame.png)

#### 阶段 2：设备管理员强索权限与“拒绝无效”直跳无障碍死循环

* **行为序列与强迫交互**：
  1. 入口 `M.onCreate` 直接拉起系统 `ADD_DEVICE_ADMIN` 设备管理员授权页（`Activate device admin app?`），且将说明参数 `ADD_EXPLANATION` 留空（`""`）；真机页面先弹出旧版 Android 兼容警告框（`This app was built for an older version of Android...`），关闭后显示可执行的破坏性权限：`Erase all data`（恢复出厂设置清除数据）与 `Lock the screen`（控制锁屏）。
  2. 在 `M.onActivityResult` 中存在等价跳转逻辑 `if (resultCode == -1) a(); else a();`——无论用户同意激活还是点击 `Cancel` 拒绝设备管理器，都会立刻触发 `M#a()` 禁用自身桌面图标并直接跳转至系统 `ACTION_ACCESSIBILITY_SETTINGS` 无障碍列表页。
  3. 在系统 `Accessibility` 页面中，`DOWNLOADED APPS` 下方可见该阿拉伯语应用（状态 `Off`），并伴随系统崩溃框；真机拒权测试实证：用户从无障碍列表返回拒权后 +2.0s，样本仍触发 `RELAUNCHED_A11Y_SETTINGS` 再次拉起无障碍设置页。
* **真实诱骗原话 / 界面文案**：应用内未设置文字引导，全程依靠透明 Activity 连续拉起系统 `DeviceAdminAdd` 与 `Accessibility` 页面实施强迫交互。

![阶段 2 实景（本机实拍）：SpyAgent 样本（0277b5385bcc）从批量权限复核、设备管理员拒权到强制跳转并重复拉起无障碍设置页（RELAUNCHED_A11Y_SETTINGS）的 7 步 UTG 流转图](../../../../assets/samples/android/0277b5385bcc_utg_storyboard.png)

#### 阶段 3：无 XML 能力位声明实现全量键盘与界面输入外传

* **行为序列与强迫交互**：
  1. 无障碍服务类 `yps.eton.application.k` 在静态配置中完全不声明 `accessibility-service` XML 与 `description`，`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`。
  2. 获权后，服务 `k` 通过 `onAccessibilityEvent` 直接读取各应用控件文本与时间戳，并按固定 `key_logger` 格式将捕获内容外传至 `samire[.]ddns[.]net:2020`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与壳层特征**：未加壳标准 APK（1 个 `classes.dex`，共 `651,600` 字节，全包体积 `2,493,422` 字节），包含 `res/raw` 内嵌诱饵 APK；Manifest 声明 33 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`CALL_PHONE`、`CAMERA`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`。
* **关键代码锚点与拒权死循环逻辑**：
  * `yps.eton.application.M#onCreate` / `M#b`：透明主题无布局初始化并请求设备管理员权限（`ADD_EXPLANATION=""`）。
  * `yps.eton.application.M#onActivityResult`：`if (resultCode == -1) a(); else a();` 双分支等价，拒权后仍调用 `M#a` 隐藏桌面入口并跳转 `ACTION_ACCESSIBILITY_SETTINGS`。
  * `yps.eton.application.k#onAccessibilityEvent`：无 XML 能力位声明下采集输入事件。
* **字符串与 C2 外联配置**：
  * `res/values/strings.xml`：`host=samire[.]ddns[.]net,2020`、`group_properties=11111110`。
  * 键盘记录上报格式化串：`Package Name:= %s ... Text:= %s ... ###--- End ---###` 及 `"key_loggerfxf0x4x4x0fxfonlinec0c1c3a2c0c1c"`。
  * 真机 UTG 复现记录：`5` 节点 / `4` 边，拒权结论 `RELAUNCHED_A11Y_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **关联事件档案**：
  * [SpyAgent 伪装实用工具窃密案](<./[事件] SpyAgent伪装政务银行与流媒体应用诱授相册权限并用OCR窃助记词.md>)
* **真实下载样本**：
  * SHA-256：`0277b5385bcc033e01966990d356dc643814828e23c4a51be3bc7d1629545c5c`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyAgent_0277b5385bcc033e.apk`
  * 本机持久化归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyAgent__0277b5385b.apk`
  * 真机 UTG 与静态审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyAgent__0277b5385b`
