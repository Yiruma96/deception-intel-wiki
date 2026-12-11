# [sample] Android SpyNote（media player）零元数据透明入口死循环跳转无障碍与内嵌二阶段 APK 投放案

* **攻击类型**：高危权限诱导 · Android 远控木马、零元数据透明 Activity 死循环强跳无障碍、设备管理器防卸载与二阶段 APK 投放
* **活跃时间与地区**：2026 年捕获（`MalwareBazaar_2022_2026` 样本池） · 未指定单一地域（签名证书含土耳其语戏谑字段） · 未加壳单 `classes.dex` 标准 APK，体积 `778,719` 字节（`targetSdkVersion=22`）
* **涉事软件与样本**：
  * **伪装应用名 / 无障碍列表服务名 / 包名**：`media player` / `service player` / `cmf0.c3b5bm90zq.patch`（类 Base64 编码包名，解码对应 `rat.synote`）
  * **签名证书主题**：`Email Address: sahte@gmail.com, Common Name: Benim ismim, Organizational Unit: Benim Firmam, Organization: Benim Firmam, Locality: Antan, State/Province: SANANE`（土耳其语自签戏谑证书）
  * **恶意家族**：`SpyNote`
  * **C2 基础设施**：`tcp1.tunnel4.com:40918`（明文存储于 `res/values/strings.xml` `@string/h` 与 `@string/p`，客户端标识 `@string/n=JoHnDz`，版本 `@string/v=2.1.2.79`）
  * **高危权限与组件**：Manifest 声明 `51` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`（服务类 `cmf0.c3b5bm90zq.patch.C1`，未声明 `android:description` 与 `accessibilityservice` XML 元数据，监听范围全局通配）、`BIND_DEVICE_ADMIN`（组件 `C2`）、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CAMERA`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS` 等
  * **样本 SHA-256**：`f3fe34702fefe9dfb8bf50f2d2ca475a8a3150f3dee3c07b09994947d540b3a1`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_f3fe34702fefe9df.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：泛化播放器伪装与低版本运行时敏感权限集中索取

* **行为序列与强迫交互**：
  1. 样本以通用工具名 `media player`（包名 `cmf0.c3b5bm90zq.patch`）伪装为媒体播放器诱导受害者侧载安装，同时故意将 `targetSdkVersion` 设为 `22`。
  2. 真机/模拟器动态实采显示，应用首次启动即触发系统旧版权限审查页 `ReviewPermissionsActivity`，在单一列表内默认全开申请 `Camera`、`Files and media`、`Call logs`、`Contacts`、`Microphone`、`SMS`、`Phone`、`Location` 等 8 类核心隐私权限；点击 `Continue` 后系统弹出旧版 Android 兼容性提示框并退回桌面，随后通知栏提示常驻，反复点击桌面 `media player` 图标或静态拉起 `.C7`、`.C3`、`.C8` 等 Activity 均无可见业务界面。
* **真实诱骗原话 / 界面文案**：

> **【应用名称与无障碍服务名称（`res/values/strings.xml`）】**
> * 桌面应用名（`@string/app_name`）：`"media player"`（“媒体播放器”）
> * 系统无障碍列表服务名（`@string/s`）：`"service player"`（“播放器服务”）
>
> **【运行时权限审查页与系统兼容性提示（`f3fe34702fef` 真机实采画面）】**
> * 权限审查标题：`"Choose what to allow media player to access"`（“选择允许 media player 访问的内容”）
> * 兼容性提示弹窗：`"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（“此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新，或联系开发者。”）

![阶段 1 实景（本机实拍）：media player 真机 UTG 连续实采（8 帧），首帧以低版本权限审查页默认全开索取相机、文件、通话记录、通讯录、麦克风、短信、电话与定位权限，第 2 帧弹出旧版系统兼容性提示并退回桌面，后续重启无可见业务界面](../../../../assets/samples/android/f3fe34702fef_utg_storyboard.png)

#### 阶段 2：冷启动透明入口零文案静默跳转无障碍设置与 `onResume` 死循环逼权

* **行为序列与强迫交互**：
  1. 唯一 Launcher Activity `cmf0.c3b5bm90zq.patch.C7` 在 Manifest 中配置为 `Theme.Translucent.NoTitleBar` 且 `excludeFromRecents=true`，其 `onCreate()` 不调用 `setContentView()`，用户点击 `media player` 图标后不展示任何应用自绘引导页、弹窗或取消/跳过按钮。
  2. `C7.onCreate()` 与 `C7.onResume()` 均直接调用 `C7.c()` 读取 `res/values/strings.xml` 中的 5 位开关串 `@string/gp`（本构建静态默认值为 `"00000"`，跳转逻辑代码路径完整存在）。当无障碍开启分支成立（`gp.charAt(1)=='1'`）且无障碍服务未连接（`C11.j==false`）时，经 `C7.b()` 起线程执行 `C7$1.run()`，构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并附加 `FLAG_ACTIVITY_NEW_TASK`（`268435456`）强行跳转系统无障碍设置页。
  3. 系统无障碍服务列表中仅显示泛化条目 `"service player"`，因样本彻底省略 `android:description` 与 `accessibilityservice` XML 元数据，说明区域完全空白；若用户拒绝开启并按返回键退出设置页，会立刻再次触发 `C7.onResume()` → `C7.c()` → `C7.b()` → `C7$1.run()` 重跳回系统无障碍设置页，形成无退避、无次数上限、无退出出口的死循环。
* **真实诱骗原话 / 界面文案**：应用侧未提供任何自绘引导、隐私说明或取消按钮文案；系统无障碍设置列表仅展示空说明的 `"service player"` 服务项。

#### 阶段 3：联动设备管理器空说明索权与同序列跨窗催权参照

* **行为序列与强迫交互**：
  1. 在同一调度线程 `C7$1.run()` 中，当 `gp.charAt(3)=='1'` 且设备管理器尚未激活时，样本通过 `startActivityForResult(intent, 100)` 同步拉起系统设备管理器激活对话框 `android.app.action.ADD_DEVICE_ADMIN`，并将说明参数 `android.app.extra.ADD_EXPLANATION` 显式置为空字符串 `""`，用户无法获知任何申请理由。
  2. 当 `gp.charAt(4)=='1'` 时，调用 `C7.d()` 结合 `su` 与 `screencap` 检测设备是否已获取 root 权限。
  3. 在同序列系统机制实测参照场景中，系统无障碍设置列表（`DOWNLOADED APPS`）同时出现 `media player (Off)` 等条目，配合顶部并发叠加的跨窗通知卡片（`"Update / Attention required"`）与后台运行权限请求弹窗（`"Let app always run in background?"`），持续压迫用户完成授权与后台常驻放行。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器激活说明字段（`C7$1#run`）】**
> * `android.app.extra.ADD_EXPLANATION = ""`（显式提交空字符串，隐藏真实用途）
>
> **【同序列系统无障碍列表与跨窗催权参照界面文案（`d079d95e295d` 参照画面）】**
> * 顶部通知卡片：`"Update"` / `"Attention required"`（“更新 / 需要关注”）
> * 后台常驻弹窗：`"Let app always run in background?"`（“允许应用始终在后台运行吗？”），选项 `"Deny"` / `"Allow"`（“拒绝” / “允许”）

![阶段 3 实景（同序列机制参照）：系统无障碍服务列表页（可见 DOWNLOADED APPS 中 media player 状态为 Off）顶部并发叠加跨窗通知提示卡与后台常驻权限请求弹窗](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权后禁用桌面图标防撤权、内嵌二阶段 APK 投放与 C2 远控

* **行为序列与强迫交互**：
  1. 当无障碍服务（`C11.j==true`）与设备管理器均已激活后，`C7.c()` 立即调用 `finish()` 销毁入口界面，并在 `gp.charAt(0)=='1'` 时经 `C7.a()` 调用 `PackageManager.setComponentEnabledSetting(C7, COMPONENT_ENABLED_STATE_DISABLED=2, DONT_KILL_APP=1)` 禁用自身 Launcher 组件，使桌面图标消失以切断用户撤权入口。
  2. 随后 `C7.b()` 启动线程 `C7$2.run()`，调用 `openRawResource(2131427328)` 从 `res/raw` 读取内嵌安装包写入外置存储 `base.apk`（注：本地静态解包目录中 `res/raw/google.apk` 实测为 `0` 字节占位，二阶段实际载荷内容未在静态包内展开）；在非 root 设备上通过 `ACTION_VIEW`（`application/vnd.android.package-archive`）弹出系统安装器诱导安装二次包，在 root 设备上直接执行 `su pm install -r` 静默安装。
  3. 样本同步利用 `C2`（`BIND_DEVICE_ADMIN`）阻止常规卸载、依托 `C13` / `C4` 监听 `BOOT_COMPLETED` 实现开机自启驻留，并通过 `C11` 经混淆后的指令协议连接 C2 服务器 `tcp1.tunnel4.com:40918`（ID `JoHnDz`），结合短信、联系人、相机、麦克风与通话权限实施长期窃密与远控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内向用户展示的具体文字文案（二阶段拉起安装器时亦未附带任何应用侧解释）。

---

### 真实样本静态逆向与代码对抗特征

* **容器与可读性**：未加壳单 DEX 标准 APK（1 个明文 `classes.dex`，`778,719` 字节包体），核心无障碍调度、重跳、自禁用图标与 raw 载荷落盘逻辑在 DEX 中明文可见；仅 `res/raw/google.apk` 在解包目录为 0 字节且 `C11` 网络指令经 `C11.a(long)` 字符串混淆。
* **身份错配与零元数据设计**：
  * **类 Base64 包名与戏谑证书**：包名 `cmf0.c3b5bm90zq.patch` 为类 Base64 编码串；签名证书主题填入土耳其语戏谑信息（`sahte@gmail.com` / `Benim ismim` / `SANANE`）。
  * **无障碍元数据全面缺省**：无障碍服务 `cmf0.c3b5bm90zq.patch.C1` 仅在 Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`，未配置 `android:description` 与 `accessibilityservice` XML 元数据（静态能力位 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听窗口）。
* **核心代码与机制锚点**：
  * **透明冷启动与死循环重跳**：`C7#onCreate` / `C7#onResume` -> `C7#c` -> `C7#b` -> `C7$1#run`（按 `res/values/strings.xml` `@string/gp` 位串控制 `ACTION_ACCESSIBILITY_SETTINGS` 跳转、`ADD_DEVICE_ADMIN` 索权与 `C7#d` root 探测）。
  * **自禁用图标与二阶段投放**：`C7#a()`（`setComponentEnabledSetting` 禁用 `C7`）与 `C7$2#run`（释放 `base.apk` 并调用 `ACTION_VIEW` 或 `su pm install -r`）。
  * **持久化与 C2 配置**：`C2`（`BIND_DEVICE_ADMIN`）、`C13` / `C4`（`BOOT_COMPLETED`）、`C6` 会话页及 `res/values/strings.xml` 中硬编码 C2 参数 `@string/h="tcp1.tunnel4.com"`、`@string/p="40918"`、`@string/n="JoHnDz"`、`@string/v="2.1.2.79"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar_2022_2026` 样本池在野实样静态逆向与真机动态实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_2022_2026` 样本池）
  * 样本 SHA-256：`f3fe34702fefe9dfb8bf50f2d2ca475a8a3150f3dee3c07b09994947d540b3a1`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_f3fe34702fefe9df.apk`
