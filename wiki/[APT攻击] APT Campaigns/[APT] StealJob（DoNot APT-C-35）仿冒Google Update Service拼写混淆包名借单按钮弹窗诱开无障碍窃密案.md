# [APT] StealJob（DoNot APT-C-35）仿冒Google Update Service拼写混淆包名借单按钮弹窗诱开无障碍窃密案

* **攻击类型**：南亚国家级 APT 定向移动间谍攻击（拼写形近字包名与系统更新品牌三位一体伪装 + 不可取消单按钮强阻断弹窗 / 假兼容检测与假自动卸载心理陷阱 + 无障碍服务全屏文本采集与键盘记录）
* **活跃时间与地区**：2018–2019 年持续活跃（360 威胁情报中心于 2019 年披露，本地在野样本跨 2018–2019 年多批次捕获） · 面向南亚高价值政军及特定社群（如锡克教群体 `Sikh Net`）定向投递 · 具体受害人数与涉案资金规模原始报告未披露
* **涉事软件与样本**：
  * **样本 1：`StealJob`（`Google Update Service` · 形近字包名 `com.update.gooqle`）**：`2019`，体积 `1,040,491` 字节（1 DEX `434,208` 字节，24 项权限），桌面名/服务名/描述均设为 `Google Update Service`，无障碍服务类 `com.jgoogle.android.gservicekns.nine.ninere`；SHA-256：`d86e540090342256986bfb56795f5d6ae3a3fb2814c2a3f3f85d8fb98929fcf9`
  * **样本 2：`StealJob`（`Update Service` · 假兼容检测与假自动卸载陷阱）**：包名 `com.update.android.v2.test3`（`2019`），体积 `4,499,895` 字节（1 DEX `8,203,072` 字节，21 项权限），桌面名与无障碍回落显示名 `Update Service`，服务类 `com.simpleapp.accessibility.CoreAccessibilityService`；SHA-256：`745fdbf7c78d971e0e82ee22861fc6279301aaae1683b7f5c06babc5bafd94ac`
  * **样本 3：`StealJob`（`Google Play Services` · 形近字包名 `googie.comhm.carier`）**：`2019`，`targetSdk=22`，22 项权限，体积 `1,296,290` 字节（1 DEX `2,173,848` 字节），服务类 `com.system.android.updaute.nine.ninere`；伪造证书 `CN=Tiffany Hallum, OU=dopm, O=Brian, C=cu`；C2 地址 `param.drivethrough.top:6000`；SHA-256：`b59675f67358606ffe1af42911aec3c7223e6b7ab7f024682a4ab48026d51ddc`
  * **样本 4：`DoNot` 伪造品牌（`Google Play Service` · Haldiram 证书）**：包名 `sops.system.android.gservicejm`（`2018`，`targetSdk=22`，22 项权限），体积 `1,201,902` 字节（1 DEX `2,192,676` 字节），服务类 `sops.system.android.gservicejm.nine.ninere`；签名证书暴露南亚运营特征：`CN=Haldiram, OU=Namkeen, O=Haldiram's, L=no, ST=Spain, C=null`；SHA-256：`5e8f956911ea2980afc7d95afcedd19e7828ee861c5df8c857cf3a7141e81f84`
  * **样本 5：`DoNot` 单按钮仿冒（`Google Play Services Instant Apps`）**：包名 `com.system.android.gservicechat`（`2018`，`targetSdk=22`，22 项权限），体积 `1,418,168` 字节（1 DEX `2,196,344` 字节），服务类 `com.system.android.gservicechat.nine.ninere`；签名证书 `CN=Android Debug, O=Android, C=US`；SHA-256：`89209624cd354749a520bff574eb1d1f73ef6f17727ccf530c6c3ab71e9408dc`
  * **样本 6：`DoNot` 零界面潜伏型（`Google Play Services` · 伪造 Brian Acton 证书）**：包名 `com.system.android.updateleica`（`2018`，`targetSdk=22`，22 项权限），体积 `1,296,213` 字节（1 DEX `2,175,744` 字节），服务类 `com.system.android.updateleica.nine.ninere`；伪造 WhatsApp 联合创始人证书 `CN=Brian Acton, OU=WhatsApp Inc., O=Engineering, L=US, ST=California, C=95050`；快捷方式名 `ServiceUpdate`；SHA-256：`920f18c5ffb59856deccf2d984ab07793fefeea9a5a45d1e8a94a57da9d2347c`
  * **样本 7：`Boogr / DoNot` 定向社群诱饵（`Sikh Net` · 同私钥 Brian Acton 证书 + 三星更新掩护类）**：包名 `com.system.android.sikhnet`（`2018`，`targetSdk=22`，22 项权限），DEX 体积 `2,172,860` 字节，内嵌 16 个 `com.samsung.android.updater` 骨架类；复用完全一致的 `CN=Brian Acton, OU=WhatsApp Inc.` 伪造证书；WebView 远端诱饵地址 `http://www.thaidateclub.com/gallery0.htm`；AES-128 密钥硬编码种子 `"this is agdfhgdfh key"`；SHA-256：`9ef7031c21675175d39c99e0afa32d9e1a99b53572ae014126bd8374ead4f708`
  * **共现高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`WRITE_SETTINGS`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉投递、拼写形近字包名与品牌三位一体伪装

* **行为序列与强迫交互**：
  1. DoNot Team（APT-C-35）针对南亚特定目标投放伪装为 Google 官方更新或服务组件的恶意 APK，在包名层采用高度迷惑的拼写形近字欺骗：例如使用 `com.update.gooqle`（小写 `q` 冒充 `g`）、内部代码包 `com.jgoogle.android.gservicekns`、以及 `googie.comhm.carier`（小写 `i` 冒充 `l`）和 `com.system.android.updaute`；另有多款样本直接盗用 `com.system.android.*` 前缀或内嵌 16 个 `com.samsung.android.updater` 类掩护身份。
  2. 在 `AndroidManifest.xml` 与 `strings.xml` 中，攻击者将桌面应用名、`android:label` 与无障碍服务描述 `android:description` 三者全部指向同一个字符串（如 `"Google Update Service"`、`"Google Play Service"` 或 `"Google Play Services Instant Apps"`），彻底隐瞒真实读取屏幕与键盘记录用途。
  3. 面向宗教/社群目标的变种（`Sikh Net` `9ef7031c`）则以良性社区资讯应用 `Sikh Net` 为外衣，冷启动加载 `WebView` 渲染远端 HTTP 页面 `http://www.thaidateclub.com/gallery0.htm`（标题先显示 `"Loading..."` 再改为 `"Sikh Net"`），借助远端页面与系统列表中的同名条目配合社工诱骗。
* **真实诱骗原话 / 界面文案**：

> **【三方统一伪装的系统品牌名称与无效隐私承诺】**
> * `"Google Update Service"`（桌面图标名、无障碍服务名与系统设置描述三处统一显示）
> * `"Google Play Service"` / `"Google Play Services"` / `"Google Play Services Instant Apps"`（多批次样本盗用的 Google 官方服务名）
> * `"Update Service"`（`745fdbf7` 样本桌面与系统无障碍列表回落显示名称）
> * `"Sikh Net"` / `"Loading..."`（`9ef7031c` 定向社群诱饵应用显示名称与 WebView 标题栏加载文案）
> * `"We use this service to access notifications intended for this App. We DONT collect any other info."`（`745fdbf7` `strings.xml` 中预置但刻意未被 `myserviceconfig.xml` 引用的“死文案”——我们使用此服务访问本应用的专属通知，我们不收集任何其他信息。）

#### 阶段 2：冷启动前置权限收割与强阻断 / 伪兼容变脸诱导

DoNot 武器库在实际投递中并存“强阻断弹窗型”、“伪兼容检测变脸型”与“零界面被动等待型”三类战术变体：

* **行为序列与强迫交互**：
  1. **变体一：旧版 SDK 批量索权 + 单按钮不可取消强阻断弹窗（`d86e5400` / `89209624` / `5e8f9569`）**：
     * 受害者安装并点击 `Google Update Service` 等图标后，在 `targetSdk=22` 环境下先触发系统运行时权限页一次性索取短信、文件媒体、联系人、通话记录、电话、麦克风与定位 7 大敏感权限组。
     * 随后 `MainActivity.onCreate()` 立即检查 `Settings.Secure.enabled_accessibility_services`（`5e8f9569` 样本先在后台铺垫 `"Your Device is not Supported as of now."` / `"Application is now Uninstalling."` 的恐吓文本）。一旦发现无障碍服务未启用，立即通过 `AlertDialog.Builder` 弹出 `setCancelable(false)` 且**仅含单一 `"Ok"` 按钮**的原生强阻断弹窗，屏蔽返回键与外部点击，迫使用户点击 `"Ok"` 直跳系统 `android.settings.ACCESSIBILITY_SETTINGS` 页面。
  2. **变体二：3.5 秒假机型兼容检测原地变脸弹窗（`745fdbf7` `Update Service`）**：
     * `MainActivity.onCreate()` 立即调用 `showDialog()` 弹出透明底圆角卡片 `CardView` 弹窗（`dialog_one.xml`，`setCancelable(false)`），显示 `"INFORMATION"`、动态读取设备型号拼接的 `"Checking <Build.MODEL> Compatibility"`、`"Please Wait.."` 与转圈进度条（此时 `Okay` 按钮为隐藏态 `visibility=gone`，没有任何可操作出口）。
     * `3.5` 秒后，`Handler` 延时回调 `MainActivity$2.run()` 隐藏进度条与检测文字，在同一弹窗中原地切换为强制索权文案（原文故意或疏忽拼写为 `Accessiblity`）并显示唯一的 `"Okay"` 按钮，点击后即调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 并置标记 `acccheck=true`。
  3. **变体三：零引导静态潜伏型（`920f18c5` / `b59675f6`）**：
     * `MainActivity.onCreate()` 不加载任何引导界面或设置跳转，仅静默拉起后台 `ten` 服务并在 `onPause`/`onBackPressed`/`onDestroy` 瞬间隐藏图标，将伪装成 `"Google Play Services"` 的无障碍服务静置在系统列表中，等待通过外部社工话术诱导受害者自行前往系统设置开启。
* **真实诱骗原话 / 界面文案**：

> **【单按钮不可取消强阻断弹窗原文（`d86e5400` / `5e8f9569` / `89209624`）】**
> * `"Please enable 'Accessibility' for 'Google Update Service' to get this working. Tap on 'Ok' to go to Accessibility Settings."`（请为“Google Update Service”开启“无障碍”功能以便其正常工作。点击“Ok”前往无障碍设置。）
> * `"Please enable 'Accessibility' for 'Google Play Service' to get this working. Tap on 'Ok' to go to Accessibility Settings."`（`5e8f9569` 变体原话——请为“Google Play Service”开启“无障碍”功能以使其正常工作。点击“Ok”前往无障碍设置。）
> * `"Please enable 'Accessibility' for 'Google Play Services Instant Apps' to get this working. Tap on 'Ok' to go to Accessibility Settings."`（`89209624` 变体原话——请为“Google Play Services Instant Apps”开启“无障碍”功能以使其正常工作。点击“Ok”前往无障碍设置。）
> * 按钮文案：`"Ok"`（确定）
>
> **【背景恐吓掩护文案（`5e8f9569` `activity_main.xml`）】**
> * `"Your Device is not Supported as of now."`（您的设备目前不受支持。）
> * `"Application is now Uninstalling."`（应用正在卸载中。）
>
> **【3.5 秒假兼容检测变脸弹窗原文（`745fdbf7` `dialog_one.xml`）】**
> * `"INFORMATION"` / `"Checking <Build.MODEL> Compatibility"` / `"Please Wait.."`（信息 / 正在检查 `<机型>` 兼容性 / 请稍候……）
> * `"You must enable Accessiblity for 'Update Service' to use this application properly"`（3.5 秒后变脸文案——你必须为“Update Service”启用无障碍功能，才能正常使用本应用）
> * 按钮文案：`"Okay"`（确定）

#### 阶段 3：拒权惩罚、假自动卸载心理闭环与自毁桌面图标隐身

* **行为序列与强迫交互**：
  1. **拒权或退出即抹除桌面入口（`d86e5400` / `5e8f9569` / `920f18c5`）**：在 `d86e5400`、`5e8f9569` 等样本中，一旦用户触发 `onBackPressed` 或 `onDestroy`（或 `920f18c5` 触发 `onPause`），`MainActivity#a()` / `removeShortcut()` 立即调用 `PackageManager.setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 禁用自身 Launcher 组件，同时广播 `com.android.launcher.action.UNINSTALL_SHORTCUT`（如卸载名为 `"ServiceUpdate"` 的快捷方式）抹除桌面图标。真机点击拒绝后，页面亦会陷入空白 `MainActivity` 无任何正常业务出口，彻底阻止受害者再次打开应用复核或撤权。
  2. **“假自动卸载”双重心理陷阱（`745fdbf7`）**：
     * 若用户未点 `Okay` 而直接按返回/Home 离开（`onStop` 时 `acccheck=false`），程序立即调用 `ActivityUtil.removeMainActivityFromLauncher()` 抹掉桌面图标。
     * 一旦用户从系统无障碍设置页返回（触发 `onResume`，**且代码根本不校验无障碍是否真开启**），或冷启动 15 秒兜底定时器触发，`MainActivity` 立即弹出不可取消的 `dialog_two.xml` 弹窗，声称设备不支持该应用、将自动卸载，并刻意叮嘱“不要切换到任何其他应用”，同时弹出 Toast 提示正在卸载并跳转至假卸载进度页面 `Activity_Unknown`。
     * `Activity_Unknown` 展示 `"Uninstalling..."` 进度条、`CANCEL` / `DONE` 按钮，并在 2 秒后或点击按钮时将状态切换为 `"App Uninstalled"`，随后调用 `setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 禁用 `MainActivity` 与 `Activity_Unknown` 组件。受害者看到图标消失并收到“已卸载”提示后深信应用已被清除，实则后台进程与无障碍服务完整存活。
* **真实诱骗原话 / 界面文案**：

> **【`745fdbf7` 返回后“假自动卸载”恐吓弹窗、Toast 与假卸载页面原文】**
> * `"<Build.MODEL> Does not support this application. Don't worry application will uninstall automatically."`（`<机型>` 不支持本应用。别担心，应用将自动卸载。）
> * `"Note : Don't switch to any other application. "`（注意：不要切换到任何其他应用。）
> * `"Application Not Supported By Your Device. Uninstall in Progress.."`（Toast 提示——你的设备不支持本应用，正在卸载……）
> * `"Uninstalling..."` → `"App Uninstalled"` / 按钮 `"CANCEL"` · `"DONE"`（假卸载页进度文案与按钮——正在卸载…… → 应用已卸载）

#### 阶段 4：全屏文本采集、全局键盘记录与加密外传

* **行为序列与强迫交互**：
  1. **全应用界面读取与输入记录**：各 StealJob/DoNot 变体无障碍服务（`ninere` / `CoreAccessibilityService`）均配置 `canRetrieveWindowContent=true`，全局通配监听所有应用（未限定 `packageNames`），捕获 `TYPE_VIEW_CLICKED`、`TYPE_VIEW_FOCUSED`、`TYPE_VIEW_TEXT_CHANGED`（`16`）、`TYPE_WINDOW_STATE_CHANGED`（`32`）及 `TYPE_WINDOW_CONTENT_CHANGED`（`2048`）事件，在 `onAccessibilityEvent()` 中按前台包名持续记录输入文本、页面控件文本与 WebView 内容（`745fdbf7` 通过 `KEY_LOG` 广播上报，`89209624` 写入 `files/keys.txt`）。
  2. **多维情报窃密与持久化保活**：除无障碍键盘记录外，恶意后台服务 `ten` 同时利用前置获取的高危权限窃取短信（`sms.txt`）、联系人（`contacts.txt`）、通话记录（`CallLogs.txt`）、账户信息（`accounts.txt`）、设备位置与麦克风录音。例如 `b59675f6` 通过 Socket 线程 `ten$runto#two` 硬编码连接 `param.drivethrough.top:6000` 上报 `IMEI` 与已启用服务列表后批量回传文件；`9ef7031c` 则利用硬编码种子 `"this is agdfhgdfh key"` 经 `SHA1PRNG` 派生 AES-128 密钥加密外传，并在 `ten.onDestroy()` 中借助 `AlarmManager` 实现 20 秒自重拉保活。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（窃密与数据回传均在桌面图标隐藏后的后台静默完成）。

---

### 真实样本静态逆向与代码对抗特征

* **冷启动无障碍判定与单按钮阻断逻辑（`d86e5400` / `5e8f9569` / `89209624`）**：
  * 入口类 `MainActivity#onCreate`：先启动后台服务 `ten`（或注册 `job_demo_tag` 周期任务），随后调用 `isAccessibilitySettingsOn()` / `a(Context)` 读取 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services` 比对自身服务类名；未启用则构建 `AlertDialog.Builder` 并设置 `setCancelable(false)` 与单一 `setPositiveButton("Ok", ...)`。
  * 点击跳转点：`MainActivity$1#onClick`（或 `MainActivity$2#onClick`）直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。
* **假兼容检测与假自动卸载组件自禁用链路（`745fdbf7`）**：
  * 弹窗布局：`res/layout/dialog_one.xml`（透明底 300dip `CardView`）与 `res/layout/dialog_two.xml`；假卸载页 `com.simpleapp.activities.Activity_Unknown`（`res/layout/activity_unkown.xml`）。
  * 延时与兜底控制：`MainActivity$2#run`（3,500ms 延时切换文本并显示 `Okay` 按钮）、`MainActivity$1#run`（15,000ms 延时兜底跳假卸载页）、`Activity_Unknown$1#run`（2,000ms 后调用 `PackageManager.setComponentEnabledSetting(getComponentName(), COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 禁用组件）。
* **数字英文类名混淆、无障碍 XML 与签名图谱特征**：
  * **类名混淆特征**：家族代码普遍将核心组件命名为数字英文谐音（如 `nine.ninere`、`ten.ten`、`ten$runto`、`hundred`、`one.onere`、`eight.eightre`、`sixty`、`Nintythree`）。
  * **无障碍配置（`res/xml/accessibility.xml` / `myserviceconfig.xml`）**：统一声明 `canRetrieveWindowContent="true"`，监听 `typeViewClicked|typeViewFocused|typeViewTextChanged|typeWindowStateChanged` 或 `typeAllMask`，`isAccessibilityTool=False`，且 `android:description` 直接复用 `@string/app_name` 或留空。
  * **跨样本伪造证书关联铁证**：`DoNot` 样本 `920f18c5` 与 `Boogr` 社群定向样本 `9ef7031c` 共享完全一致的伪造 WhatsApp 联合创始人自签证书（`CN=Brian Acton, OU=WhatsApp Inc., O=Engineering, ST=California, C=95050`），且 `9ef7031c` 在 DEX 中额外打包 16 个 `com.samsung.android.updater` 骨架类（`BuildConfig`、`R`、`R$anim` 等）作为静态掩护；`5e8f9569` 则携带暴露南亚运维背景的 `CN=Haldiram, OU=Namkeen, O=Haldiram's` 证书。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [360 Threat Intelligence Center: StealJob: New Android Malware Used by DoNot APT Group](https://ti.360.net/blog/articles/stealjob-new-android-malware-used-by-donot-apt-group-en/)
  * [360 Threat Intelligence Center: Analysis of DoNot Android Sample](https://ti.360.net/blog/articles/analysis-of-donot-andriod-sample/)
* **真实下载样本**：
  * **StealJob `com.update.gooqle`（单按钮强阻断 + 拒权自隐身）**：SHA-256：`d86e540090342256986bfb56795f5d6ae3a3fb2814c2a3f3f85d8fb98929fcf9` | 本地归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\StealJob__d86e540090.apk`
  * **StealJob `Update Service`（3.5 秒假兼容检测 + 假自动卸载陷阱）**：SHA-256：`745fdbf7c78d971e0e82ee22861fc6279301aaae1683b7f5c06babc5bafd94ac` | 本地归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\StealJob__745fdbf7c7.apk`
  * **StealJob `googie.comhm.carier`（形近字包名 + `param.drivethrough.top` C2）**：SHA-256：`b59675f67358606ffe1af42911aec3c7223e6b7ab7f024682a4ab48026d51ddc` | 本地归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\StealJob__b59675f673.apk`
  * **Boogr / DoNot `Sikh Net`（伪造 Brian Acton 证书 + 16 个三星更新类）**：SHA-256：`9ef7031c21675175d39c99e0afa32d9e1a99b53572ae014126bd8374ead4f708` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Boogr-DoNot-Cluster_9ef7031c21675175.apk`
  * **DoNot `Google Play Services`（伪造 Brian Acton 证书 + 零引导静默键录）**：SHA-256：`920f18c5ffb59856deccf2d984ab07793fefeea9a5a45d1e8a94a57da9d2347c` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-APT-C-35_920f18c5ffb59856.apk`
  * **DoNot `Google Play Service`（Haldiram 证书 + 获权自删快捷方式）**：SHA-256：`5e8f956911ea2980afc7d95afcedd19e7828ee861c5df8c857cf3a7141e81f84` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-APT-C-35_5e8f956911ea2980.apk`
  * **DoNot `Google Play Services Instant Apps`（单按钮强阻断键录）**：SHA-256：`89209624cd354749a520bff574eb1d1f73ef6f17727ccf530c6c3ab71e9408dc` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-APT-C-35_89209624cd354749.apk`
