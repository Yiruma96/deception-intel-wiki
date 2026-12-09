# [sample] [良性对照] macOS keycastr (keystroke_visualizer) 合规权限引导与按需交互实证

* **攻击类型**：良性对照样本（Benign Control · 按键可视化工具按需温和索权对照，用于端侧防误报基准，非恶意攻击）
* **活跃时间与地区**：开源对照样本（未标注特定地域与涉案事件 · 收录于本地 macOS 良性对照样本库，仅含本单包实样 `1` 份）
* **涉事软件与样本**：
  * **开源项目与平台**：`keycastr`（品类 `keystroke_visualizer`，开源上游 `keycastr/keycastr`，macOS 桌面端）
  * **涉事二进制与包标识**：`tents_Frameworks_Sparkle.framework_Versions_B_Updater.app_Contents_MacOS_Updater`（文件大小 `290,720` B）
  * **样本 SHA-256**：`5dd9902fb3afdef9f9938ca213277fd8ee2ac7f3dc08924059dd921c05d40a9f`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-keystroke_visualize_5dd9902fb3afdef9.app_Contents_MacOS_Updater`（原解包路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_keycastr_keycastr\tents_Frameworks_Sparkle.framework_Versions_B_Updater.app_Contents_MacOS_Updater`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实业务主界面呈现

* **行为序列与强迫交互**：
  1. 用户启动 `keycastr` 后，冷启动直接进入真实可用的按键可视化功能界面，无虚假系统报错阻断，不隐藏 Dock 服务身份。
  2. 窗口宿主标识（`window_owner_bundle`）与界面声称品牌 `keycastr` 完全一致，绝不冒充 `System Preferences` 或 `SecurityAgent`。

![阶段 1 实景（官方真实界面对照）：KeyCastr 官方按键可视化悬浮窗界面，顶部显示 Apple 图标与「KeyCastr」标题栏，下方紫粉渐变卡片内黑色胶囊实时回显 macOS 组合快捷键「⌥⇧⌘K」](../../../assets/samples/macos/oss_official_keycastr_ui.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；冷启动界面仅展示真实按键回显功能，无任何故障错误码恐吓。

#### 阶段 2：用户主动触发功能与按需透明权限引导

* **行为序列与强迫交互**：
  1. 当用户主动开启键盘事件监听或按键可视化子功能时，界面内采用原生透明说明面板解释权限与功能对应关系。
  2. 引导过程保留取消与跳过退路，按需触发系统标准权限请求，无冷启动强锁死循环。

![阶段 2 实景（官方真实界面对照）：macOS 良性按需权限引导参考界面——OBS Studio 菜单中「Review App Permissions...」（标号 ①）打开深色「Review App Permissions」弹窗，透明列出 Screen Recording、Camera、Microphone、Accessibility 四项权限用途及各自「Open ... Preferences」按钮（标号 ② 至 ⑤），底部保留「Continue」跳过退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术；界面内仅使用原生透明说明面板解释权限与功能对应关系。

#### 阶段 3：系统授权确认与无对抗正常流转

* **行为序列与强迫交互**：
  1. 用户可自主决定是否授予系统输入/辅助功能权限，取消授权不会陷入死循环重弹。
  2. 全流程不存在跨窗口合成点击、防撤权干扰或隐蔽按键窃密回传行为。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **界面与身份一致性特征**：
  * 界面内采用原生透明说明面板解释权限与功能对应关系，窗口声称品牌（`keycastr`）与真实宿主包标识（`window_owner_bundle`）一致。
  * 控件树文本为常规可读明文，未采用隐藏或混淆文本对抗。
* **无对抗合规行为特征**：
  * 按需触发系统标准权限请求，无冷启动强锁死循环。
  * 保留取消/跳过降级通道，零死循环重弹、零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [keycastr/keycastr（GitHub 开源仓库）](https://github.com/keycastr/keycastr)
* **真实下载样本**：
  * SHA-256：`5dd9902fb3afdef9f9938ca213277fd8ee2ac7f3dc08924059dd921c05d40a9f`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-keystroke_visualize_5dd9902fb3afdef9.app_Contents_MacOS_Updater`
