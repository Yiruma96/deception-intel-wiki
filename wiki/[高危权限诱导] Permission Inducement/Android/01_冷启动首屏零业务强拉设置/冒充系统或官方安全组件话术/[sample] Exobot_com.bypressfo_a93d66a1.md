# [sample] Exobot (com.bypressfo / a93d66a1) 仿奥地利 BAWAG PSK 银行安全组件原生壳解密与拒权循环剖析

* **攻击类型**：高危权限诱导 · 原生库密文动态脱壳、仿冒银行安全组件、前置电池白名单诱导、无取消单按钮无障碍强迫授权与通知横幅伴随压迫
* **活跃时间与地区**：2022 年（MalwareBazaar 实测样本 `MB_152`，真机 `emulator-5556` UTG 实测复现） · 奥地利（针对奥地利零售银行 BAWAG P.S.K. 用户） · 完整流转采样 `9` 帧（0 截断），拒权后 `+2.0s / +5.5s / +10.5s` 三次探针均重弹同一引导框（`RELAUNCHED_LURE_DIALOG`）
* **涉事软件与样本**：伪装桌面应用名 `BAWAG PSK Security` ｜ 恶意家族 `Exobot` / `ExobotCompact` ｜ 包名 `com.bypressfo`（`targetSdk=28`） ｜ 原生壳入口 `com.bypressfo.bgYohrrP`（`attachBaseContext()` 反射调用 `libURisRK.so` JNI `oCetXE(Context)` 解密 163,340 字节高熵密文 `res/raw/wqhehnzhagnblw`） ｜ 无障碍服务 `com.bypressfo.p050a`（`res/xml/khxzxermtqafd.xml`，`canRetrieveWindowContent=True`、`typeAllMask`、`flagRetrieveInteractiveWindows`） ｜ 诱导弹窗页 `com.bypressfo.p050e`、启动页 `p076r`、通知监听 `com.bypressfo.p057a`、设备管理器 `com.bypressfo.p058z`、透明隐身 Activity（`p017y / p078u / p088f / p010t / p093v`） ｜ 共现权限：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` ｜ SHA-256 `a93d66a127091d11090f544514d7e677c24db69d361008e60fffc5200331a1fe` ｜ 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Exobot_a93d66a127091d11.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：原生壳内存脱壳与银行安全盾后台保活诱导

* **行为序列与强迫交互**：
  1. 恶意样本以 `BAWAG PSK Security` 名义冒充奥地利 BAWAG P.S.K. 银行官方安全盾，用户点击启动后，壳层 `com.bypressfo.bgYohrrP` 在 `attachBaseContext()` 中反射调用原生库 `libURisRK.so` 的 JNI 函数 `oCetXE(Context)`，解密 `res/raw/wqhehnzhagnblw` 密文载荷并动态释放真实业务组件。
  2. 首屏（`Step 1: RequestIgnoreBattery`）以 `BAWAG PSK Security` 名义拉起 Android 系统忽略电池优化白名单弹窗（`Let app always run in background? / Allowing BAWAG PSK Security to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications.`），利用「银行安全防护组件需要后台实时监控」的用户认知，诱导点击 `Allow` 完成后台保活前置授权。
* **真实诱骗原话 / 界面文案**：

> **【应用伪装身份名称】**
> * `"BAWAG PSK Security"`（奥地利 BAWAG P.S.K. 银行安全组件仿冒名称）

![阶段 1 实景（本机实拍）：系统电池优化请求框诱导用户点击 Allow 允许 BAWAG PSK Security 始终后台运行](../../../../assets/samples/android/a93d66a12709_raw_frame.png)

#### 阶段 2：单按钮无退出引导框弹出与状态栏催权通知伴随

* **行为序列与强迫交互**：
  1. 电池优化步骤结束后，应用立即启动解密释放的 `com.bypressfo.p050e` 页面（`Step 2: p050e`，UI 仅含 `3` 个节点、`79` 个字符）。
  2. 屏幕中央弹出完全剥离「取消」「跳过」出口的单按钮诱导框，要求用户为 `BAWAG PSK Security` 启用权限并仅提供 `Continue`（`id=button1`）按钮。
  3. 与此同时，系统顶部状态栏同步驻留名为 `BAWAG PSK Security` 的通知横幅，持续提示 `Enable service`，在界面内外形成双重引导压力。
* **真实诱骗原话 / 界面文案**：

> **【运行期解密主诱导框（`com.bypressfo.p050e`）】**
> * `"Permission required"`（需要权限）
> * `"Enable permission for BAWAG PSK Security to continue"`（请为 BAWAG PSK Security 启用权限以继续）
> * 按钮：`"Continue"`（继续）
>
> **【状态栏伴随通知横幅】**
> * `"Enable service"`（启用服务）
> * `"BAWAG PSK Security"`（BAWAG PSK 安全组件）

#### 阶段 3：直跳系统无障碍列表与 4 词极简强制说明

* **行为序列与强迫交互**：
  1. 点击 `Continue` 后，应用直接触发跳转进入系统无障碍设置列表（`Settings$AccessibilitySettingsActivity`），在 `DOWNLOADED APPS` 下展示 `BAWAG PSK Security (Off)`。
  2. 跳转后 `+0.8s` 与 `+2.0s` 探针确认设置页上方无异源悬浮遮罩，但 `Enable service / BAWAG PSK Security` 通知横幅全程驻留于屏幕顶部。
  3. 点进服务详情页（`Use BAWAG PSK Security` 开关页）后，系统展示的服务说明（`@string/IasapxKu`）被刻意压缩为 4 个英文单词的强迫指令，完全隐瞒其全局窗口读取、通知监听与设备管理用途。
* **真实诱骗原话 / 界面文案**：

> **【静态可见无障碍服务说明（`res/values/strings.xml#L3-L4` / `@string/IasapxKu`）】**
> * `"Service must be enabled."`（必须启用服务。）

#### 阶段 4：拒权回退死锁重弹与三权协同网银劫持能力

* **行为序列与强迫交互**：
  1. 在系统无障碍授权环节拒绝开启权限并按 Back 返回后，应用在 `+2.0s`、`+5.5s`、`+10.5s` 三次时序探针检测下均强制重新拉起 `com.bypressfo.p050e` 的 `Permission required / Continue` 单按钮诱导框（`RELAUNCHED_LURE_DIALOG`），形成拒权死循环直至用户屈服授权。
  2. 一旦无障碍服务 `com.bypressfo.p050a` 获权（支持 `canRetrieveWindowContent=True`、`typeAllMask`、`flagRetrieveInteractiveWindows`），木马即可协同 `com.bypressfo.p057a` 通知监听服务、`com.bypressfo.p058z` 设备管理器以及多组配置 `excludeFromRecents + noHistory + Theme.Transparent` 的透明隐身 Activity（`p017y / p078u / p088f / p010t / p093v`），实施 BAWAG 银行登录劫持、TAN 码拦截与防卸载对抗。
* **真实诱骗原话 / 界面文案**：

> **【拒权后循环重弹引导框（`+2.0s / +5.5s / +10.5s`）】**
> * `"Permission required"`（需要权限）
> * `"Enable permission for BAWAG PSK Security to continue"`（请为 BAWAG PSK Security 启用权限以继续）
> * 按钮：`"Continue"`（继续）

![阶段 4 实景（本机实拍）：完整 9 帧真机交互流转图，展示电池优化请求、顶部 Enable service 通知横幅与 p050e 单按钮弹窗、系统无障碍列表及拒权后 +2.0s/+10.5s 死循环重弹画面](../../../../assets/samples/android/a93d66a12709_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **原生加密壳与高熵密文**：静态 `classes.dex` 仅存 33 个空壳类；`Application` 入口 `com.bypressfo.bgYohrrP` 通过 `attachBaseContext()` 反射调用 `libURisRK.so` 导出的 JNI 方法 `oCetXE(Context)`，解密 `res/raw/wqhehnzhagnblw`（`163,340` 字节，香农熵 `7.9989`，自定义文件头魔数 `87aec54e`）。
* **Manifest 幽灵特权组件与隐身 Activity**：Manifest 声明的三权核心组件——无障碍服务 `com.bypressfo.p050a`（配置 `res/xml/khxzxermtqafd.xml`）、通知监听 `com.bypressfo.p057a` 与设备管理器 `com.bypressfo.p058z`——在静态 `classes.dex` 中均缺失类定义，同时声明多个带 `excludeFromRecents + noHistory + Theme.Transparent` 属性的隐身活动（`p017y / p078u / p088f / p010t / p093v`）。
* **权限集合**：Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 等高危权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地离线收集并真机逆向核验的单包实样，无独立外部网页报告；关联父事件档案见同目录 `[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md`。
* **真实下载样本**：
  * SHA-256：`a93d66a127091d11090f544514d7e677c24db69d361008e60fffc5200331a1fe`（MalwareBazaar 2022 实测样本 `MB_152`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Exobot_a93d66a127091d11.apk`
  * 原始实测归档路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Exobot__a93d66a127.apk`（真机 UTG 审计目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Exobot__a93d66a127`）
