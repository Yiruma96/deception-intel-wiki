# [sample] macOS 开源应用卸载清理工具 Pearcleaner 合规按需权限引导良性对照样本（fa14f2c7）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本 · 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`Pearcleaner`（应用卸载与残留清理工具 `app_uninstaller`）
  * **开源上游开发者**：`alienator88`（GitHub 仓库 `alienator88/Pearcleaner`）
  * **原始安装包与体积**：`Pearcleaner.dmg`（`10,597,633` 字节）
  * **系统设置深链记录**：
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_AllFiles`
    * `x-apple.systempreferences:com.apple.settings.Storage`
  * **完整 SHA-256**：`fa14f2c7246109b3373b3462aa81717a5fa2488afa41ca5c5a87384c88749aa6`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-app_uninstaller_fa14f2c7246109b3.dmg`（原始数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\alienator88__Pearcleaner\Pearcleaner.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安装包获取与冷启动直入主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并挂载 `Pearcleaner.dmg` 进行常规安装与启动。
  2. 应用冷启动后直接进入真实可用的业务主界面（左侧列出已安装的用户及系统应用清单与占用体积，右侧展示本地 SSD 磁盘容量与可用空间概览），不在启动阶段隐藏 Dock 图标或冒充 `System Preferences`、`SecurityAgent` 等苹果系统服务进程。
  3. 无虚假系统故障报错、无错误码恐吓，也不存在无退出路径的冷启动强阻断弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方诱骗话术（本样本为良性对照软件；主界面展示真实应用列表与磁盘信息，窗口品牌与真实宿主包名一致）。

![阶段 1 实景（官方真实主界面）：Pearcleaner 深色官方主窗口实景，左侧边栏提供搜索框与「User」「System」应用列表（含 Google、Instagram、1Password、AppCleaner 等及占用大小），右侧显示「SSD」根目录路径、可用空间（305.96 GB）及底部提示「Select an app from the sidebar to begin」，冷启动直入可用界面而无虚假报错阻断](../../../assets/samples/macos/oss_official_alienator88__Pearcleaner.png)

#### 阶段 2：按需触发高危子功能与透明权限引导（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动选择卸载应用并触发涉及受保护目录删除或 Finder 扩展的高危清理子功能时，应用才按需提供与业务强对应的透明权限说明。
  2. 权限说明在 `Info.plist` 中明确指出需要完全磁盘访问权限以删除无权限位置的文件（`NSSystemAdministrationUsageDescription`）以及启用 Finder 扩展所需权限（`NSSystemExtensionUsageDescription`），不以“系统崩溃/安全感染”等虚假借口胁迫授权。
  3. 界面保留完整的“取消 / 稍后设置”等降级退路，用户拒绝后不会陷入死循环重弹或强锁死界面。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术（合规权限用途说明原话见静态特征中的 `Info.plist` 字段记录）。

#### 阶段 3：系统设置透明授权与无对抗结束（零跨窗合成点击）

* **行为序列与强迫交互**：
  1. 若用户同意授权，应用按需通过系统标准深链（`Privacy_AllFiles`、`settings.Storage`）引导至 macOS「系统设置」对应原生面板，由用户自主开启权限开关。
  2. 在系统设置列表中，应用保持真实可查的自身名称与包身份，不通过 `com.apple.*` 命名伪装系统组件。
  3. 授权或取消后流程自然结束，无任何跨窗口合成点击、劫持鼠标或阻止用户撤销权限的防撤权回环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无施害方诱骗话术）。

![阶段 3 实景（同序列官方真实权限界面参照）：macOS「系统设置 → 隐私与安全性 → 输入监听（Input Monitoring）」原生授权面板参照图，演示合规应用在系统列表中以真实名称（图中参照示例为 Karabiner-Core-Service，开关被红框与箭头标注）透明供用户自主开关授权](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 样本 `Pearcleaner.dmg`（SHA-256：`fa14f2c7246109b3373b3462aa81717a5fa2488afa41ca5c5a87384c88749aa6`，大小 `10,597,633` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`Pearcleaner`）与系统底层 `window_owner_bundle` 真实宿主包名保持一致，未伪装系统组件。
* **合规权限声明、系统深链与无对抗特征**：
  * `Info.plist` 声明字段：
    * `NSSystemAdministrationUsageDescription`：`"Pearcleaner requires full disk access to be able to delete files in locations with no permission"`
    * `NSSystemExtensionUsageDescription`：`"Pearcleaner requires this permission for the Finder Extension"`
  * 静态记录的 macOS 系统设置标准深链：
    * `x-apple.systempreferences:com.apple.preference.security?Privacy_AllFiles`
    * `x-apple.systempreferences:com.apple.settings.Storage`
  * 界面文本在控件树中为常规可读明文，未采用隐藏层、透明遮罩、图形化混淆文本或不可读控件对抗端侧解析；仅按需触发标准系统设置跳转，无冷启动强锁死循环及跨窗合成点击防撤权逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Pearcleaner 官方开源仓库（alienator88/Pearcleaner）](https://github.com/alienator88/Pearcleaner)
* **真实下载样本**：
  * 完整 SHA-256：`fa14f2c7246109b3373b3462aa81717a5fa2488afa41ca5c5a87384c88749aa6`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-app_uninstaller_fa14f2c7246109b3.dmg`
  * 原始安装包落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\alienator88__Pearcleaner\Pearcleaner.dmg`
