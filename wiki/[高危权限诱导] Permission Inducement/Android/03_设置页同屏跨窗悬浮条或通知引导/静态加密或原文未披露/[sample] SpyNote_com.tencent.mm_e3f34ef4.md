# [sample] SpyNote 盗用微信包名叠加 RIZALVIA 自签名证书的远控样本（e3f34ef4）

* **攻击类型**：Android 远控木马 / 伪装包名与高危权限诱导（无障碍服务滥用、悬浮窗跨窗诱导、远程控制与短信窃密）
* **活跃时间与地区**：2026 年 11 月 19 日（MalwareBazaar 首次捕获时间 `2026-11-19 14:26:34`） · 目标面向微信生态用户（归档元数据未披露具体地域受害人数与涉案金额）
* **涉事软件与样本**：伪装包名 `com.tencent.mm`（盗用微信官方包名，应用显示名 `app_name` 为空字符串 `""`） · 恶意家族 `SpyNote`（`SpyNote / SpyMax` 系） · 原始样本文件名 `fcafb9253cf1bc18731459cbf483de44.apk`（体积 `3,104,834` 字节） · 自签名证书 `META-INF/RIZALVIA.RSA` · 声明 28 项权限（涵盖 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`FOREGROUND_SERVICE`） · SHA-256 `e3f34ef496279c2f513f7f14fce72b75790c3ba4c1e6a1cb07593f1129743b7e` · 本地归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_e3f34ef49627_e3f34ef496279c2f513f7f14fce72b75790c3ba4c1e6a1cb07593f1129743b7e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_e3f34ef496279c2f.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：包名伪装、RIZALVIA 证书自签与侧载分发

* **行为序列与强迫交互**：
  1. 攻击者构建恶意 APK（`fcafb9253cf1bc18731459cbf483de44.apk`），将包名设置为微信官方包名 `com.tencent.mm`，同时使用特色自签名证书 `META-INF/RIZALVIA.RSA` 签署，并将应用显示名称 `app_name` 置为空字符串 `""`。
  2. 样本 `minSdk=16`、`targetSdk=25`，通过第三方渠道侧载安装后，在系统桌面与已安装列表呈空白名称状态，配合静态包零明文 DEX（`dex_count=0`）规避静态特征查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：启动诱导与前置风险告警引导（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 静态关键词检索在样本中命中 `accessibility`、`pin`、`install`、`overlay` 等诱骗语义词汇，未直接检出明文外联 C2 URL。
  2. 参照 SpyNote 家族同行为序列，应用启动后通常以假冒系统更新、安全故障告警或设备性能优化提示作为前置诱饵，引导受害者进入系统权限配置界面（由于本样本 `dex_count=0`，实际页面对话文本未能从静态字节直接还原）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（本机实拍 · 同行为序列界面参照）：伪造系统安全扫描与设备告警前置诱导流转参照（画面实景：8 步真机状态流转，伪装杀毒扫描告警页显示 RISKY/IN DANGER 风险提示并诱导点击底部 GRANT/ENABLE NOW 开启高危防护权限）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：系统无障碍列表跨窗催权与后台保活驻留（同行为序列界面参照）

* **行为序列与强迫交互**：
  1. 清单声明 `SYSTEM_ALERT_WINDOW` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`，底层关键字检测命中 `BIND_ACCESSIBILITY_SERVICE` 与 `AccessibilityService`。
  2. 参照同序列跨窗诱导流程，木马在系统无障碍或应用设置页面上方压栈显示悬浮引导通知卡片与后台运行确认框，诱导用户开启权限及允许始终在后台运行，并在获权后通过前景服务（`FOREGROUND_SERVICE`）与后台任务调度组件维持持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（本机实拍 · 同行为序列界面参照）：系统无障碍列表页顶部并发叠加跨窗引导卡片与后台保活弹窗参照（画面实景：顶部白色通知卡片显示 Install-app 与 Update/Attention required，背景为列出 Install-app、media player(Off) 的设置页，中央弹出 Let app always run in background? 对话框，含 Deny/Allow 按钮）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：远控控制面板与音视频、短信、通话窃密能力

* **行为序列与强迫交互**：
  1. 从清单注册的组件拓扑可见，样本包含 `com.example.reverseshell2.controlPanel`、`com.example.reverseshell2.MainActivity`、`com.example.reverseshell2.jobScheduler`、`com.example.reverseshell2.Payloads.audioManager`、`com.example.reverseshell2.Payloads.videoRecorder` 与 `genoms.filter.mega.SCRActivity`、`genoms.filter.mega.MainReflectorScan` 等远控控制与载荷组件。
  2. 结合声明的 `READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO` 与 `REQUEST_INSTALL_PACKAGES` 等 28 项权限，木马在能力边界上覆盖远程控制、音视频录制、短信与通话记录窃密及二次安装投递（受限于 `dex_count=0`，具体代码执行逻辑尚待动态环境核验）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础包体、证书与静态边界**：
  * 体积 `3,104,834` 字节；`minSdk=16`、`targetSdk=25`；`Flutter libapp.so = False`、`UniApp = False`、内置 WebView 资产 = `False`。
  * `dex_count=0` 且无 `.so` 文件，未在静态资源中提取到明文外联 URL；签名文件为特色自签证书 `META-INF/RIZALVIA.RSA`，可作为区分同批次变体的稳定身份标识。
* **声明的高危权限清单（共 28 项，关键项摘录）**：
  * `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`（底层权限关键字命中；常规清单服务项字段标示为 `False`，无独立 XML 配置文件）
  * `android.permission.SYSTEM_ALERT_WINDOW`、`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.FOREGROUND_SERVICE`
  * `android.permission.CALL_PHONE`、`android.permission.CAMERA`、`android.permission.READ_CONTACTS`、`android.permission.READ_SMS`、`android.permission.SEND_SMS`、`android.permission.READ_CALL_LOG`、`android.permission.RECORD_AUDIO`
* **核心组件拓扑（Activities 与 Services 实测枚举）**：
  * **Activities（前 12 个）**：
    * `genoms.filter.mega.SCRActivity`
    * `com.system.myapplication.Jvm.LocalFragment`
    * `genoms.filter.mega.ISzoggpQ1843`
    * `genoms.filter.mega.roupkMNZ1851`
    * `genoms.filter.mega.MURBmlsqefY1844`
    * `com.system.myapplication.MainActivty`
    * `com.example.reverseshell2.controlPanel`
    * `com.example.reverseshell2.MainActivity`
    * `com.appser.refermwatershedqhelicopterrargumentslhellfownerksurveysespeechzfreighttfireplaceyiraqiqoccurreda18`
    * `com.appser.activityadm`
    * `genoms.filter.mega.kRqLplzn1846`
    * `genoms.filter.mega.wIoQrhreDacd1845`
  * **Services（前 10 个）**：
    * `com.example.reverseshell2.jobScheduler`
    * `com.example.reverseshell2.Payloads.audioManager`
    * `com.example.reverseshell2.Payloads.videoRecorder`
    * `genoms.filter.mega.hFyupDANpcdool1838`
    * `genoms.filter.mega.rskwKnkEJt1848`
    * `com.system.myapplication.Activities.dcteat`
    * `genoms.filter.mega.zIwIaRMbL1852`
    * `com.evernote.android.job.gcm.PlatformGcmService`
    * `genoms.filter.mega.MainReflectorScan`
    * `com.system.myapplication.Adapters.adapinr`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（e3f34ef496279c2f513f7f14fce72b75790c3ba4c1e6a1cb07593f1129743b7e）](https://bazaar.abuse.ch/sample/e3f34ef496279c2f513f7f14fce72b75790c3ba4c1e6a1cb07593f1129743b7e/)
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/e3f34ef496279c2f513f7f14fce72b75790c3ba4c1e6a1cb07593f1129743b7e/`
  * 完整 SHA-256：`e3f34ef496279c2f513f7f14fce72b75790c3ba4c1e6a1cb07593f1129743b7e`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_e3f34ef49627_e3f34ef496279c2f513f7f14fce72b75790c3ba4c1e6a1cb07593f1129743b7e.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_e3f34ef496279c2f.apk`
