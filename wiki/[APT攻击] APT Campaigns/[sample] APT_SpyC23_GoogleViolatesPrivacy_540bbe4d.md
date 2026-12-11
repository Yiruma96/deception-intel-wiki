# [sample] APT_SpyC23_GoogleViolatesPrivacy_540bbe4d（APT-C-23 中东间谍软件 SpyC23：冒充 Google 强制开启无障碍并反向抹黑关闭 Play Protect）

* **攻击类型**：国家级 APT 移动端定向间谍行动（仿冒系统更新与 Google 官方身份 + 冷启动 2 秒无跳过不可取消弹窗 + 返回键吞没死循环逼开 `Enable Protection` 无障碍服务 + 反向抹黑“Google 侵犯隐私”诱导关闭 Google Play Protect + 国产 OEM 自启保活深链与全量通信监控）
* **活跃时间与地区**：2020 年（ESET WeLiveSecurity 于 2020 年 9 月 30 日披露该 `SpyC23` 演进分支） · 中东地区定向渗透目标（APK 内含英文 `res/values/strings.xml` 与阿拉伯语 `res/values-ar/strings.xml` 本地化版本） · 样本体积 `10,750,585` 字节（未加壳单 DEX 共 `5,848,496` 字节，`targetSdk 22`）
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：`Arid Viper`（`APT-C-23`）/ `SpyC23`（`SpyC23-APT-C-23`）
  * **包名与三方身份错配**：包名 `com.ashions.apps` | 桌面显示名 `ANDROID UPDATES`（`@string/app_end_name` / `@string/app_name`）| 启动器图标 `@drawable/jetpack` | 引导弹窗宣称身份 `Google` | 无障碍服务类 `com.ashions.apps.jav.opp.se.ACCService`（系统无障碍列表显示名 `Enable Protection`，无 `android:description`）
  * **签名证书主题**：`CN=Savannah Conner, OU=Amanda Waite, O=Amanda Waite, L=Elize, ST=Elize`
  * **声明高危权限**（Manifest 实测声明 33 项权限）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DISABLE_KEYGUARD`、`FOREGROUND_SERVICE`、`RECEIVE_BOOT_COMPLETED` 等
  * **实样 SHA-256 与本地样本总库路径**：`540bbe4d507b0e3691922d97fe1ff62c4e7668b3f1b6c3997083a1c49615e068`（本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23-APT-C-23_540bbe4d507b0e36.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒“安卓更新”落地与冷启动 2 秒自动逼权

* **行为序列与强迫交互**：
  1. 恶意应用以 `ANDROID UPDATES` 为桌面名称、`@drawable/jetpack` 为图标安装落地，主入口 `com.ashions.apps.jav.staropp.act.MainActivity` 启动后在界面呈现 `ProgressBar` 与文字，营造正在执行系统更新的假象。
  2. 无需任何用户点击交互，`MainActivity.onCreate()` 内直接通过 `new Handler(Looper.getMainLooper()).postDelayed(new c(this), 2000L)` 设定 2 秒定时器；到期后由 `c.run()` 触发 `MainActivity.c()`，自动弹出原生 `androidx.appcompat.app.AlertDialog`。
  3. 该弹窗调用 `setCanceledOnTouchOutside(false)` 禁止点击外部关闭，且仅设置单一正向按钮 `OK`，不提供“取消”、“拒绝”或“稍后再说”出口；内容谎称“应用无障碍是一个 Google 应用”，以“不启用则无法接收 Google 提示”诱导授权。
* **真实诱骗原话 / 界面文案**：

> **【桌面显示名与冷启动“冒充 Google”引导弹窗（`res/values/strings.xml` 英文原文与中文直译）】**
> * 桌面名称（`app_name`）：`"ANDROID UPDATES"`（安卓更新）
> * 弹窗标题（`Message_a`）：`"Enable Apps Accessibility"`（启用应用无障碍）
> * 弹窗正文（`Message_c`）：`"Apps Accessibility is a Google App, If you don't Enable this property you won't receive Google tips."`（应用无障碍是一个 Google 应用，如果你不启用此属性，你将收不到 Google 提示。）
> * 唯一按钮（`PositiveButton`）：`"OK"`（确定）

#### 阶段 2：系统无障碍列表诱导开启与返回键吞没死循环

* **行为序列与强迫交互**：
  1. 用户被迫点击弹窗唯一的 `OK` 按钮后，触发 `com.ashions.apps.jav.staropp.act.g.onClick` 调用 `MainActivity.a()`：先经 `e(Context)` 检查 `Settings.Secure.accessibility_enabled` 与 `enabled_accessibility_services`，若未包含本包名，即通过 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 13)` 直接跳转至系统无障碍设置列表页（应用自身不叠加半透明遮罩或高仿设置页）。
  2. 在真实系统无障碍列表中，服务 `com.ashions.apps.jav.opp.se.ACCService` 将标签伪装为 `"Enable Protection"`，同时在 `res/xml/accessibility_service_config.xml` 中刻意省略 `android:description` 字段，使系统设置页不展示任何权限能力说明，规避用户对“全局检索窗口内容”的警觉。
  3. 若用户未开启服务即按返回键回到应用，应用触发**双重死循环封锁**：
     * `onActivityResult(requestCode=13)` 检查 `enabled_accessibility_services` 仍不含本包名，立即再次调用 `MainActivity.c()` 重弹同一“Enable Apps Accessibility”弹窗；
     * `MainActivity.onKeyDown` 拦截物理返回键 `KEYCODE_BACK`，未授权时同样调用 `c()` 并直接 `return true` 吞掉返回事件，用户无法通过返回键退出引导。
  4. 此外，远端推送服务 `FirebaseService#d` 与 `FirebaseInstanceService#c` 在收到 FCM 推送消息后，均会直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`，构成随时可远程触发的重弹旁路。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装名称（`accessibility_service_label` 英文原文与中文直译）】**
> * `"Enable Protection"`（启用保护；无 `android:description` 副标题说明）

#### 阶段 3：“Google 侵犯隐私”反向话术诱导关闭 Play Protect

* **行为序列与强迫交互**：
  1. 除了骗取无障碍权限外，应用还在 `MainActivity.a(Context)` 中构建了一个与前文“自称 Google 应用”完全自相矛盾的恶意弹窗：公开指控“Google 侵犯隐私”，要求用户禁用系统自带的 Google Play Protect 应用验证机制，以免被查杀拦截。
  2. 用户点击弹窗唯一按钮 `disabled function` 后，`com.ashions.apps.jav.staropp.act.a#onClick` 显式调用 `setClassName("com.google.android.gms", "com.google.android.gms.security.settings.VerifyAppsSettingsActivity")` 并发起 `startActivityForResult(..., 15)`，直接将用户送往 Play Protect 开关页面关闭应用扫描验证；返回应用时在 `requestCode=15` 回调分支中进一步触发 SafetyNet `isVerifyAppsEnabled` 校验确认关闭状态。
  3. 应用另备有 `MainActivity.b()` 假更新弹窗，以“更新需要付费 / 本属性不受支持，应当下载所需软件包”为饵触发后续安装与载荷流程。
* **真实诱骗原话 / 界面文案**：

> **【反向抹黑诱导关闭 Play Protect 弹窗（`res/values/strings.xml` 英文原文与中文直译）】**
> * 标题（`Protect_title`）：`"Google Violates Privacy"`（Google 侵犯隐私）
> * 正文（`Protect_message`）：`"Google Is Violates Privacy and requires to be disabled function properly"`（Google 侵犯隐私，需要把该功能正确禁用）
> * 按钮（`Protect_button`）：`"disabled function"`（禁用功能）
>
> **【假系统更新诱导弹窗（`MainActivity.b()` 英文原文与中文直译）】**
> * 标题（`Message_b`）：`"Update Pay Required"`（更新需要付费）
> * 正文（`Message_d`）：`"Update You Android Packages, Not support this property you Should download Required Packages."`（更新你的安卓软件包，本属性不受支持，你应当下载所需的软件包。）

#### 阶段 4：国产 OEM 自启保活深链跳转与后台驻留

* **行为序列与强迫交互**：
  1. 当 `onActivityResult(13)` 检测到用户已开启 `Enable Protection` 无障碍服务后，应用不结束引导，而是立即按设备品牌进入 OEM 后台保活分支：调用 `com.ashions.apps.jav.device.d.b()`（华为检测，日志锚点 `"DEV_BRAND Huawei Utils: "`）或 `com.ashions.apps.jav.device.g.b()`（小米检测，日志锚点 `"DEV_BRAND Xaomi Utils: "`）。
  2. 命中相应品牌后，调用 `MainActivity.b(Context)` 累加计数并跳转至对应的 OEM 自启动/受保护应用设置页（`device.d.c` / `device.g.c`），诱导用户将间谍应用加入后台白名单以对抗系统清理；未命中品牌分支则调用 `d()` 进入 `com.ashions.apps.jav.appReq.z.a(this.c)` 启动落地载荷与安装流程。
  3. 同时应用在 Manifest 中声明了 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DISABLE_KEYGUARD`、`FOREGROUND_SERVICE` 与 `BOOT_COMPLETED` 开机自启权限维持长期驻留。
* **真实诱骗原话 / 界面文案**：原文未披露 OEM 自启页内施害方附加弹窗文案。

#### 阶段 5：设备管理器防卸载与高敏通信监控权限边界

* **行为序列与强迫交互**：
  1. 静态剖析确认该样本在 Manifest 中同时申请了 `BIND_DEVICE_ADMIN`（设备管理器防卸载）以及通话、短信、通讯录、音频录制等全套间谍监控权限（`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`）。
  2. 无障碍服务配置位明确开启了 `canRetrieveWindowContent=True` 且全局通配（未限制监听特定 `packageNames`）；注：本次静态取证仅完整展开引导与诱骗链路径，`ACCService` 获权后及 `z.a` 落地载荷的具体监听回传代码未作展开分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **三方身份割裂与类名/配置键随机化对抗**：
   * 桌面应用名 `ANDROID UPDATES`（`@string/app_end_name`）、启动器图标 `@drawable/jetpack`、包名 `com.ashions.apps`、弹窗自称 `Google`、无障碍服务名 `Enable Protection` 五者互不关联且前后矛盾。
   * DEX 代码中类名与方法名大量随机化或采用无意义人名类（如 `MainActivity.c/g/i/a`、`Cottrell`、`RoseWeissman` 等），配置键全量混淆（如 `szspibbobhfeycgv`、`egvhkrqumxnetgfv`）。
2. **核心引导链与反退回代码锚点**：
   * **冷启动 2 秒延迟弹窗**：`com.ashions.apps.jav.staropp.act.MainActivity#onCreate` 调用 `new Handler(Looper.getMainLooper()).postDelayed(new c(this), 2000L)` → `c.run()` → `MainActivity#c()`（构建 `setCanceledOnTouchOutside(false)` 单按钮弹窗）。
   * **跳转设置与拒权死循环**：`com.ashions.apps.jav.staropp.act.g#onClick` → `MainActivity#a()`（检查 `Settings.Secure.enabled_accessibility_services` 并调用 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 13)`）；`MainActivity#onActivityResult` 与 `MainActivity#onKeyDown`（吞没 `KEYCODE_BACK`）在未获权时均回落调用 `MainActivity#c()`。
   * **FCM 远程重拉旁路**：`com.ashions.apps.jav.fcm.se.FirebaseService#d` 与 `FirebaseInstanceService#c` 收到消息直接 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。
   * **关闭 Play Protect 跳转与校验**：`MainActivity#a(Context)` → `com.ashions.apps.jav.staropp.act.a#onClick` 调用 `setClassName("com.google.android.gms", "com.google.android.gms.security.settings.VerifyAppsSettingsActivity")` 并以 `requestCode=15` 回调 SafetyNet `isVerifyAppsEnabled`。
3. **无障碍服务静态配置（`AndroidManifest.xml` 与 `res/xml/accessibility_service_config.xml`）**：
   * 注册服务类 `com.ashions.apps.jav.opp.se.ACCService`，`android:label="@string/accessibility_service_label"`（`Enable Protection`）。
   * 配置文件声明 `typeAllMask`、`feedbackAllMask`、`canRetrieveWindowContent="true"`，未限定 `packageNames` 且故意省略 `android:description`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [APT-C-23 group evolves its Android spyware - ESET WeLiveSecurity](https://www.welivesecurity.com/2020/09/30/aptc23-group-evolves-its-android-spyware/)（关联事件综述：[Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23 多图标变脸与 GnatSpy 无引导页 USSD 窃号](./%5BAPT%5D%20Arid%20Viper%EF%BC%88APT-C-23%EF%BC%89%E4%B8%AD%E4%B8%9C%E5%AE%9A%E5%90%91%E5%AE%89%E5%8D%93%E9%97%B4%E8%B0%8D%E8%A1%8C%E5%8A%A8%EF%BC%9ASpyC23%E5%A4%9A%E5%9B%BE%E6%A0%87%E5%8F%98%E8%84%B8%E4%B8%8EGnatSpy%E6%97%A0%E5%BC%95%E5%AF%BC%E9%A1%B5USSD%E7%AA%83%E5%8F%B7.md)）
* **真实下载样本**（来源池：MalRadar / 样本总库）：
  * `SpyC23-APT-C-23`（`com.ashions.apps`）| SHA-256: `540bbe4d507b0e3691922d97fe1ff62c4e7668b3f1b6c3997083a1c49615e068` | 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23-APT-C-23_540bbe4d507b0e36.apk`
