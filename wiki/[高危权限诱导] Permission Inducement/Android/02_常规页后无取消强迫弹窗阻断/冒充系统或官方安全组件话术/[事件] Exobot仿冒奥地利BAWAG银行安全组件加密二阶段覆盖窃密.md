# [事件] Exobot仿冒奥地利BAWAG银行安全组件加密二阶段覆盖窃密

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan）· 仿冒奥地利银行安全认证组件、Native 层解密 `res/raw` 加密二阶段载荷、极简命令式话术诱导开启全局无障碍服务、无取消按钮弹窗拒权循环重拉与网银界面覆盖窃密。
* **活跃时间与地区**：实测样本于 `2022` 年捕获；定向针对奥地利及德语区银行（`BAWAG P.S.K.`）移动端用户投放（原档案未披露具体感染规模与涉案资金损失）。
* **涉事软件与样本**：
  * **恶意家族**：`Exobot`
  * **伪装应用与品牌**：`BAWAG PSK Security`（仿冒奥地利 BAWAG P.S.K. 银行官方安全组件），包名 `com.gotbutcv`（体积 `1,500,006` 字节，`targetSdkVersion=28`），桌面与系统无障碍列表显示名均为 `BAWAG PSK Security`。
  * **核心组件与 Native 加密载荷**：启动入口 `com.gotbutcv.p043i`（使用透明无标题主题 `Theme.AppCompat.Transparent.NoActionBar`）、无障碍服务 `com.gotbutcv.p051s`、Native 加载类 `com.gotbutcv.AXbOQB`（方法 `OxOncUfELGC`）、原生动态库 `lib/arm64-v8a/libUgSqgXbMi.so`、加密二阶段载荷 `res/raw/kshpyoex`（`163,140` 字节高熵密文），以及 20 余个随机字符串命名的混淆组件（`tvrdossfnhazz`、`zfrfmtrrvrizdi`、`ppjdzsjwawxdvxf` 等）。
  * **高危权限与配置**：`AndroidManifest.xml` 声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`（`res/xml/qmpgfadf.xml` 声明 `wipe-data`、`reset-password`、`force-lock`）、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`、`RECEIVE_BOOT_COMPLETED` 与高优先级 `SMS_DELIVER` 接收器；无障碍配置 `res/xml/qbhernyn.xml` 开启 `typeAllMask`、`canRetrieveWindowContent="true"` 与 `flagRetrieveInteractiveWindows`（全局通配监听，未限定 `packageNames`）。
  * **SHA-256 哈希与样本总库路径**：`b4dadf3553bb82499c4d0b6be96c47c46abc6904b611376d75c844ffb83725c6`（总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Exobot_b4dadf3553bb8249.apk`；本地实体路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Exobot__b4dadf3553.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行安全组件冷启动与申请后台常驻权限

* **行为序列与强迫交互**：
  1. 受害者侧载并安装伪装为奥地利银行安全组件的 `BAWAG PSK Security`（包名 `com.gotbutcv`），其 `Application` 入口 `AXbOQB.attachBaseContext` 在启动初期即加载原生库 `libUgSqgXbMi.so`，从 `res/raw/kshpyoex` 解密加载核心二阶段业务代码。
  2. 用户点击桌面图标启动透明入口 `com.gotbutcv.p043i` 后，真机动态实测应用首先以 `BAWAG PSK Security` 名义弹窗请求忽略电池优化（`RequestIgnoreBattery`），要求允许应用始终在后台运行，为后续持续监听与死循环重拉铺平驻留基础。
* **真实诱骗原话 / 界面文案**：

> **【后台常驻（忽略电池优化）授权弹窗原文（真机 UTG 实测画面）】**
> * 弹窗标题：`"Let app always run in background?"`（允许应用始终在后台运行吗？）
> * 弹窗正文：`"Allowing BAWAG PSK Security to always run in the background may reduce battery life."`（允许 BAWAG PSK Security 始终在后台运行可能会缩短电池续航。）
> * 按钮：`Deny` / `Allow`

![阶段 1 实景（本机实拍）：Exobot 仿冒 BAWAG PSK Security 冷启动后首先请求忽略电池优化后台常驻权限](../../../../assets/samples/android/b4dadf3553bb_raw_frame.png)

#### 阶段 2：单按钮引导弹窗逼权与无障碍服务极简胁迫授权

* **行为序列与强迫交互**：
  1. 获准后台运行后，解密后的二阶段组件 `p037p` 弹出标题为 `"Permission required"` 的应用内引导弹窗，以程序正常运行必须启用权限为由强迫推进，弹窗底部仅提供单一 `"Continue"` 按钮，无取消或跳过出口。
  2. 用户点击 `"Continue"` 后，应用跳转至 Android「设置 → 无障碍 → 已下载的服务」列表页，条目名称伪装为银行安全组件 `"BAWAG PSK Security"`，而服务说明栏（`android:description`）仅展示一句空泛的命令式短语 `"Service must be enabled."`，完全隐瞒其 `typeAllMask` 与 `canRetrieveWindowContent` 全局读屏能力。
  3. 当系统弹出官方全控制权限警告弹窗并被用户点击 `Deny` 拒绝时，应用在返回后 `2.0s` 与 `10.5s` 内持续监测状态并反复重新拉起同款 `"Permission required"` 单按钮引导弹窗（`RELAUNCHED_LURE_DIALOG`），形成拒权死循环骚扰直至用户开启服务。
* **真实诱骗原话 / 界面文案**：

> **【应用内单按钮强迫授权弹窗原文（真机 UTG 实测画面）】**
> * 弹窗标题：`"Permission required"`（需要权限）
> * 弹窗正文：`"Enable permission for BAWAG PSK Security to continue"`（请为 BAWAG PSK Security 启用权限以继续）
> * 按钮：`Continue`（继续，单一正向按钮，无取消/跳过）
>
> **【系统无障碍列表与服务详情页原文（`strings.xml` 与真机 UTG 实测一致）】**
> * 服务名称：`"BAWAG PSK Security"`（BAWAG PSK 安全）
> * 服务说明（`android:description`）：`"Service must be enabled."`（服务必须启用。）

![阶段 2 实景（本机实拍）：Exobot（BAWAG PSK Security）9帧真机 UTG 流转，完整记录忽略电池优化、单按钮 Permission required 弹窗、系统无障碍列表 Service must be enabled. 描述及拒权后 2s/10.5s 死循环重拉弹窗](../../../../assets/samples/android/b4dadf3553bb_utg_storyboard.png)

#### 阶段 3：全局读屏监控网银前台并叠加覆盖层窃密与短信拦截

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `BAWAG PSK Security` 无障碍服务，系统回调 `com.gotbutcv.p051s` 的 `onServiceConnected` / `onAccessibilityEvent`，触发全局窗口内容读取与 `PACKAGE_USAGE_STATS` 进程监测。
  2. 结合已声明的 `SYSTEM_ALERT_WINDOW` 悬浮窗权限、`SMS_DELIVER` 高优先级短信收发拦截、通话及 `BIND_DEVICE_ADMIN` 设备管理器能力（支持锁屏与重置密码），恶意程序在后台监听受害者打开目标网银应用时叠加仿冒登录/验证覆盖层窃取账户凭据，并截获银行交易 OTP 短信与阻止卸载撤权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段二阶段解密载荷中的具体网银覆盖层页面文案。

---

### 真实样本静态逆向与代码对抗特征

1. **Native 层解密与两阶段桩壳结构**：
   * 首阶段 `classes.dex`（`1,740,692` 字节）仅保留 38 个桩类与 AppCompat 基础类，`AndroidManifest.xml` 中声明的入口 Activity `com.gotbutcv.p043i` 与无障碍服务 `com.gotbutcv.p051s` 在首阶段 DEX 中均无实体实现。
   * 真正的业务逻辑存放于 `res/raw/kshpyoex`（`163,140` 字节高熵密文，首部字节 `87 95 0a 90 01 e7 9e 2c ...`），由 `com.gotbutcv.AXbOQB.attachBaseContext()` 加载 `lib/arm64-v8a/libUgSqgXbMi.so`（导出 JNI 函数 `Java_com_gotbutcv_AXbOQB_OxOncUfELGC`）在运行期动态解密加载。
2. **20 余个随机字符串混淆组件掩护入口**：
   * `AndroidManifest.xml` 注册了 20 余个无意义随机字符串命名的 Activity、Receiver 与 Service（如 `tvrdossfnhazz`、`zfrfmtrrvrizdi`、`ppjdzsjwawxdvxf` 等），并将业务类压缩为两字符短名（`p043i`、`p051s`），同时为应用配置 `Theme.AppCompat.Transparent.NoActionBar` 透明无标题主题。
3. **极简无障碍描述与设备管理器防清除配置**：
   * `res/values/strings.xml` 中 `<string name="a">BAWAG PSK Security</string>` 同时作为桌面名称、启动页名称与无障碍服务列表名；`<string name="OJWvDjwIjUMYT">Service must be enabled.</string>` 通过 `res/xml/qbhernyn.xml` 的 `android:description` 引用，配置声明 `typeAllMask`、`canRetrieveWindowContent="true"`、`flagRetrieveInteractiveWindows`。
   * 设备管理器配置 `res/xml/qmpgfadf.xml` 声明 `wipe-data`、`reset-password` 与 `force-lock` 策略以对抗用户撤权与卸载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报道 URL（本档案依据既有事件档案及本地在野 APK 样本真机 UTG 实测与逆向取证整理）。
* **真实下载样本**：
  * **实样 `Exobot`（`BAWAG PSK Security` / `com.gotbutcv`）**（来源池：`MalwareBazaar_2022_2026`，首次捕获 `2022`）
    * 完整 SHA-256：`b4dadf3553bb82499c4d0b6be96c47c46abc6904b611376d75c844ffb83725c6`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Exobot_b4dadf3553bb8249.apk`
    * 本地实验库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Exobot__b4dadf3553.apk`
* 无新增独立外部网页报告（本档案为本地在野 APK 静态逆向与真机 UTG 实测记录，母事件详见同目录 `[事件] Exobot仿冒奥地利BAWAG银行安全组件加密二阶段覆盖窃密.md`）
* 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Exobot_b4dadf3553bb8249.apk`
* 本地磁盘路径：[Exobot__b4dadf3553.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Exobot__b4dadf3553.apk) ｜ 真机 UTG 目录：[Exobot__b4dadf3553](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Exobot__b4dadf3553)
