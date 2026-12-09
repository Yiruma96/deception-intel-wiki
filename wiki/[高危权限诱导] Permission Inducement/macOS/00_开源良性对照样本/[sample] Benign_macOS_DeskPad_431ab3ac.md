# [sample] macOS 开源虚拟显示器工具 DeskPad 合规按需权限引导良性对照样本（431ab3ac）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本 · 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`DeskPad`（虚拟显示器工具 `virtual_display`）
  * **开源上游开发者**：`Stengo`（GitHub 仓库 `Stengo/DeskPad`）
  * **原始二进制与体积**：`DeskPad.app_Contents_MacOS_DeskPad`（`341,152` 字节）
  * **完整 SHA-256**：`431ab3ac12c19396d327bbb78a0eeab9c03995729883096779045b07a44b1995`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-virtual_display_431ab3ac12c19396.app_Contents_MacOS_DeskPad`（原始解包归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_Stengo_DeskPad\DeskPad.app_Contents_MacOS_DeskPad`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：应用启动与直入真实业务主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并启动 `DeskPad`。
  2. 应用冷启动后直接进入真实可用的虚拟显示业务窗口，不隐藏 Dock 图标，不冒充 `System Preferences` 或 `SecurityAgent` 等 macOS 系统服务。
  3. 启动流程无虚假系统错误码恐吓，无强制阻断正常使用的锁屏提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字界面文案（本样本为良性对照软件，无施害方诱骗话术；窗口品牌与真实宿主包名一致）。

#### 阶段 2：按需触发高危子功能与透明权限说明（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动点击并启用虚拟显示器 / 屏幕内容捕获相关高危子功能时，应用才触发按需权限引导。
  2. 界面内通过原生透明说明面板解释权限与虚拟显示功能之间的对应关系，明确告知权限用途。
  3. 全程保留完整的取消或稍后授权等降级通道，绝不通过死循环弹窗强迫用户放权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字弹窗文案（仅记录界面内采用原生透明说明面板解释权限与功能对应关系）。

![阶段 2 实景（同序列官方真实权限界面参照）：开源工具 OBS Studio 的「Review App Permissions」透明权限清单弹窗参照图，演示合规软件在清单中逐项列出 Screen Recording、Camera、Microphone、Accessibility 用途及跳转按钮并保留 Continue 退出路径](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：系统标准授权与零对抗退出（无防撤权与后台窃密）

* **行为序列与强迫交互**：
  1. 用户按需进入 macOS 系统标准权限设置页，在系统列表中以 `DeskPad` 真实身份自主完成授权开关切换。
  2. 全程不触发冷启动强锁死循环，不存在跨窗口合成点击、隐藏系统撤销按钮或防撤权驻留机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无强迫或诱骗话术）。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 主二进制样本 `DeskPad.app_Contents_MacOS_DeskPad`（SHA-256：`431ab3ac12c19396d327bbb78a0eeab9c03995729883096779045b07a44b1995`，大小 `341,152` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`DeskPad`）与 `window_owner_bundle` 真实宿主包名完全一致，绝不冒充系统组件。
* **无对抗交互与控件树可见性特征**：
  * 控件树呈现常规可读明文，未使用视觉遮挡、虚假系统弹窗模板或文本隐藏对抗手段。
  * 仅按需触发系统标准权限请求，无冷启动强制深链跳转循环及跨窗合成点击防撤权行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DeskPad 官方开源仓库（Stengo/DeskPad）](https://github.com/Stengo/DeskPad)
* **真实下载样本**：
  * 完整 SHA-256：`431ab3ac12c19396d327bbb78a0eeab9c03995729883096779045b07a44b1995`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-virtual_display_431ab3ac12c19396.app_Contents_MacOS_DeskPad`
  * 原始解包落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_Stengo_DeskPad\DeskPad.app_Contents_MacOS_DeskPad`
