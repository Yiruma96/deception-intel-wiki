# [sample] macOS 开源显示管理工具 BetterDisplay 合规按需权限引导良性对照样本（856cd8a0）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本（v5.3.3）· 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`BetterDisplay`（显示器管理与分辨率调节工具 `display_utility`）
  * **开源上游开发者**：`waydabber`（GitHub 仓库 `waydabber/BetterDisplay`）
  * **原始安装包与体积**：`BetterDisplay-v5.3.3.dmg`（`33,749,696` 字节）
  * **完整 SHA-256**：`856cd8a0f5fa78d270aa9b71960789d58175e7c70df8de9ec5b6d267ee7eb1c9`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-display_utility_856cd8a0f5fa78d2.dmg`（原始数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\waydabber__BetterDisplay\BetterDisplay-v5.3.3.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：安装包获取与冷启动直入主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并打开 `BetterDisplay-v5.3.3.dmg` 进行常规安装与启动。
  2. 应用冷启动后直接进入真实可用的业务主界面，不在启动阶段隐藏 Dock 图标或冒充 `System Preferences`、`SecurityAgent` 等苹果系统服务进程。
  3. 无虚假系统故障报错、无错误码恐吓，也不存在无退出路径的冷启动强阻断弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字界面文案（本样本为良性对照软件，无施害方诱骗话术；窗口品牌与真实宿主包名保持一致）。

![阶段 1 实景（本样本实提应用图标）：从 BetterDisplay-v5.3.3.dmg 提取的应用图标资产，呈现真实工具标识，未冒充 macOS 系统守护进程或安全弹窗图标](../../../assets/samples/macos/856cd8a0f5fa_app_icon.png)

#### 阶段 2：按需触发高危子功能与透明权限引导（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击依赖系统高危能力的特定显示管理子功能时，应用才按需弹出与当前业务功能强对应的原生透明说明面板。
  2. 权限说明明确解释所请求权限与功能之间的对应关系，不以“系统崩溃/账号风险/驱动缺失”等虚假借口胁迫授权。
  3. 界面保留完整的“取消 / 稍后设置”等降级退路，用户拒绝后不会陷入死循环重弹或强锁死界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字弹窗文案（仅记录界面采用原生透明说明面板解释权限与功能对应关系）。

#### 阶段 3：系统设置透明授权与无对抗结束（零跨窗合成点击）

* **行为序列与强迫交互**：
  1. 若用户同意授权，应用按需引导至 macOS「系统设置 → 隐私与安全性」对应系统原生权限面板（如屏幕录制等标准系统授权流程），由用户自主开启开关。
  2. 在系统设置列表中，应用保持真实可查的自身名称与包身份，不通过 `com.apple.*` 命名伪装系统组件。
  3. 授权或取消后流程自然结束，无任何跨窗口合成点击、劫持鼠标或阻止用户撤销权限的防撤权回环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无强迫或诱骗话术）。

![阶段 3 实景（同序列官方真实权限界面参照）：macOS「系统设置 → 隐私与安全性 → 输入监听（Input Monitoring）」原生授权面板参照图，演示合规应用在系统列表中以真实名称（图中参照示例为 Karabiner-Core-Service）透明供用户自主开关授权](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 样本 `BetterDisplay-v5.3.3.dmg`（SHA-256：`856cd8a0f5fa78d270aa9b71960789d58175e7c70df8de9ec5b6d267ee7eb1c9`，大小 `33,749,696` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`BetterDisplay`）与系统底层 `window_owner_bundle` 真实宿主包名保持一致，未伪装系统组件。
* **无对抗交互与控件树可见性特征**：
  * 界面文本在控件树中为常规可读明文，未采用隐藏层、透明遮罩、图形化混淆文本或不可读控件对抗端侧解析。
  * 无冷启动强跳死循环深链，按需触发 macOS 标准 TCC 权限请求，无防撤权及跨窗合成点击逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BetterDisplay 官方开源仓库（waydabber/BetterDisplay）](https://github.com/waydabber/BetterDisplay)
* **真实下载样本**：
  * 完整 SHA-256：`856cd8a0f5fa78d270aa9b71960789d58175e7c70df8de9ec5b6d267ee7eb1c9`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-display_utility_856cd8a0f5fa78d2.dmg`
  * 原始安装包落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\waydabber__BetterDisplay\BetterDisplay-v5.3.3.dmg`
