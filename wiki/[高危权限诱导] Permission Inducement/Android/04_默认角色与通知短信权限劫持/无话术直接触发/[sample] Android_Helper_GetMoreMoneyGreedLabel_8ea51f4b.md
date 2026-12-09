# [sample] Android Helper（helpserver）“Get more money”利益诱惑无障碍与三架构原生加壳样本

* **攻击类型**：高危权限诱导（Android 无障碍服务滥用 / 原生层加密脱壳加载 / 网赚利益诱惑型服务命名与伪系统保活）
* **活跃时间与地区**：2020 年在野样本（源自 Kaspersky Securelist 披露的 `xHelper / Helper` 家族研究集群）
* **涉事软件与样本**：桌面显示名 `helpserver`（应用内 `strings.xml` 占位 `app_name=apk`） · 无障碍列表服务名 `Get more money` · 通知监听服务名 `SystemSafeguard` · 包名 `loaddex.hb.com.loaddex.psx`（`targetSdkVersion=19`，体积 `230,695` 字节） · 自签证书 `META-INF/CERT.RSA`（`Common Name/Organization/Organizational Unit: loaddex.hb.com.loaddex.psx`） · 恶意家族 `Helper-GreedLure`（`Helper` 家族） · 核心组件 `Activitypsx`、`Servicepsx`、`Receiverpsx`、`Accessibilitypsx`、`Notificationpsx` · 原生加载库 `libloaddex.hb.com.loaddex.psx.so`（含 `arm64-v8a`、`armeabi-v7a`、`x86` 三架构） · 高危权限 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`、`PACKAGE_USAGE_STATS`、`CAMERA`、`KILL_BACKGROUND_PROCESSES`（共声明 38 项权限；`res/xml-v13/accessibility.xml` 启用 `typeAllMask`、`canRetrieveWindowContent="true"`、`notificationTimeout="100"`） · SHA-256 `8ea51f4b8b3e8709bccdf9e73d3c8d5099446c1352f0f656a16086ffcb1351ba` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Helper-GreedLure_8ea51f4b8b3e8709.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明空壳冷启动与高优先级多事件后台保活

* **行为序列与强迫交互**：
  1. 受害者点击桌面应用 `helpserver` 后，拉起全包唯一 Activity `loaddex.hb.com.loaddex.psx.Activitypsx`（运行于独立进程 `:psx`）。
  2. 该 Activity 配置 `Theme.Translucent` 与 `excludeFromRecents="true"`，且 `onCreate()` 仅调用 `super.onCreate()` 即结束，未调用 `setContentView`，也无任何对话框、布局或取消按钮，启动后直接消失。
  3. 与此同时，后台服务 `Servicepsx`（`exported`、`action=ServicepsxTil`、`priority=1000`）与广播接收器 `Receiverpsx`（以最高优先级 `2147483646` 注册 `BOOT_COMPLETED`，并监听 `USER_PRESENT`、`PACKAGE_ADDED`、`PACKAGE_REMOVED`、`CONNECTIVITY_CHANGE`）在系统开机、亮屏解锁、应用装卸及网络变化时随时唤醒恶意进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：三架构 Native SO 解密加载运行期诱导载荷

* **行为序列与强迫交互**：
  1. `Servicepsx.onCreate()`、`onStartCommand()` 与 `Receiverpsx.onReceive()` 在调用无实际语义的 `cc.cc()` 桥接方法后，直接转入 JNI 原生函数 `Servicepsx_c(Context, Intent)` 与 `Receiverpsx_r(Object, Object)`。
  2. 三架构原生库 `libloaddex.hb.com.loaddex.psx.so`（入口 `JNI_OnLoad@0x31f8`）通过底层文件操作函数（`fopen`/`fwrite`/`unlink`/`access`/`stat`）在运行期解密 `assets` 目录下的两份高熵二进制密文：`loaddex.hb.com.loaddex.psx.data`（183,857 字节）与 `cloaddex.hb.com.loaddex.psx.data`（13,620 字节）。
  3. 静态 DEX 与资源目录中无 `layout` 布局、无 HTML 页面、无任何 `ACTION_ACCESSIBILITY_SETTINGS` 或 HTTP 字面量；运行期弹出的诱导对话框、悬浮窗引导层及系统设置跳转流转全部由解密落盘的二阶段载荷动态生成。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（同序列系统/机制真实界面参照）：伪装系统风险告警与开启防护引导流转，呼应本样本在运行期由原生载荷解密后驱动用户前往系统权限设置的典型交互序列](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：系统无障碍列表“Get more money”利益诱饵与伪系统命名错配

* **行为序列与强迫交互**：
  1. 当受害者被运行期载荷拉起至系统无障碍设置列表，或自行进入系统权限设置页时，可看到由 `loaddex.hb.com.loaddex.psx.Accessibilitypsx` 注册的无障碍服务条目。
  2. 攻击者在该样本中刻意采用三方互不匹配的身份伪装：桌面图标命名为 `helpserver`，应用内 `strings.xml` 的 `app_name` 为占位符 `apk`，而无障碍服务 `android:label` 则直白设定为网赚返利诱饵 `"Get more money"`（赚更多钱），企图以金钱收益刺激用户手动打开开关。
  3. 此外，该无障碍服务未声明任何 `android:description`，在系统设置列表中不向用户展示用途说明；同进程的另一通知监听服务 `Notificationpsx` 则伪装为系统级安全组件名 `"SystemSafeguard"`，配合 `Get more money` 构成“利益诱惑 + 伪系统防护”双重身份欺骗。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍与通知使用权列表服务名称（`AndroidManifest.xml`）】**
> * `"Get more money"`（赚更多钱 —— 无障碍服务 `Accessibilitypsx` 列表显示名，未附带任何能力说明）
> * `"SystemSafeguard"`（系统安全防护 —— 通知监听服务 `Notificationpsx` 伪系统组件名称）
> * `"helpserver"`（帮助服务器 —— 应用桌面显示名）

#### 阶段 4：分级 XML 隐蔽读屏与短信/悬浮窗高危控制

* **行为序列与强迫交互**：
  1. 样本通过资源目录分级规避低版本检测：默认 `res/xml/accessibility.xml` 为空配置文件，仅在 `res/xml-v13/accessibility.xml` 中写入 `typeAllMask` 全量事件监听、`canRetrieveWindowContent="true"` 与 `notificationTimeout="100"`，且不限定监听包名。
  2. 在获得无障碍及清单声明的 `SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`、`PACKAGE_USAGE_STATS` 与 `KILL_BACKGROUND_PROCESSES` 等权限后，解密后的二阶段载荷即可实现屏幕内容读取、悬浮窗遮罩叠加、短信验证码拦截与后台进程操控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **单 DEX 空壳与三架构原生加载器**：APK 仅含 1 个 `classes.dex`（23 万余字节），所有组件均以 `psx` 命名后缀封装（`Activitypsx`、`Servicepsx`、`Receiverpsx`、`Accessibilitypsx`、`Notificationpsx`），通过 `cc.cc()` 桥接调用 `lib/arm64-v8a`、`lib/armeabi-v7a`、`lib/x86` 下的 `libloaddex.hb.com.loaddex.psx.so`（`JNI_OnLoad@0x31f8`）。
* **高熵加密载荷遮蔽**：`assets/loaddex.hb.com.loaddex.psx.data`（183,857 B）与 `assets/cloaddex.hb.com.loaddex.psx.data`（13,620 B）无标准 `dex\n03` 文件头，可打印字符占比仅 36.7%，在静态包内实现零引导文本、零布局与零目标 URL 的完全遮蔽。
* **XML 分级配置规避与清单权限实证**：将空的 `res/xml/accessibility.xml` 作为默认占位，把真正的 `typeAllMask` 与 `canRetrieveWindowContent="true"` 配置置于 `res/xml-v13/accessibility.xml`；静态 `AndroidManifest.xml` 中可明确检索到 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS` 与 `PACKAGE_USAGE_STATS` 等高危权限声明。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unkillable xHelper and a trojan matryoshka (Kaspersky Securelist)](https://securelist.com/unkillable-xhelper-and-a-trojan-matryoshka/96487/)
* **真实下载样本**：
  * 完整 SHA-256：`8ea51f4b8b3e8709bccdf9e73d3c8d5099446c1352f0f656a16086ffcb1351ba`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Helper-GreedLure_8ea51f4b8b3e8709.apk`
