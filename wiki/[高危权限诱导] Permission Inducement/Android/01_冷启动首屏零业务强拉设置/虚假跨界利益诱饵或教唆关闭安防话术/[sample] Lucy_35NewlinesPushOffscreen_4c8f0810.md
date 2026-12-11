# [sample] Lucy 借 35 个连续换行符将系统无障碍警告挤出屏幕并死循环弹窗诱导授权（4c8f0810）

* **攻击类型**：高危权限诱导与移动端勒索投递器 · `Lucy` 家族借 35 重换行符物理推挤系统无障碍安全警告文本 + 不可取消弹窗拒权死循环 + 自藏桌面图标
* **活跃时间与地区**：捕获年份 `2020` · Android 平台（APK 体积 330,735 字节；内置俄语诱导弹窗面向俄语视频播放诱饵目标）
* **涉事软件与样本**：伪装应用 `Video Player`（包名采用数字插字混淆 `co1m.andr53oid.gohpat`）；伪装无障碍服务标签 `Android Video Optimization \n\n\n...（约 35 个换行符）...\n.`；内部混淆组件 `And53roid`、`Admin53Activity`、`Main53Activity`；恶意家族 `Lucy`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 等（Manifest 共 13 项权限）；核心 DEX API `AccessibilityService`、`AccessibilityNodeInfo`、`dispatchGesture`；样本 SHA-256 `4c8f0810c0071d199af5b1ab1a332a239a536ab96152abf5445bdee11e77e87d`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_4c8f0810c0071d19.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：数字混写包名伪装播放器启动并弹不可取消俄语诱导窗

* **行为序列与强迫交互**：
  1. 样本以 `Video Player` 为桌面显示名，包名与内部核心类大量使用数字混写（`co1m.andr53oid.gohpat`、`And53roid`、`Admin53Activity`、`Main53Activity`）规避基于常规字符的关键词检测。
  2. 从应用抽屉启动后，`Admin53Activity` 立即弹出不可取消的原生 `AlertDialog`（在 Android 6.0 / SDK<23 以下设备中叠加系统级悬浮窗），宣称必须开启「Android Video Optimization」才能继续观看视频；弹窗仅提供单一 `OK` 按钮且无取消选项，点击后直接跳转系统 `android.settings.ACCESSIBILITY_SETTINGS`。
* **真实诱骗原话 / 界面文案**：

> **【不可取消俄语诱导弹窗（`Admin53Activity` · 真机 UTG 实拍核验）】**
> * 标题：`"Внимание"`（「注意」）
> * 正文：`"Для того что бы продолжить просмотр видео файла, нужно включить Android Video Optimization (потоковую оптимизацию видео), пожалуйста включите ее."`（「为了继续观看视频文件，需要开启 Android Video Optimization（流媒体视频优化），请将其开启。」）
> * 按钮：仅显示 `OK`
>
> **【原文转述话术（无障碍服务 `description` 伪装）】**
> * 在系统无障碍服务的说明文本（`description`）中填入与无障碍权限毫无关系的「开源播放器免许可费」长篇泛论，冒充合法开源视频组件用途。

#### 阶段 2：35 重换行符物理挤出系统无障碍安全警告

* **行为序列与强迫交互**：
  1. 跳转到系统「无障碍（Accessibility）」设置列表后，恶意服务名称在 `Android Video Optimization` 后方硬编码拼接了约 **35 个连续换行符（`\n`）并以单个句点 `.` 收尾**。
  2. 真机 UTG 实拍显示，大量空行在「已下载的应用」列表中将该应用图标直接推挤至列表底部空白处之外；当用户点击开关并弹出系统授权确认框时，对话框中部充斥大段空白，将「完全控制设备」及屏幕读取、代操作风险警示语物理挤出屏幕可视范围，仅顶部露出 `"Allow Android Video Optimization"`。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务标签换行符注入（系统清单与真机渲染实证）】**
> * `"Android Video Optimization \n\n\n...（约 35 个连续空行）...\n."`

#### 阶段 3：拒权返回死循环重弹与自藏桌面图标强控

* **行为序列与强迫交互**：
  1. 当用户在系统授权确认弹窗中点击 `Deny` 拒绝授权并返回时，应用立即触发检测逻辑并在返回后 2 秒内由 `Admin53Activity` 重新弹出同一不可取消的俄语 `"Внимание"` 诱导窗口（持续至 +10.5 秒仍强行锁屏重弹），形成拒权死循环直至用户被迫授权。
  2. 同时应用在运行过程中禁用自身桌面启动图标以隐藏行踪；一旦无障碍权限被授予，载荷即可利用 `AccessibilityNodeInfo` 与 `dispatchGesture` 接管设备自动化点击与后续勒索载荷投递。
* **真实诱骗原话 / 界面文案**：循环重弹阶段 1 相同俄语 `"Внимание"` 诱导弹窗。

![阶段 1–3 实景（本机实拍）：Lucy（4c8f0810c007）9 帧完整真机 UTG 流转，依次记录俄语「Внимание」单一 OK 诱导弹窗、35 重换行推挤空白的无障碍列表与系统授权弹窗以及点 Deny 返回后 +2.0s / +10.5s 死循环重弹画面](../../../../assets/samples/android/4c8f0810c007_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 Manifest 静态锚点**：
  * 未加壳标准 APK（330,735 字节），含 1 个未加壳 DEX（163,848 字节，`packer_hits` 为空）；`AndroidManifest.xml` 声明 13 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`；DEX 字节层命中 `AccessibilityService`、`AccessibilityNodeInfo` 与 `dispatchGesture`。
* **UI 排版对抗与命名混淆手法**：
  * **换行符推挤警告（Whitespace / Newline Push-Offscreen）**：在无障碍服务 `label` 尾部填充约 35 个 `\n` 并以 `.` 结尾，绕开系统确认框对风险说明文本的展示约束，使系统级风险告知在视觉上形同虚设。
  * **数字插字混淆（Leetspeak）**：将包名与关键组件命名构造为 `co1m.andr53oid.gohpat`、`And53roid`、`Admin53Activity`、`Main53Activity`，躲避针对 `android`、`Admin` 等关键字的静态匹配。
  * **无障碍说明错配与自藏图标**：以「开源播放器免许可费」充当无障碍服务用途描述，并主动隐藏桌面启动器图标防止用户事后手动卸载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部网页报告链接（本档案依据本地归档实样逆向与真机 UTG 实测整理）。
* **真实下载样本**：
  * SHA-256：`4c8f0810c0071d199af5b1ab1a332a239a536ab96152abf5445bdee11e77e87d`
  * 本地 APK 载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Lucy_4c8f0810c0071d19.apk`
