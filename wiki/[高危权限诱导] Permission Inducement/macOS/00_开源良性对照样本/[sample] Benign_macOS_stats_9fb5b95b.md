# [sample] 良性对照：macOS 开源系统监控工具 stats 身份一致与按需权限引导实证（9fb5b95b）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 系统资源监控工具保持真实应用标识并按需透明引导权限，用于端侧反诱骗检测低误报基线校准）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `exelban/stats`，本地归档版本 `Stats.dmg`） · 跨地区通用开源桌面工具，无恶意发案与受害感染指标
* **涉事软件与样本**：开源应用 `stats` / `Stats`（品类 `system_monitor`） · 开源仓库 `https://github.com/exelban/stats` · 安装包 `Stats.dmg`（`8,762,918` B） · SHA-256 `9fb5b95bc5dbe28767e88aff3c54e033cb25d5ca14332ac40e24f03a82f2bc44` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-system_monitor_9fb5b95bc5dbe287.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实身份呈现（标识透明一致、零系统伪装）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱骗）。用户安装 `Stats.dmg` 后冷启动应用，直接呈现 `Stats` 菜单栏与系统资源监控面板（CPU、GPU、RAM、Disk、Bluetooth、Network、Battery、Sensors、Clock 等模块）。
  2. 应用窗口品牌、宿主包名与实际系统监控业务功能完全一致，绝不冒充 `System Preferences` / `SecurityAgent` 或系统守护进程，冷启动亦无虚假系统故障报错阻断或无退路强跳权限页。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立恐吓或诱骗弹窗文案（本样本为良性对照，冷启动不含故障恐吓或假系统提示）。

![阶段 1 实景（官方真实界面）：Stats 应用多监控面板实景拼贴，依次展示 CPU、GPU、RAM、Disk、Bluetooth、Network、Battery、Sensors、Clock 与 Combined modules 等真实可用的系统状态监控视图](../../../assets/samples/macos/oss_official_exelban__stats.png)

#### 阶段 2：用户主动触发高危子功能与透明权限说明

* **行为序列与强迫交互**：
  1. 仅当用户主动开启需要系统级访问能力的具体监控子功能时，`stats` 才弹出与业务功能对应的原生透明说明面板，解释所需权限与功能之间的对应关系。
  2. 权限引导流程保留取消与稍后设置的降级退路，允许用户仅使用无需高危权限的基础监控视图，不强制授权全盘或高危监听权限。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立对话逐字原话（仅核验界面采用原生透明说明面板解释权限与功能对应关系，窗口品牌与宿主包名一致）。

#### 阶段 3：按需触发系统原生权限授权（品牌在系统列表中真实可查）

* **行为序列与强迫交互**：
  1. 在用户确认授权后，应用按需触发 macOS 系统标准隐私权限请求，由用户在「系统设置 → 隐私与安全性」对应面板中自主确认开关。
  2. 系统列表中展示的条目名称与实际应用身份一致且真实可查，无伪装系统组件名、无冷启动强锁死循环，亦无阻断用户取消的操作。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立对话话术（遵循 macOS 原生系统隐私面板交互，无恶意诱导文本）。

![阶段 3 实景（macOS「隐私与安全性 → 输入监听 Input Monitoring」面板参照图）：展示 macOS 系统设置「Input Monitoring」标准权限面板（画面以 Karabiner-Core-Service 开关为例），说明正规工具均在系统列表中以真实可查身份由用户自主开启或关闭](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 4：常规系统状态监控运行（零防撤权与零静默窃密）

* **行为序列与强迫交互**：
  1. 应用启动后在本地持续采集并可视化展示用户启用的硬件与网络性能指标。
  2. 应用内部不包含跨窗合成点击防撤权逻辑，亦无静默窃取敏感文档、键盘输入记录或外传凭据的行为。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段具体交互话术（本样本为良性对照，无窃密或防撤权行为）。

---

### 真实样本静态逆向与代码对抗特征

* **安装包归档信息（已逐字节核验）**：本地落盘安装包 `Stats.dmg`（`8,762,918` B，SHA-256 `9fb5b95bc5dbe28767e88aff3c54e033cb25d5ca14332ac40e24f03a82f2bc44`），对应开源仓库 `exelban/stats`。
* **与恶意权限诱骗样本的关键区分特征**：① 宿主包名与窗口声称品牌 `stats` 100% 一致，绝不冒充 `System Preferences` / `SecurityAgent`；② 冷启动直入可用系统监控主界面，零故障错误码恐吓；③ 100% 保留取消/跳过降级通道，零死循环重弹、零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [exelban/stats 官方 GitHub 仓库](https://github.com/exelban/stats)
* **真实下载样本**：
  * SHA-256：`9fb5b95bc5dbe28767e88aff3c54e033cb25d5ca14332ac40e24f03a82f2bc44`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-system_monitor_9fb5b95bc5dbe287.dmg`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\exelban__stats\Stats.dmg`
