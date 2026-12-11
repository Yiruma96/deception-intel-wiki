# [sample] BanBra 伪装「Defensor Digital」极简双权限与 Firebase 远控 FakeLock 全屏 GIF 叠层样本（com.brazil.android.free / b5a64791）

* **攻击类型**：密码框诱导 · 巴西银行木马（BanBra 家族，极简高危权限面规避检测 + 三阶系统设置连环强跳与拒权死循环 + Firebase 实时远控全屏控件树回传与 FakeLock 全屏 GIF 触摸截获遮罩）
* **活跃时间与地区**：2020 年 · 巴西（面向巴西移动网银用户的 BanBra 家族样本；档案整理于 2026-12-06，单包实样未披露具体发案数与涉案金额）
* **涉事软件与样本**：伪装应用名称 `Defensor Digital`（“数字防护者”安全人设）；包名 `com.brazil.android.free`；恶意家族 `BanBra`；无障碍服务类名 `com.brazil.android.free.CommandService`；全屏遮罩服务 `TopService`；C2 云控端点 `hxxps://remotebrazil[.]firebaseio[.]com`（以 `android_id` 订阅 `cmd` 子节点）；高危权限 Manifest 共声明 10 项、业务极简核心仅申请 `SYSTEM_ALERT_WINDOW` 与 `WRITE_SETTINGS`（配合 `BIND_ACCESSIBILITY_SERVICE`，主动放弃短信/通话/通讯录权限以降低报毒率）；SHA-256：`b5a64791728aa641838d2a478375f5d46f91c91b8df0cde34b21dda2d4d7d8a1`（体积 `2,217,238` 字节；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BanBra_b5a64791728aa641.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：极简权限面伪装与空壳主界面

* **行为序列与强迫交互**：
  1. 样本伪装为名为 `Defensor Digital` 的数字防护工具，刻意放弃读取短信、通话记录与通讯录等传统银行木马权限，以压缩高危权限数量并规避基于权限计数的静态检测。
  2. 安装后其主布局 `activity_main.xml` 仅保留空白模板占位文本，冷启动由 `MainActivity.onCreate` 直接跳过正常业务界面，切入系统设置连环强跳流程。
* **真实诱骗原话 / 界面文案**：

> **【空壳主界面占位文本（`activity_main.xml`）】**
> * `"Beginning Android"`

#### 阶段 2：三阶高敏系统设置连环拉起与悬浮窗拒权死循环

* **行为序列与强迫交互**：
  1. `MainActivity.onCreate` 首先调用 `Check_over_permission` 拉起 `ACTION_MANAGE_OVERLAY_PERMISSION`（`requestCode=12`）；若受害者拒绝授权并返回，则在 `onActivityResult` 回调中无限重跳悬浮窗设置页，形成拒权死循环。
  2. 随后调用 `setTime_android` 拉起 `ACTION_MANAGE_WRITE_SETTINGS`（`requestCode=13`），真机实测首帧即停留在系统「Modify system settings（修改系统设置）」列表页，显示 `Defensor Digital` 状态为 `Not allowed`。
  3. 紧接着执行 `AccessEnable_Check` 检测无障碍状态，为下一阶段强跳铺路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用自绘弹窗话术；系统设置页显示 `Defensor Digital` 处于 `Not allowed` 状态。

![阶段 2 实景（本机实拍）：BanBra 样本（b5a64791728a）真机高清单帧，展示系统「Modify system settings」授权列表中的「Defensor Digital」（Not allowed）条目](../../../../assets/samples/android/b5a64791728a_raw_frame.png)

#### 阶段 3：不可取消单按钮弹窗直跳无障碍授权

* **行为序列与强迫交互**：
  1. `SetAccessEnable()` 弹出 `setCancelable(false)` 且仅提供唯一按钮的极简警告弹窗，封锁取消路径，点击后直跳 `ACTION_ACCESSIBILITY_SETTINGS`。
  2. 系统无障碍服务列表中的 `com.brazil.android.free.CommandService` 同样将 `android:description` 设为极简零解释文案，隐瞒 `canRetrieveWindowContent=True`、`canPerformGestures=True` 及获权后 `flags=89, eventTypes=-1` 的全局通配读屏与手势注入能力。
  3. 真机 UTG 实测已复现 3 节点 / 4 边交互路径：从「Modify system settings」搜索 `"accessibility"` 并触发无障碍列表探针，拒权返回后停留在设置回退栈（`STALE_SETTINGS_BACKSTACK`）。
* **真实诱骗原话 / 界面文案**：

> **【不可取消单按钮弹窗 & 系统无障碍描述（`android:description`）】**
> * `"Warning"`（警告）
> * `"Permission is needed"`（需要权限）
> * `"OK"`（确定）

![阶段 3 实景（本机实拍）：BanBra 样本（b5a64791728a）真机 7 帧 UTG 轨迹，展示从「Modify system settings」搜索「accessibility」跳转无障碍列表页触发探针，拒权后回退停留于系统设置栈（STALE_SETTINGS_BACKSTACK）的过程](../../../../assets/samples/android/b5a64791728a_utg_storyboard.png)

#### 阶段 4：Firebase 实时控件树窃密与 FakeLock 全屏 GIF 触摸截获遮罩

* **行为序列与强迫交互**：
  1. 无障碍授权完成后，`CommandService.Configure_command()` 以设备 `android_id` 订阅 `hxxps://remotebrazil[.]firebaseio[.]com` 的 `cmd` 子节点，支持 `back`、`home`、`click`、`touch`、`text`、`screen`、`lock`、`unlock`、`recent`、`launch`、`close`、`uninstall`、`notification`、`getinfo`、`content`、`appList` 共 16 类远控命令。
  2. `onAccessibilityEvent` 持续抓取所有非 `systemui` 窗口的完整控件树并实时回传攻击者，在受害者登录巴西网银并输入密码的瞬间完成凭据窃取与远程辅助转账。
  3. 远控需要遮蔽屏幕以掩护后台转账操作时，触发 `TopService` 创建 `type=2006/2038` 的全屏悬浮 `WebView`，加载本地 `assets/help.html` 与满屏 `sample.gif`，并注册 `OnTouchListener` 拦截全部触摸点击事件，令受害者无法触碰真实底层窗口。
* **真实诱骗原话 / 界面文案**：

> **【FakeLock 全屏 WebView 遮罩页标题（`assets/help.html`）】**
> * `"FakeLock | Help"`

---

### 真实样本静态逆向与代码对抗特征

* **包结构与加壳情况**：未加壳标准 APK（`2,217,238` 字节），包含 1 个明文可读 DEX（`3,356,676` 字节），无商用加壳特征；内嵌 HTML/JS 资产 1 份（`assets/help.html`），静态可见性为 `clear`。
* **权限与无障碍能力位**：AndroidManifest 共声明 10 项权限，业务层极简核心仅依赖 `SYSTEM_ALERT_WINDOW` 与 `WRITE_SETTINGS`（配合 `BIND_ACCESSIBILITY_SERVICE`）；无障碍服务配置为 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，获权后动态设置 `flags=89, eventTypes=-1` 全局通配监听。
* **关键类与方法锚点**：
  * `com.brazil.android.free.MainActivity`：`onCreate`、`Check_over_permission`（`requestCode=12`，`onActivityResult` 拒权无限重跳）、`setTime_android`（`requestCode=13`）、`AccessEnable_Check`、`SetAccessEnable`（`setCancelable(false)` 单按钮弹窗）。
  * `com.brazil.android.free.CommandService`：`onServiceConnected`、`Configure_command`（连接 `hxxps://remotebrazil[.]firebaseio[.]com`）、`onAccessibilityEvent`（过滤 `systemui` 抓取全屏控件树）。
  * `com.brazil.android.free.TopService`：`onCreate`（拉起 `type=2006/2038` 全屏悬浮 `WebView`，加载 `assets/help.html` 与 `sample.gif`，绑定 `OnTouchListener` 拦截点击）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部公开网页报告（本档案基于本地样本静态逆向与真机动态 UTG 实测构建；归属关联事件：[BanBra 巴西银行木马伪装 Defensor Digital 数字防护借 Firebase 实时操控无障碍覆盖窃密案](./%5B%E4%BA%8B%E4%BB%B6%5D%20BanBra%E5%B7%B4%E8%A5%BF%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E4%BC%AA%E8%A3%85Defensor%20Digital%E6%95%B0%E5%AD%97%E9%98%B2%E6%8A%A4%E5%80%9FFirebase%E5%AE%9E%E6%97%B6%E6%93%8D%E6%8E%A7%E6%97%A0%E9%9A%9C%E7%A2%8D%E8%A6%86%E7%9B%96%E7%AA%83%E5%AF%86%E6%A1%88.md)）
* **真实下载样本**：
  * 完整 SHA-256：`b5a64791728aa641838d2a478375f5d46f91c91b8df0cde34b21dda2d4d7d8a1`
  * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BanBra_b5a64791728aa641.apk`
  * 本地实测路径：[BanBra__b5a6479172.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/BanBra__b5a6479172.apk) · 真机 UTG 目录：[BanBra__b5a6479172](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/BanBra__b5a6479172)
