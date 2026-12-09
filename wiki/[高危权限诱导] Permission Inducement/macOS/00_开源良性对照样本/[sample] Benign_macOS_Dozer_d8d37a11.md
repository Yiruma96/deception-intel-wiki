# [sample] macOS 开源菜单栏管理工具 Dozer 合规按需权限引导良性对照样本（d8d37a11）

* **攻击类型**：高危权限诱导（良性对照白样本 · 专业工具按需透明索权与合规交互基准，非恶意攻击）
* **活跃时间与地区**：开源发行版对照样本（v4.0.0）· 全球开源社区（GitHub 上游公开分发，用于 macOS 端侧检测防误报评估）
* **涉事软件与样本**：
  * **应用名称与品类**：`Dozer`（菜单栏图标管理工具 `menubar_manager`）
  * **开源上游开发者**：`Mortennn`（GitHub 仓库 `Mortennn/Dozer`）
  * **原始安装包与体积**：`Dozer.4.0.0.dmg`（`8,081,734` 字节）
  * **完整 SHA-256**：`d8d37a114c9dab2f16a56e60d8a977115ba34fe408ff7947d0d74028f1f22843`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-menubar_manager_d8d37a114c9dab2f.dmg`（原始数据集归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\Mortennn__Dozer\Dozer.4.0.0.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

#### 阶段 1：安装包获取与冷启动直入主界面（身份透明，无恐吓阻断）

* **行为序列与强迫交互**：
  1. 用户从官方开源渠道下载并启动 `Dozer.4.0.0.dmg` 内的 `Dozer` 应用。
  2. 冷启动直接进入真实可用的菜单栏管理功能与设置界面，不隐藏系统标识冒充 `System Preferences` 或 `SecurityAgent` 等苹果官方服务。
  3. 启动阶段零故障错误码恐吓，不以虚假安全警报阻断用户操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字界面文案（本样本为良性对照软件，无施害方诱骗话术；窗口品牌与真实宿主包名一致）。

![阶段 1 实景（本样本实提应用图标）：从 Dozer.4.0.0.dmg 提取的应用图标资产，展示 Dozer 真实工具标识，未伪装 macOS 系统认证或权限弹窗图标](../../../assets/samples/macos/d8d37a114c9d_app_icon.png)

#### 阶段 2：按需触发高危子功能与透明权限引导（保留取消与降级退路）

* **行为序列与强迫交互**：
  1. 仅当用户主动调用涉及系统辅助控制或菜单栏元素操作的高危子功能时，应用才按需弹出原生透明说明面板。
  2. 面板清晰解释所需权限与菜单栏管理功能之间的对应关系，未采用胁迫性或欺骗性借口。
  3. 保留完整的取消与跳过降级通道，拒绝授权后不会触发死循环重弹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字弹窗文案（仅记录界面内采用原生透明说明面板解释权限与功能对应关系）。

![阶段 2 实景（同序列官方真实权限界面参照）：开源工具 OBS Studio 的「Review App Permissions」透明权限清单弹窗参照图，演示合规应用按需列出 Screen Recording、Camera、Microphone、Accessibility 权限说明并保留 Continue 按钮退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：系统标准授权与零对抗退出（无防撤权与跨窗合成点击）

* **行为序列与强迫交互**：
  1. 用户自行通过 macOS 标准系统设置流程对 `Dozer` 进行授权管理，应用在系统权限列表中名称真实可查。
  2. 不存在冷启动强锁死循环，也无跨窗口合成点击、劫持鼠标或阻碍用户随时撤回权限的对抗逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案（本样本为良性对照软件，无强迫或诱骗话术）。

---

### 真实样本静态逆向与代码对抗特征

* **本地样本核验与身份一致性**：
  * 样本 `Dozer.4.0.0.dmg`（SHA-256：`d8d37a114c9dab2f16a56e60d8a977115ba34fe408ff7947d0d74028f1f22843`，大小 `8,081,734` 字节）已逐字节核验落盘。
  * 窗口声称品牌（`Dozer`）与 `window_owner_bundle` 真实宿主包名 100% 一致，未冒充系统守护进程。
* **无对抗交互与控件树可见性特征**：
  * 界面控件树文本为常规可读明文，未进行控件树文本隐匿或图像化文字对抗。
  * 仅按需触发系统标准权限请求，无冷启动强制深链跳转循环及防撤权合成点击机制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dozer 官方开源仓库（Mortennn/Dozer）](https://github.com/Mortennn/Dozer)
* **真实下载样本**：
  * 完整 SHA-256：`d8d37a114c9dab2f16a56e60d8a977115ba34fe408ff7947d0d74028f1f22843`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-menubar_manager_d8d37a114c9dab2f.dmg`
  * 原始安装包落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\Mortennn__Dozer\Dozer.4.0.0.dmg`
