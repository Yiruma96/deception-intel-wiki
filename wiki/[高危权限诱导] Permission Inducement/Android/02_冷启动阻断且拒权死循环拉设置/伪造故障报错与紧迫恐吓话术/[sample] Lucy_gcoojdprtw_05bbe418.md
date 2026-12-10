# [sample] Lucy_gcoojdprtw_05bbe418

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与 DaaS 勒索投递（35+ 重换行视觉挤出系统警告 + 良性长文语义稀释 + `JobScheduler` 延迟拉起 + 拒权死循环）
* **活跃时间与地区**：2020 年 Check Point 报告曝光（MalRadar `MR_003`；真机 UTG 复现于 2026 年 12 月） · 俄语及英语视频播放用户
* **涉事软件与样本**：
  * **伪装应用名 / 宣称服务**：`Video Player` / `Android Video Optimization`（视频流优化）
  * **包名 / `targetSdkVersion`**：`gcoojdprtw.tsqrstjtdi.crwrnqoqur` / `26`
  * **关键组件**：启动入口 `orohspqojr`（标签 `ReqPerm`）、弹窗载体 `xqbbbwdsrq`、无障碍服务 `gcoojdprtw.tsqrstjtdi.crwrnqoqur.tfpnnoqcrp`
  * **SHA-256**：`05bbe4182b890c91ff96ef7bf39e5dd94feae83d5067ccdc9703a05278b9983d`（未加壳明文 APK，含 1 个 DEX `164,460` 字节）
  * **高危权限与关键能力**：Manifest 声明 13 项权限（极简敏感清单含 `SYSTEM_ALERT_WINDOW`、`BIND_ACCESSIBILITY_SERVICE`），DEX 明文包含 `AccessibilityNodeInfo`、`AccessibilityService`、`dispatchGesture`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_05bbe4182b890c91.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动自隐身与 5 秒延迟不可取消俄语故障弹窗

* **行为序列与强迫交互**：
  1. 受害者点击桌面 `Video Player` 启动 `orohspqojr#onCreate` 后，程序经 `a()` → `c.a(context)` 调用 `setComponentEnabledSetting(DISABLED)` 瞬间藏匿自身桌面图标，同时通过 `JobScheduler` 注册 5 秒延迟持久化任务。
  2. 延迟触发后由 `xqbbbwdsrq` 弹出承载 `AlertDialog` 的不可取消俄语弹窗（低版本系统设 `TYPE_SYSTEM_ALERT=2010`、`setCancelable(false)` 锁死返回键与外部点击）；真机 Step 2 实测捕获该界面仅 `3` 个控件、`155` 字符，仅有单一 `OK` 按钮（`id=button1`）。
  3. 弹窗谎称必须启用 `Android Video Optimization` 才能继续观看视频，诱导受害者点击 `OK`。
* **真实诱骗原话 / 界面文案**：

> **【俄语不可取消主诱导弹窗（`strings.xml: Attention, Activate_Access` / `xqbbbwdsrq`）】**
> * Title: `"Внимание"`（注意）
> * Message: `"Для того что бы продолжить просмотр видео файла, нужно включить Android Video Optimization (потоковую оптимизацию видео), пожалуйста включите ее."`（为了继续观看视频文件，需要启用 Android Video Optimization（视频流优化），请启用它。）
> * Button: `"OK"`

#### 阶段 2：直跳系统无障碍与 35+ 重换行视觉挤出、长文稀释

* **行为序列与强迫交互**：
  1. 点击 `OK` 触发 `xqbbbwdsrq$1#onClick`，执行 `startActivityForResult(Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(8388608), 0)` 直跳系统 `Settings$AccessibilitySettingsActivity`。
  2. 真机 Step 3 实测 `DOWNLOADED APPS` 列表可视区仅剩 `7` 个可见节点：`Android Video Optimization` 服务名后插入 35 个以上换行符与一个末尾句点 `.`，将列表下方其他系统服务与风险提示彻底撑开挤出屏幕。
  3. 服务详情页 `android:description` 叠加约 500 字符的“开源视频播放器免授权费、补丁及时”良性科普长文，彻底稀释并淹没普通用户对高危读屏与代点权限的警觉。
* **真实诱骗原话 / 界面文案**：

> **【服务名视觉挤出串（`Manifest` / `strings.xml`）】**
> * `"Android Video Optimization \n\n\n\n\n\n\n\n\n \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n."`
>
> **【良性科普稀释描述（`android:description`）】**
> * `"Android Optimization must be enable, for play video in your phone. Video player offer some advantages over players developed with proprietary software. Many businesses and individual users prefer to go the open source route as it does away with the procurement barrier... open source video players are free to use without licensing fees and cumbersome, contracts..."`（必须在手机上启用 Android Optimization 才能播放视频。视频播放器相比专有软件开发的播放器具有若干优势。许多企业和个人用户倾向于选择开源路线，因为它消除了采购门槛……开源视频播放器可免费使用，无需许可费和繁琐合同……）

#### 阶段 3：拒权死循环重拉与 Home 逃逸拦截

* **行为序列与强迫交互**：
  1. 若受害者在系统完全控制警告框点击 `Deny` 并按 Back 返回，应用通过 `xqbbbwdsrq#onActivityResult` 与 `tfpnnoqcrp.a()` 检测到未授权。
  2. 真机拒权探针实测在返回后的 `+2.0s`、`+5.5s`、`+10.5s` 三次采样中均立即重新拉回同一俄语 `Внимание` 弹窗（`RELAUNCHED_LURE_DIALOG`），绝不提供跳过或降级播放模式。
  3. 即使受害者按 Home 键试图退出，样本注册的 `CLOSE_SYSTEM_DIALOGS` 接收器仍可捕获逃逸动作并由后台持久化任务反复唤醒。

![阶段 1–3 实景（真机 UTG 9 帧全链路实采）：展示桌面启动、xqbbbwdsrq 弹出俄语「Внимание」诱导窗、系统无障碍列表中 35+ 重换行撑开的 Android Video Optimization 条目、详情页开关与系统 Allow 框，以及拒权返回 +2.0s/+10.5s 循环重弹](../../../../assets/samples/android/05bbe4182b89_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：

> **【拒权返回后重复弹出的同一诱导文案】**
> * `"Внимание — Для того что бы продолжить просмотр видео файла, нужно включить Android Video Optimization (потоковую оптимизацию видео), пожалуйста включите ее."`（注意——为了继续观看视频文件，需要启用 Android Video Optimization（视频流优化），请启用它。）

#### 阶段 4：获权后自动点击放行悬浮窗与二阶段 DaaS 勒索载荷落地

* **行为序列与强迫交互**：
  1. 一旦连上无障碍服务，`tfpnnoqcrp#onServiceConnected` 立即置位 `b=true` 自毁诱导弹窗。
  2. 随后在系统弹窗中查找 `ALLOW` / `OK` 节点并调用 `performAction` / `dispatchGesture` 自动点击放行悬浮窗及二阶段勒索/远控包安装，完成从极简权限壳向全权勒索锁屏木马的无感升级。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗全文。

---

### 真实样本静态逆向与代码对抗特征

* **全明文源码与无加壳特征**：静态可见性为 `clear`（无加壳、无密文），仅 1 个 DEX（`164,460` 字节），完整诱导与自动点击逻辑全明文可读。
* **防裁剪末尾句点锚点**：无障碍服务名末尾锚定 `.` 专门防止 Android `TextView` 或 XML 解析器裁掉连续换行符。
* **XML 能力声明与 DEX 实现错配**：无障碍配置声明 `canRetrieveWindowContent=True`、`isAccessibilityTool=False` 与全局通配监听，但 **XML 刻意未声明 `canPerformGestures`**，而 DEX 源码内实际包含 `dispatchGesture` 自动手势点击逻辑，借极简权限声明降低安装期静态告警。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页报告（本篇为基于 Check Point 2020 曝光样本 / MalRadar `MR_003` 本地实测与真机 UTG 复现记录的单包案例档案）。
* **真实下载样本**：
  * **SHA-256**：`05bbe4182b890c91ff96ef7bf39e5dd94feae83d5067ccdc9703a05278b9983d`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_05bbe4182b890c91.apk`
  * **原始实验归档路径**：[Lucy__05bbe4182b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__05bbe4182b.apk)
