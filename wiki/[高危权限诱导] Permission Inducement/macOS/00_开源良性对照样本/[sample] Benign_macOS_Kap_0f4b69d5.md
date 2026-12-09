# [sample] macOS 开源录屏工具 Kap 合规按需权限引导良性对照样本（0f4b69d5）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本（v3.6.0-arm64）· 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`Kap`（开源屏幕录制工具 `screen_recorder`）
  * **开源上游开发者**：`wulkano`（GitHub 仓库 `wulkano/Kap`）
  * **原始安装包与体积**：`Kap-3.6.0-arm64.dmg`（`124,651,995` 字节）
  * **系统设置深链记录**：`x-apple.systempreferences:com.apple.preference.security?`
  * **完整 SHA-256**：`0f4b69d5fd4ec59da7b6e153722314c93dc263db2b81c0d0191e256360473ce3`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-screen_recorder_0f4b69d5fd4ec59d.dmg`（原始数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\wulkano__Kap\Kap-3.6.0-arm64.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：安装包获取与冷启动直入主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道下载并打开 `Kap-3.6.0-arm64.dmg` 安装启动 `Kap`。
  2. 冷启动直接进入真实可用的录屏控制主界面，不隐藏 Dock 身份，不冒充 `System Preferences` 或 `SecurityAgent` 等苹果系统组件。
  3. 无虚假故障报错码或系统安全警告阻断正常交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字界面文案（本样本为良性对照软件，无施害方诱骗话术；窗口品牌与真实宿主包名一致）。

![阶段 1 实景（本样本实提应用图标）：从 Kap-3.6.0-arm64.dmg 提取的应用图标资产，呈现 Kap 标志性渐变圆环图标与真实工具身份，未冒充 macOS 系统服务图标](../../../assets/samples/macos/0f4b69d5fd4e_app_icon.png)

#### 阶段 2：按需触发录屏子功能与透明权限引导（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击录制屏幕等核心高危子功能时，应用才通过原生透明说明面板解释所需屏幕录制权限与录屏功能之间的对应关系。
  2. 引导过程中保留完整的取消或稍后设置的降级退路，拒绝后不会陷入死循环重弹或界面锁定。
  3. 用户确认前往设置时，通过系统标准 URL Scheme `x-apple.systempreferences:com.apple.preference.security?` 引导跳转至 macOS「系统设置 → 隐私与安全性」面板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字弹窗文案（仅记录界面内采用原生透明说明面板解释权限与功能对应关系）。

![阶段 2 实景（同序列官方真实权限界面参照）：开源工具 OBS Studio 的「Review App Permissions」透明权限清单弹窗参照图，展示合规音视频/录屏软件透明列出 Screen Recording、Camera、Microphone、Accessibility 用途及跳转按钮并保留 Continue 按钮退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：系统设置透明授权与零对抗退出（无防撤权与后台窃密）

* **行为序列与强迫交互**：
  1. 用户在系统设置原生隐私面板中以 `Kap` 真实名称自主勾选授权开关。
  2. 全程零跨窗口合成点击、零隐蔽后台驻留防撤权或凭据钓鱼行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无强迫或诱骗话术）。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 样本 `Kap-3.6.0-arm64.dmg`（SHA-256：`0f4b69d5fd4ec59da7b6e153722314c93dc263db2b81c0d0191e256360473ce3`，大小 `124,651,995` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`Kap`）与 `window_owner_bundle` 真实宿主包名 100% 一致，绝不冒充系统进程。
* **系统设置深链与无对抗特征**：
  * 安装包关联系统设置深链 `x-apple.systempreferences:com.apple.preference.security?`，按需触发系统标准权限请求，无冷启动强锁死循环。
  * 控件树文本为常规可读明文，无文本隐匿或防撤权合成点击对抗。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kap 官方开源仓库（wulkano/Kap）](https://github.com/wulkano/Kap)
* **真实下载样本**：
  * 完整 SHA-256：`0f4b69d5fd4ec59da7b6e153722314c93dc263db2b81c0d0191e256360473ce3`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-screen_recorder_0f4b69d5fd4ec59d.dmg`
  * 原始安装包落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\wulkano__Kap\Kap-3.6.0-arm64.dmg`
