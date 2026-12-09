# [sample] macOS 开源剪贴板管理工具 Maccy 合规按需权限引导良性对照样本（676958a5）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本 · 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`Maccy`（剪贴板管理工具 `clipboard_manager`）
  * **开源上游开发者**：`p0deje`（GitHub 仓库 `p0deje/Maccy`）
  * **原始载荷与体积**：`Maccy.app_Contents_MacOS_Maccy`（`5,027,200` 字节）
  * **完整 SHA-256**：`676958a599aaf82c8fd518ef3258467e808ab298ff472261ce8341006d511f38`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-clipboard_manager_676958a599aaf82c.app_Contents_MacOS_Maccy`（原始数据集归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_p0deje_Maccy\Maccy.app_Contents_MacOS_Maccy`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用获取与冷启动直入主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并启动 `Maccy` 应用（可执行载荷 `Maccy.app_Contents_MacOS_Maccy`）。
  2. 应用冷启动后直接进入真实可用的业务主界面，不在启动阶段隐藏 Dock 图标或冒充 `System Preferences`、`SecurityAgent` 等苹果系统服务进程。
  3. 无虚假系统故障报错、无错误码恐吓，也不存在无退出路径的冷启动强阻断弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字界面文案（本样本为良性对照软件，无施害方诱骗话术；窗口品牌与真实宿主包名保持一致）。

#### 阶段 2：按需触发高危子功能与透明权限引导（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击依赖系统高危能力的剪贴板监听或自动粘贴子功能时，应用才按需弹出与当前业务功能强对应的原生透明说明面板。
  2. 权限说明明确解释所请求权限与剪贴板管理功能之间的对应关系，不以“系统崩溃/数据异常/驱动缺失”等虚假借口胁迫授权。
  3. 界面保留完整的“取消 / 稍后设置”等降级退路，用户拒绝后不会陷入死循环重弹或强锁死界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字弹窗文案（仅记录界面内采用原生透明说明面板解释权限与功能对应关系）。

![阶段 2 实景（同序列官方真实权限界面参照）：macOS 开源工具 OBS Studio 菜单「Review App Permissions...」（标注①）与深色「Review App Permissions」弹窗，透明列出 Screen Recording、Camera、Microphone、Accessibility 四项权限用途及对应「Open ... Preferences」跳转按钮（标注②至⑤），顶部说明权限非强制且可随时在之后开启，底部保留「Continue」退出退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：系统设置透明授权与无对抗结束（零跨窗合成点击）

* **行为序列与强迫交互**：
  1. 若用户同意授权，应用按需触发 macOS 系统标准权限请求并引导至「系统设置 → 隐私与安全性」对应原生面板，由用户自主开启开关。
  2. 在系统设置列表中，应用保持真实可查的自身名称与包身份，不通过 `com.apple.*` 命名伪装系统组件。
  3. 授权或取消后流程自然结束，无任何跨窗口合成点击、劫持鼠标或阻止用户撤销权限的防撤权回环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无施害方诱骗话术）。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 样本 `Maccy.app_Contents_MacOS_Maccy`（SHA-256：`676958a599aaf82c8fd518ef3258467e808ab298ff472261ce8341006d511f38`，大小 `5,027,200` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`Maccy`）与系统底层 `window_owner_bundle` 真实宿主包名保持一致，未伪装系统组件。
* **无对抗交互与控件树可见性特征**：
  * 界面文本在控件树中为常规可读明文，未采用隐藏层、透明遮罩、图形化混淆文本或不可读控件对抗端侧解析。
  * 无冷启动强跳死循环深链，按需触发 macOS 标准 TCC 权限请求，无防撤权及跨窗合成点击逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Maccy 官方开源仓库（p0deje/Maccy）](https://github.com/p0deje/Maccy)
* **真实下载样本**：
  * 完整 SHA-256：`676958a599aaf82c8fd518ef3258467e808ab298ff472261ce8341006d511f38`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-clipboard_manager_676958a599aaf82c.app_Contents_MacOS_Maccy`
  * 原始二进制落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_p0deje_Maccy\Maccy.app_Contents_MacOS_Maccy`
