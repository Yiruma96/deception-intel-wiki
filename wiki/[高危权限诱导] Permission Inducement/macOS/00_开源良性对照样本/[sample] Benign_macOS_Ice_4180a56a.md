# [sample] macOS 开源菜单栏管理工具 Ice 合规按需权限引导良性对照样本（4180a56a）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本 · 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`Ice`（菜单栏管理与布局工具 `menubar_manager`）
  * **开源上游开发者**：`jordanbaird`（GitHub 仓库 `jordanbaird/Ice`）
  * **原始二进制与体积**：`Ice.app_Contents_MacOS_Ice`（`4,211,568` 字节）
  * **系统设置深链记录**：`x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture`
  * **完整 SHA-256**：`4180a56a19e04d84184014a9e75fd42a995a1a3fc690232c54d115f9ea0daad6`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-menubar_manager_4180a56a19e04d84.app_Contents_MacOS_Ice`（原始解包归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_jordanbaird_Ice\Ice.app_Contents_MacOS_Ice`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：应用启动与直入真实功能主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并启动 `Ice`。
  2. 冷启动直接进入真实可用的 `Ice` 设置主界面（包含 `General`、`Menu Bar Layout`、`Menu Bar Appearance`、`Hotkeys`、`Advanced`、`Updates`、`About` 等功能导航栏），右侧直观展示 `Visible Section`、`Hidden Section` 与 `Always-Hidden Section` 菜单栏布局区。
  3. 窗口品牌、包名与实际业务功能完全一致，不在冷启动阶段伪造系统报错或无退路强跳权限设置页。
* **真实诱骗原话 / 界面文案**：

> **【官方主界面真实功能提示文案（非诱骗话术）】**
> * `"Drag to arrange your menu bar items"`（直译：拖动以排列你的菜单栏项目）
> * `"Tip: you can also arrange menu bar items by Command + dragging them in the menu bar"`（直译：提示：你也可以在菜单栏中按住 Command 键拖动来排列菜单栏项目）

![阶段 1 实景（官方真实主界面）：开源工具 Ice 的真实设置主窗口，左侧为 General、Menu Bar Layout 等功能菜单，右侧展示 Visible/Hidden/Always-Hidden Section 菜单栏图标拖动布局界面，无虚假故障报错或强跳阻断](../../../assets/samples/macos/oss_official_jordanbaird__Ice.png)

#### 阶段 2：按需触发菜单栏高危子功能与透明权限引导（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动启用依赖屏幕捕获等系统能力的具体菜单栏管理子功能时，应用才按需弹出原生透明权限说明面板。
  2. 面板如实说明权限与菜单栏图标捕获/管理功能的对应关系，并保留完整的取消或稍后设置的降级退路，无死循环重弹。
  3. 当用户选择前往设置时，应用通过系统标准 URL Scheme `x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture` 跳转至系统「隐私与安全性 → 屏幕录制」面板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字弹窗文案（仅记录界面内采用原生透明说明面板解释权限与功能对应关系）。

#### 阶段 3：系统设置透明授权与零对抗退出（无防撤权与后台窃密）

* **行为序列与强迫交互**：
  1. 在 macOS 系统设置对应隐私面板中，`Ice` 以真实身份供用户自主开启或关闭授权开关，绝不冒充 `System Preferences` 或 `SecurityAgent`。
  2. 授权流程全程不存在跨窗口合成点击、防撤权回环或隐蔽凭据窃取行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无强迫或诱骗话术）。

![阶段 3 实景（同序列官方真实权限界面参照）：macOS「系统设置 → 隐私与安全性 → 输入监听（Input Monitoring）」原生面板参照图（图中参照应用项为 Karabiner-Core-Service），展示系统列表透明列明应用身份并由用户自主开关权限的标准交互](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 主二进制样本 `Ice.app_Contents_MacOS_Ice`（SHA-256：`4180a56a19e04d84184014a9e75fd42a995a1a3fc690232c54d115f9ea0daad6`，大小 `4,211,568` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`Ice`）与 `window_owner_bundle` 真实宿主包名 100% 一致。
* **系统设置深链与无对抗特征**：
  * 二进制静态提取的系统设置跳转深链为 `x-apple.systempreferences:com.apple.preference.security?Privacy_ScreenCapture`，仅在按需引导时使用，无冷启动强锁死循环。
  * 界面控件树文本为常规可读明文，零跨窗口合成点击防撤权或隐蔽遮罩逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ice 官方开源仓库（jordanbaird/Ice）](https://github.com/jordanbaird/Ice)
* **真实下载样本**：
  * 完整 SHA-256：`4180a56a19e04d84184014a9e75fd42a995a1a3fc690232c54d115f9ea0daad6`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-menubar_manager_4180a56a19e04d84.app_Contents_MacOS_Ice`
  * 原始解包落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_jordanbaird_Ice\Ice.app_Contents_MacOS_Ice`
