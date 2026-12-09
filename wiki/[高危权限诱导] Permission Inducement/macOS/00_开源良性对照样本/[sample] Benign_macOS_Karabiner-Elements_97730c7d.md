# [sample] macOS 开源键盘重映射工具 Karabiner-Elements 合规按需权限引导良性对照样本（97730c7d）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本（v17.0.0）· 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`Karabiner-Elements`（键盘重映射与按键定制工具 `keyboard_remapper`）
  * **开源上游开发者**：`pqrs-org`（GitHub 仓库 `pqrs-org/Karabiner-Elements`）
  * **原始安装包与体积**：`Karabiner-Elements-17.0.0.dmg`（`36,850,918` 字节）
  * **系统设置深链记录**：
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`
    * `x-apple.systempreferences:com.apple.LoginItems-Settings.extension`
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_ListenEvent`
    * `x-apple.systempreferences:com.apple.preference.security?General`
  * **完整 SHA-256**：`97730c7d4dc831cf2fb5b5ee534ed19f885b205bf8470bf6b201f932046a53aa`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-keyboard_remapper_97730c7d4dc831cf.dmg`（原始数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\pqrs-org__Karabiner-Elements\Karabiner-Elements-17.0.0.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：安装包获取与冷启动直入主设置窗口（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并安装 `Karabiner-Elements-17.0.0.dmg`，冷启动直接进入 `Karabiner-Elements Settings` 官方主设置窗口。
  2. 窗口左侧完整呈现 `Simple Modifications`、`Function Keys`、`Complex Modifications`、`Devices`、`Virtual Keyboard`、`Setup` 等真实功能栏目，并在 `Setup` 中分步展示 `Background Services`、`Device Control and Data Access`、`Capture Input Events`、`Driver Extension` 等初始化向导。
  3. 窗口品牌、包名与实际业务功能完全一致，绝不隐藏 Dock 身份、伪造故障错误码或冒充 `System Preferences` / `SecurityAgent`。
* **真实诱骗原话 / 界面文案**：

> **【官方主设置界面真实引导文案（非诱骗话术）】**
> * `"Please enable background services"`（直译：请启用后台服务）
> * `"You need to permit the background services to use Karabiner-Elements. Please enable the following items from System Settings > General > Login Items & Extensions."`（直译：你需要允许后台服务以使用 Karabiner-Elements。请在“系统设置 > 通用 > 登录项与扩展”中启用以下项目。）
> * `"Open System Settings > General > Login Items & Extensions"`（直译：打开“系统设置 > 通用 > 登录项与扩展”）

![阶段 1 实景（官方真实主界面）：Karabiner-Elements Settings 官方主设置窗口，在 Setup -> Background Services 向导页内清晰说明需开启后台服务并附带系统登录项操作示意图与跳转按钮，未伪造系统报错或强锁死界面](../../../assets/samples/macos/oss_official_karabiner_elements_ui.png)

#### 阶段 2：按需触发高危子功能与透明权限引导（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 当用户配置键位重映射、后台守护服务或输入事件捕获等功能时，应用在向导中透明列明每项系统权限（辅助功能、输入监听、登录项与后台扩展）与具体键盘功能的对应关系。
  2. 界面内附带清晰的系统设置路径截图与打开按钮，用户可自由查看说明、暂不操作或随时关闭向导窗口，无强迫死循环重弹。
  3. 点击跳转按钮时，按需通过对应系统设置深链（`Privacy_Accessibility`、`LoginItems-Settings.extension`、`Privacy_ListenEvent`、`General`）打开 macOS 原生设置页面。
* **真实诱骗原话 / 界面文案**：原文未额外记录除阶段 1 官方界面引导文案外的其他弹窗原话（界面内仅以常规可读明文说明权限与功能对应关系）。

![阶段 2 实景（同序列官方真实权限界面参照）：开源工具 OBS Studio 的「Review App Permissions」透明权限清单弹窗参照图，演示合规软件在清单中逐项列出权限用途及跳转按钮并保留 Continue 退出路径的标准交互范式](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：系统设置透明授权与零对抗退出（无防撤权与后台窃密）

* **行为序列与强迫交互**：
  1. 在 macOS「系统设置」的「登录项与扩展」或「隐私与安全性」面板中，`Karabiner-Elements Non-Privileged Agents v3` 与 `Karabiner-Elements Privileged Daemons v3` 等组件以真实命名透明展示，由用户手动开启开关。
  2. 授权或取消后流程正常收尾，绝无跨窗口合成点击、劫持鼠标或阻止用户撤回权限的对抗代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无强迫或诱骗话术）。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 样本 `Karabiner-Elements-17.0.0.dmg`（SHA-256：`97730c7d4dc831cf2fb5b5ee534ed19f885b205bf8470bf6b201f932046a53aa`，大小 `36,850,918` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`Karabiner-Elements`）与 `window_owner_bundle` 真实宿主包名 100% 一致。
* **系统设置深链与无对抗特征**：
  * 静态记录的 4 条 macOS 系统设置标准深链：
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_Accessibility`
    * `x-apple.systempreferences:com.apple.LoginItems-Settings.extension`
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_ListenEvent`
    * `x-apple.systempreferences:com.apple.preference.security?General`
  * 仅在用户主动操作设置向导时按需调用，控件树文本为常规可读明文，无冷启动强锁死循环与跨窗合成点击防撤权逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Karabiner-Elements 官方开源仓库（pqrs-org/Karabiner-Elements）](https://github.com/pqrs-org/Karabiner-Elements)
* **真实下载样本**：
  * 完整 SHA-256：`97730c7d4dc831cf2fb5b5ee534ed19f885b205bf8470bf6b201f932046a53aa`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-keyboard_remapper_97730c7d4dc831cf.dmg`
  * 原始安装包落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\pqrs-org__Karabiner-Elements\Karabiner-Elements-17.0.0.dmg`
