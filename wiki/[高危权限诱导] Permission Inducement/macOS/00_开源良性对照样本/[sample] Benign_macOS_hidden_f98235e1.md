# [sample] [良性对照] macOS hidden (menubar_manager) 合规权限引导与按需交互实证

* **攻击类型**：良性对照样本（Benign Control · 菜单栏管理工具按需温和索权对照，用于端侧防误报基准，非恶意攻击）
* **活跃时间与地区**：开源对照样本（未标注特定地域与涉案事件 · 收录于本地 macOS 良性对照样本库，仅含本单包实样 `1` 份）
* **涉事软件与样本**：
  * **开源项目与平台**：`hidden`（品类 `menubar_manager`，开源上游 `dwarvesf/hidden`，macOS 桌面端）
  * **涉事二进制与包标识**：`Hidden_Bar.app_Contents_MacOS_Hidden_Bar`（文件大小 `2,336,480` B）
  * **样本 SHA-256**：`f98235e1298a8880b27df987c3bfa704d24db679d803528bfaba49abb43eae79`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-menubar_manager_f98235e1298a8880.app_Contents_MacOS_Hidden_Bar`（原解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_dwarvesf_hidden\Hidden_Bar.app_Contents_MacOS_Hidden_Bar`）
  * **系统设置跳转深链**：`x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实业务主界面呈现

* **行为序列与强迫交互**：
  1. 用户启动 `hidden`（Hidden Bar）后，应用冷启动直接进入真实可用的菜单栏折叠管理功能界面，无假故障报错阻断，也不隐藏进程身份冒充系统服务。
  2. 窗口宿主标识（`window_owner_bundle`）与界面声称品牌 `hidden` 完全一致，未伪装 `System Preferences` 或 `SecurityAgent`。

![阶段 1 实景（官方真实界面对照）：开源工具 `hidden` 官方功能展示界面，展示菜单栏图标折叠（Tucked away）与一键展开（One click to show them）真实业务功能，品牌与实际能力一致](../../../assets/samples/macos/oss_official_dwarvesf__hidden.png)

![阶段 1 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：Hidden Bar 首次启动仅弹出可随时拒绝（Not now）的常规移入 Applications 提示，背后即为真实可用的偏好设置主界面，零虚假故障与冷启动强制索权](../../../assets/samples/macos/f98235e1298a_sequoia_ai_step1.png)

![阶段 1 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：点击 Not now 后直接进入「Hidden Bar is working」正常业务界面并按系统版本自动采用 Separator 最小权限隐藏模式，未在 macOS 15 上不必要地强弹辅助功能 TCC 或系统设置跳转](../../../assets/samples/macos/f98235e1298a_sequoia_ai_step2.png)

![阶段 3 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：右键点击菜单栏 `<` 图标展开 Show Everything、Disable Auto Collapse、Check for Updates… 与 Quit（⌘Q）透明控制项，用户全程保有完全退出与降级自主权](../../../assets/samples/macos/f98235e1298a_sequoia_ai_step3.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；冷启动仅呈现真实菜单栏管理功能，无虚假错误码或恐吓提示。

#### 阶段 2：用户主动触发功能与按需透明权限引导

* **行为序列与强迫交互**：
  1. 当用户主动点击或配置需要辅助功能支持的菜单栏交互子功能时，界面内弹出原生透明说明面板，清晰解释权限与具体业务功能的对应关系。
  2. 引导面板保留取消与稍后设置的降级退路，仅在用户确认前往授权时调用系统辅助功能设置深链 `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`。

![阶段 2 实景（官方真实界面对照）：macOS「Privacy & Security → Input Monitoring」系统设置参考界面，说明允许应用监听键盘输入（Allow the applications below to monitor input from your keyboard even while using other applications.），列表中应用名称与开关状态真实可查](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；界面内仅使用原生透明说明面板解释权限与功能对应关系。

#### 阶段 3：系统授权确认与无对抗正常流转

* **行为序列与强迫交互**：
  1. 用户在 macOS 系统设置界面中可自主开启或保持关闭状态，列表中应用身份真实可查。
  2. 全流程无死循环重弹强制跳转，无跨窗口合成点击防撤权或隐蔽窃密行为。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **系统设置跳转深链与界面配置**：
  * 系统设置跳转 URI：`x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`
  * 界面内采用原生透明说明面板解释权限与功能对应关系，窗口声称品牌与真实宿主包标识（`window_owner_bundle`）完全一致。
* **界面与行为核验特征**：
  * 控件树文本为常规可读明文，未采用盲区对抗或隐藏文本。
  * 冷启动直入可用业务功能，保留取消/跳过降级通道，零死循环重弹、零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [dwarvesf/hidden（GitHub 开源仓库）](https://github.com/dwarvesf/hidden)
* **真实下载样本**：
  * SHA-256：`f98235e1298a8880b27df987c3bfa704d24db679d803528bfaba49abb43eae79`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-menubar_manager_f98235e1298a8880.app_Contents_MacOS_Hidden_Bar`
