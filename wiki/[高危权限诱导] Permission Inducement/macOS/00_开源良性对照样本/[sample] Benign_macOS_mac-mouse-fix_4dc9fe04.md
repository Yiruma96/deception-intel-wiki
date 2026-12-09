# [sample] [良性对照] macOS mac-mouse-fix (mouse_driver_utility) 合规权限引导与按需交互实证

* **攻击类型**：良性对照样本（Benign Control · 鼠标按键与滚轮增强工具按需温和索权对照，用于端侧防误报基准，非恶意攻击）
* **活跃时间与地区**：开源对照样本（未标注特定地域与涉案事件 · 收录于本地 macOS 良性对照样本库，仅含本单包实样 `1` 份）
* **涉事软件与样本**：
  * **开源项目与平台**：`mac-mouse-fix`（品类 `mouse_driver_utility`，开源上游 `noah-nuebling/mac-mouse-fix`，macOS 桌面端）
  * **涉事二进制与包标识**：`Mac_Mouse_Fix.app_Contents_MacOS_Mac_Mouse_Fix`（文件大小 `4,010,256` B）
  * **样本 SHA-256**：`4dc9fe0466965531cf0c85c8abf80ebd5d4f1644bf4ef6acaf666864ba6109f5`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-mouse_driver_utilit_4dc9fe0466965531.app_Contents_MacOS_Mac_Mouse_Fix`（原解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_noah-nuebling_mac-mouse-fix\Mac_Mouse_Fix.app_Contents_MacOS_Mac_Mouse_Fix`）
  * **系统设置跳转深链**：`x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实业务主界面呈现

* **行为序列与强迫交互**：
  1. 用户启动 `mac-mouse-fix`（Mac Mouse Fix）后，冷启动直接进入真实可用的鼠标配置主窗口，包含 `General`、`Buttons`、`Scrolling`、`About` 标签页、按键捕捉区域及 `Button 4` / `Button 5` 动作映射列表，底部提供 `Options...` 与 `Restore Defaults...` 按钮。
  2. 窗口宿主标识（`window_owner_bundle`）与界面声称品牌 `mac-mouse-fix` 完全一致，无假故障报错阻断，也不隐藏 Dock 冒充系统服务。

![阶段 1 实景（官方真实界面对照）：Mac Mouse Fix 真实设置窗口，顶部含 General、Buttons、Scrolling、About 标签页，中间为「+」鼠标按键捕捉区与 Button 4/Button 5 映射列表，底部为 Options... 与 Restore Defaults... 按钮](../../../assets/samples/macos/oss_official_noah-nuebling__mac-mouse-fix.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；冷启动无任何虚假错误码或恐吓提示。

#### 阶段 2：用户主动触发功能与按需透明权限引导

* **行为序列与强迫交互**：
  1. 当用户主动点击并启用鼠标按键重映射等核心交互功能时，界面内采用原生透明说明面板解释辅助功能/输入监听权限与业务功能的对应关系。
  2. 引导过程完整保留取消与稍后降级退路，仅在用户确认前往开启时调用系统设置深链 `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`。

![阶段 2 实景（官方真实界面对照）：macOS「Privacy & Security → Input Monitoring」系统设置参考界面，说明允许应用监听键盘输入（Allow the applications below to monitor input from your keyboard even while using other applications.），列表中应用名称与开关状态真实可查](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；界面内仅使用原生透明说明面板解释权限与功能对应关系。

#### 阶段 3：系统授权确认与无对抗正常流转

* **行为序列与强迫交互**：
  1. 用户可在系统设置中自主决定是否授予权限，若取消或拒绝，应用不会死循环重弹强制跳页。
  2. 全流程不存在跨窗口合成点击、防撤权锁死或隐蔽监听外传行为。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **系统设置跳转深链与界面配置**：
  * 系统设置跳转 URI：`x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`
  * 界面内采用原生透明说明面板解释权限与功能对应关系，窗口声称品牌（`mac-mouse-fix`）与真实宿主包标识（`window_owner_bundle`）一致。
* **界面与行为核验特征**：
  * 控件树文本为常规可读明文，未采用隐藏文本或遮罩对抗。
  * 冷启动直入可用业务主界面，保留取消/跳过降级通道，零死循环重弹、零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [noah-nuebling/mac-mouse-fix（GitHub 开源仓库）](https://github.com/noah-nuebling/mac-mouse-fix)
* **真实下载样本**：
  * SHA-256：`4dc9fe0466965531cf0c85c8abf80ebd5d4f1644bf4ef6acaf666864ba6109f5`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-mouse_driver_utilit_4dc9fe0466965531.app_Contents_MacOS_Mac_Mouse_Fix`
