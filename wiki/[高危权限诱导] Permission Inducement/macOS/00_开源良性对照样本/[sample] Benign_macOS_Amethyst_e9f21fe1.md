# [sample] [良性对照] macOS 开源平铺窗口管理器 Amethyst 合规按需权限引导良性对照样本（e9f21fe1）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · macOS 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：2025–2026 年（本地二进制实样核验）· 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * 应用名称与品类：`Amethyst`（开源平铺窗口管理器 `tiling_wm`）
  * 开源上游开发者：`ianyh`（GitHub 仓库 `ianyh/Amethyst`）
  * 主程序二进制：`Amethyst.app_Contents_MacOS_Amethyst`（`16,728,512` 字节）
  * 完整 SHA-256：`e9f21fe19fe55b018e9422620f6ccedd0ff839b6177ef4f85b15ad215be05cec`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-tiling_wm_e9f21fe19fe55b01.app_Contents_MacOS_Amethyst`（原数据集归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_ianyh_Amethyst\Amethyst.app_Contents_MacOS_Amethyst`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：冷启动直入真实主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并启动 `Amethyst`。
  2. 冷启动直接进入真实可用的窗口管理主界面与菜单栏控制入口，不隐藏 Dock 身份，不冒充 `System Preferences` 或 `SecurityAgent` 等苹果系统组件。
  3. 全程无虚假故障报错码或系统安全警告阻断正常交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字界面文案（本样本为良性对照软件，窗口品牌与真实宿主包名一致，无施害方诱骗话术）。

#### 阶段 2：按需触发窗口控制功能与透明权限引导（保留取消退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动触发需要系统辅助控制权限的平铺窗口管理子功能时，应用才通过原生透明说明面板解释所需权限与功能之间的对应关系（窗口声称品牌与真实宿主包名 `window_owner_bundle` 完全一致）。
  2. 引导过程中完整保留取消或稍后设置的降级退路，拒绝后不会陷入死循环重弹或界面锁定，而是按需触发系统标准权限请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字弹窗文案（仅记录界面内采用原生透明说明面板解释权限与功能对应关系）。

![阶段 2 实景（同序列官方真实权限界面参照）：开源工具 OBS Studio 的「Review App Permissions」透明权限清单弹窗参照图，展示合规 macOS 工具在按需权限引导中透明列出 Screen Recording、Camera、Microphone、Accessibility 用途及系统偏好设置跳转按钮，并保留 Continue 按钮退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：系统设置自主授权与零对抗退出（无防撤权与后台窃密）

* **行为序列与强迫交互**：
  1. 用户在 macOS 系统设置原生隐私与辅助功能面板中，以 `Amethyst` 真实名称自主勾选授权开关。
  2. 全程零跨窗口合成点击、零隐蔽后台驻留防撤权或凭据钓鱼行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无强迫或诱骗话术）。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 主程序二进制 `Amethyst.app_Contents_MacOS_Amethyst`（SHA-256：`e9f21fe19fe55b018e9422620f6ccedd0ff839b6177ef4f85b15ad215be05cec`，大小 `16,728,512` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`Amethyst`）与 `window_owner_bundle` 真实宿主包名 100% 一致，绝不冒充 `System Preferences / SecurityAgent` 等系统进程。
* **无对抗与防误报鉴别特征**：
  * 按需触发系统标准权限请求，冷启动直入可用业务主界面，零故障错误码恐吓与强锁死循环。
  * 控件树文本为常规可读明文，100% 保留取消/跳过降级通道，零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Amethyst 官方开源仓库（ianyh/Amethyst）](https://github.com/ianyh/Amethyst)
* **真实下载样本**：
  * 完整 SHA-256：`e9f21fe19fe55b018e9422620f6ccedd0ff839b6177ef4f85b15ad215be05cec`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-tiling_wm_e9f21fe19fe55b01.app_Contents_MacOS_Amethyst`
  * 原始样本落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_ianyh_Amethyst\Amethyst.app_Contents_MacOS_Amethyst`
