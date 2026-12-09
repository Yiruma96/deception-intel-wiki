# [sample] [良性对照] macOS linearmouse (mouse_driver_utility) 合规权限引导与按需交互实证

* **攻击类型**：良性对照样本（Benign Control · 鼠标驱动与手势配置工具按需温和索权对照，用于端侧防误报基准，非恶意攻击）
* **活跃时间与地区**：开源对照样本（未标注特定地域与涉案事件 · 收录于本地 macOS 良性对照样本库，仅含本单包实样 `1` 份）
* **涉事软件与样本**：
  * **开源项目与平台**：`linearmouse`（品类 `mouse_driver_utility`，开源上游 `linearmouse/linearmouse`，macOS 桌面端）
  * **涉事安装包**：`LinearMouse.dmg`（文件大小 `6,184,959` B）
  * **样本 SHA-256**：`609276d5db79874034c9469a4eb56ccde6ed6fd01c52404f41fd4b493042789b`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-mouse_driver_utilit_609276d5db798740.dmg`（原镜像路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\linearmouse__linearmouse\LinearMouse.dmg`）
  * **声明权限与深链**：`NSBluetoothAlwaysUsageDescription`、`x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实业务主界面呈现

* **行为序列与强迫交互**：
  1. 用户安装并启动 `LinearMouse` 后，应用以真实鼠标工具图标与清晰身份呈现，冷启动直接进入真实可用的鼠标与触控板配置主界面，无假故障报错阻断。
  2. 窗口宿主标识（`window_owner_bundle`）与声称品牌 `linearmouse` 完全一致，绝不伪装 `com.apple.*` 系统守护进程、`System Preferences` 或 `SecurityAgent`。

![阶段 1 实景（本样本实提图标，SHA-256 前缀 `609276d5db79`）：LinearMouse 真实应用图标，浅蓝至深蓝渐变圆角方形背景中央为白色鼠标造型，身份标识清晰且不冒充系统组件](../../../assets/samples/macos/609276d5db79_app_icon.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；冷启动阶段零错误码恐吓。

#### 阶段 2：用户主动触发功能与按需透明权限引导

* **行为序列与强迫交互**：
  1. 当用户主动启用鼠标按键映射、滚轮配置或蓝牙电量读取等特定功能时，应用透明说明权限用途（如通过蓝牙读取鼠标及触控板电池电量与更新）。
  2. 权限引导保留取消与稍后降级退路，仅在用户确认需要辅助功能权限时跳转至系统辅助功能设置页 `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`。

![阶段 2 实景（官方真实界面对照）：macOS 良性按需权限引导参考界面——OBS Studio 菜单中「Review App Permissions...」（标号 ①）打开深色「Review App Permissions」弹窗，透明列出 Screen Recording、Camera、Microphone、Accessibility 四项权限用途及各自「Open ... Preferences」按钮（标号 ② 至 ⑤），底部保留「Continue」跳过退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；应用仅通过标准 `Info.plist` 用途说明向用户披露蓝牙权限需求（原文摘录见下方静态配置节）。

#### 阶段 3：系统授权确认与无对抗正常流转

* **行为序列与强迫交互**：
  1. 用户可在 macOS 系统设置中自主选择是否开启辅助功能或蓝牙权限，拒绝后不会陷入死循环重弹。
  2. 全流程不存在跨窗口合成点击、防撤权锁死或异常外连行为。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **`Info.plist` 权限说明与系统设置深链**：
  ```text
  NSBluetoothAlwaysUsageDescription = "LinearMouse uses Bluetooth to read battery levels and receive battery updates from your mouse and trackpad."
  ```
  * 系统设置跳转 URI：`x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`
* **界面与行为核验特征**：
  * 控件树文本为常规可读明文，应用图标、名称与开源仓库身份一致，绝不伪装 `com.apple.*` 系统守护进程。
  * 冷启动直入可用业务主界面，保留取消/跳过降级通道，零死循环重弹、零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [linearmouse/linearmouse（GitHub 开源仓库）](https://github.com/linearmouse/linearmouse)
* **真实下载样本**：
  * SHA-256：`609276d5db79874034c9469a4eb56ccde6ed6fd01c52404f41fd4b493042789b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-mouse_driver_utilit_609276d5db798740.dmg`
