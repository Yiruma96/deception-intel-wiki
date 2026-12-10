# [sample] DoNot Team（APT-C-35 主动弹窗分支）借不可取消弹窗与假自动卸载障眼法诱开无障碍样本（sops.system.android.updater / f9a6a5e8）

* **攻击类型**：高危权限诱导 · Android 国家级 APT 不可取消单按钮弹窗诱导开启无障碍、假不兼容自动卸载伪装与全量键盘记录窃密
* **活跃时间与地区**：南亚地区（360 威胁情报中心溯源同源家族）· 具体在野发案量、感染规模与涉案金额原文未披露
* **涉事软件与样本**：恶意家族 `DoNot Team`（APT-C-35，早期公开样本池常泛标为 `SpyAgent`）；Android 包名 `sops.system.android.updater`（同源分支 `com.system.android.updater`）、伪装应用名与无障碍服务名 `Google Play Service`（`targetSdk=22`）；核心无障碍服务类 `sops.system.android.updater.nine.ninere`、键盘记录线程 `ninere$keyclass`；涉及权限 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_CALL_LOG`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`WRITE_SETTINGS`、定位、日历与存储；内置上传端点 `hxxp://192[.]168[.]1[.]23:46/hello/upload`；SHA-256 `f9a6a5e807c2567395f2f892058b80f2e47f022c80ee1a3608b7168f30187616`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DoNot_Team_f9a6a5e807c25673.apk`；同源静默分支 SHA-256：`cf59012780efc61b5b43f871b930f641aefe5f8ec87290c20ab643fb60d86fc3`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统组件一次申请全套敏感权限与兼容铺垫

* **行为序列与强迫交互**：
  1. 样本维持低 `targetSdk`（`22`），冷启动时通过 `ReviewPermissionsActivity` 顶部以 `Google Play Service` 身份一次展示短信、文件与媒体、通讯录、通话记录、电话、麦克风录音、位置及日历权限开关，诱导用户点击 `Continue`。
  2. 随后系统弹出旧版 Android 兼容性警告框，客观上为后续「设备不兼容」假卸载剧本形成真实感铺垫。
* **真实诱骗原话 / 界面文案**：

> **【旧版权限审查页与兼容性提示原文】**
> * `"Choose what to allow Google Play Service to access"`（选择允许 Google Play Service 访问的内容）
> * `"SMS: send and view SMS messages"` / `"Files and media: access photos, media, and files on your device"` / `"Contacts: access your contacts"` / `"Call logs: read and write phone call log"` / `"Phone: make and manage phone calls"` / `"Microphone: record audio"` / `"Location: access this device's location"` / `"Calendar: access your calendar"`
> * `"Google Play Service"` / `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."` / `"OK"`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。/ 确定）

![阶段 1 实景（本机真机实拍）：伪装 Google Play Service 的旧版权限审查界面一次性勾选短信、媒体、通讯录、通话记录、电话、录音、定位与日历权限](../../../../assets/samples/android/f9a6a5e807c2_raw_frame.png)

#### 阶段 2：冷启动不可取消单按钮弹窗强制跳转系统无障碍设置

* **行为序列与强迫交互**：
  1. 进入 `sops.system.android.updater.MainActivity#onCreate` 后，样本主动调用 `isAccessibilitySettingsOn()` 检测无障碍状态。
  2. 确认未开启后，立即通过 `AlertDialog.Builder` 弹出 `setCancelable(false)` 的不可取消对话框，仅提供唯一按钮 `Ok`。
  3. 用户点击 `Ok` 后，由 `MainActivity$2#onClick` 直接拉起系统 `ACTION_ACCESSIBILITY_SETTINGS` 页面，引导前往「已下载的应用」列表中名为 `Google Play Service` 的条目，并在系统弹出「允许完全控制您的设备吗？」高危提示时诱导点选 `Allow`。
* **真实诱骗原话 / 界面文案**：

> **【不可取消无障碍诱导弹窗原文】**
> * `"Please enable 'Accessibility' for 'Google Play Service' to get this working. Tap on 'Ok' to go to Accessibility Settings."`（请为“Google Play Service”启用“无障碍”以使其正常工作。点击“确定”前往无障碍设置。）
> * 唯一按钮：`"Ok"`（确定）

#### 阶段 3：拒权后亮出「设备不支持 / 正在卸载」假自动卸载障眼法

* **行为序列与强迫交互**：
  1. 若用户在系统高危授权框点击 `Deny` 返回，真机 UTG 实测（`+2.0s` / `+10.5s`）显示前景立即露出预先铺设在 `res/layout/activity_main.xml` 底层布局的 `Theme.AppCompat.Dialog` 样式黑色提示框，声称当前设备暂不受支持且应用正在自行卸载，底部仅设 `OK` 按钮。
  2. 一旦用户点击 `OK` 或退出界面，应用即触发 `removeShortcut()`，调用 `PackageManager.setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED)` 禁用自身桌面入口并发送 `UNINSTALL_SHORTCUT` 广播清除 `"ServiceUpdate"` 快捷方式。
  3. 桌面图标随即消失，使受害者误信不兼容软件已自动卸载清理完毕而放弃手动排查，实则恶意后台仍保留在设备中。
* **真实诱骗原话 / 界面文案**：

> **【假系统不兼容与自动卸载障眼法原文】**
> * `"Your Device is not Supported as of now."`（目前暂不支持您的设备。）
> * `"Application is now Uninstalling."`（应用正在卸载。）
> * 唯一按钮：`"OK"`（确定）
> * `"ServiceUpdate"`（`MainActivity#removeShortcut` 卸载快捷方式目标名）

![阶段 2-3 实景（本机真机实拍 UTG 全流转图）：完整记录从权限审查、不可取消弹窗、系统无障碍授权提示到拒权返回触发「Your Device is not Supported / Application is now Uninstalling」假卸载恐吓框的流转过程](../../../../assets/samples/android/f9a6a5e807c2_utg_storyboard.png)

#### 阶段 4：获权后全局输入监听与敏感数据回传

* **行为序列与强迫交互**：
  1. 一旦 `Google Play Service`（`sops.system.android.updater.nine.ninere`）无障碍服务获权，即持续监听 `TYPE_VIEW_TEXT_CHANGED (16)` 事件，由 `ninere$keyclass` 线程记录全部聊天与口令输入文本及时间戳。
  2. 结合 `TYPE_WINDOW_STATE_CHANGED (32)` 与 `TYPE_WINDOW_CONTENT_CHANGED (2048)` 事件关联前景应用包名，并协同短信、通讯录、通话记录及录音权限通过内置 HTTP 端点外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **单 DEX 未加壳结构**：本地 APK 包含单个 `classes.dex`（`2,194,440` 字节），未命中商用加壳特征，源码全量可读。
* **与静默分支 `cf590127` 的同源演化对照**：两样本共享 `*.system.android.updater` 包名形态、`.nine.ninere` 无障碍服务类结构、`ten.fg.klog.wm` 键盘记录标志及 `"ServiceUpdate"` 快捷方式清除逻辑；区别在于 `cf590127` 将 `isAccessibilitySettingsOn()` 保留为未调用死代码且无 UI 引导，而本分支 `f9a6a5e8` 主动弹出 `setCancelable(false)` 弹窗强跳设置，并新增假自动卸载布局 `res/layout/activity_main.xml` 掩护自隐藏图标动作。
* **C2 上传端点**：硬编码 HTTP 上传地址 `hxxp://192[.]168[.]1[.]23:46/hello/upload`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部网页链接（本档案基于本地静态逆向与真机 UTG 实测取证生成，关联上游溯源组织为 360 威胁情报中心）
* **真实下载样本**：
  * 主样本 SHA-256：`f9a6a5e807c2567395f2f892058b80f2e47f022c80ee1a3608b7168f30187616`
  * 主样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DoNot_Team_f9a6a5e807c25673.apk`
  * 关联同源对照样本 SHA-256：`cf59012780efc61b5b43f871b930f641aefe5f8ec87290c20ab643fb60d86fc3`（总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/DoNot_Team_cf59012780efc61b.apk`）
