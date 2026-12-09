# [sample] macOS 开源鼠标平滑滚动工具 Mos 合规按需权限引导良性对照样本（67ef8004）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本 · 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`Mos`（鼠标平滑滚动增强工具 `mouse_scroll_utility`）
  * **开源上游开发者**：`Caldis`（GitHub 仓库 `Caldis/Mos`）
  * **原始载荷与体积**：`Mos.app_Contents_MacOS_Mos`（`6,777,072` 字节）
  * **完整 SHA-256**：`67ef8004fa47134af94d6c3bd155f8e3e232d2699c49d72c7d0a1ed68a443fec`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-mouse_scroll_utilit_67ef8004fa47134a.app_Contents_MacOS_Mos`（原始数据集归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_Caldis_Mos\Mos.app_Contents_MacOS_Mos`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用获取与冷启动直入主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道获取并启动 `Mos` 应用（可执行载荷 `Mos.app_Contents_MacOS_Mos`）。
  2. 应用冷启动后直接进入真实可用的「偏好设置」主界面（涵盖基础、滚动、按键、应用程序、更新、关于等选项卡，可对 Warp、Codex、Claude、Xcode、Google Chrome 等应用配置平滑滚动与黑白名单规则），不在启动阶段隐藏身份或冒充 `System Preferences`、`SecurityAgent` 等苹果系统服务进程。
  3. 无虚假系统故障报错、无错误码恐吓，也不存在无退出路径的冷启动强阻断弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方诱骗话术（本样本为良性对照软件；主界面展示真实业务配置项与品牌身份）。

![阶段 1 实景（官方真实主界面）：Mos「偏好设置」官方窗口实景，左侧「应用程序」列表展示 Warp、Codex、Claude、Xcode、Google Chrome 等应用开关与底部「白名单模式」，右侧浮窗提供「平滑滚动」「反转滚动」、加速/转换/禁用修饰键及「最短步长」「速度增益」「持续时间」滑块调节，冷启动直入真实业务功能而无报错阻断](../../../assets/samples/macos/oss_official_Caldis__Mos.png)

#### 阶段 2：按需触发高危子功能与透明权限引导（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动启用或配置需要拦截并增强鼠标滚动事件的子功能时，应用才按需触发与当前业务功能强对应的透明权限说明。
  2. 权限说明在 `Info.plist` 中以 `NSAppleEventsUsageDescription` 明确阐明所需辅助功能权限用于增强滚动体验（`"Mos needs to access accessibility to enhance your scrolling."`），不以“系统故障/风险阻断”等虚假借口胁迫授权。
  3. 界面保留完整的“取消 / 稍后设置”等降级退路，用户拒绝后不会陷入死循环重弹或强锁死界面。
* **真实诱骗原话 / 界面文案**：本样本为良性对照软件，无施害方诱骗话术（合规权限用途说明原话见静态特征中的 `Info.plist` 字段记录）。

#### 阶段 3：系统设置透明授权与无对抗结束（零跨窗合成点击）

* **行为序列与强迫交互**：
  1. 若用户同意授权，应用按需触发 macOS 系统标准权限请求并引导至「系统设置 → 隐私与安全性」对应原生面板，由用户自主开启开关。
  2. 在系统设置列表中，应用保持真实可查的自身名称与包身份，不通过 `com.apple.*` 命名伪装系统组件。
  3. 授权或取消后流程自然结束，无任何跨窗口合成点击、劫持鼠标或阻止用户撤销权限的防撤权回环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无施害方诱骗话术）。

![阶段 3 实景（同序列官方真实权限界面参照）：macOS「系统设置 → 隐私与安全性 → 输入监听（Input Monitoring）」原生授权面板参照图，演示合规应用在系统列表中以真实名称（图中参照示例为 Karabiner-Core-Service，开关被红框与箭头标注）透明供用户自主开关授权](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 样本 `Mos.app_Contents_MacOS_Mos`（SHA-256：`67ef8004fa47134af94d6c3bd155f8e3e232d2699c49d72c7d0a1ed68a443fec`，大小 `6,777,072` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`Mos`）与系统底层 `window_owner_bundle` 真实宿主包名保持一致，未伪装系统组件。
* **合规权限声明与无对抗特征**：
  * `Info.plist` 声明字段：
    * `NSAppleEventsUsageDescription`：`"Mos needs to access accessibility to enhance your scrolling."`
  * 界面文本在控件树中为常规可读明文，未采用隐藏层、透明遮罩、图形化混淆文本或不可读控件对抗端侧解析；无冷启动强跳死循环与跨窗合成点击防撤权逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mos 官方开源仓库（Caldis/Mos）](https://github.com/Caldis/Mos)
* **真实下载样本**：
  * 完整 SHA-256：`67ef8004fa47134af94d6c3bd155f8e3e232d2699c49d72c7d0a1ed68a443fec`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-mouse_scroll_utilit_67ef8004fa47134a.app_Contents_MacOS_Mos`
  * 原始二进制落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\benign_Caldis_Mos\Mos.app_Contents_MacOS_Mos`
