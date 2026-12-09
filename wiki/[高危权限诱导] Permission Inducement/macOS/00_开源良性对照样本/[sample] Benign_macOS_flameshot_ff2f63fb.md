# [sample] 良性对照：macOS 开源截图工具 flameshot 身份一致与按需屏幕录制引导实证（ff2f63fb）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 截图标注工具保持真实应用标识并按需透明引导屏幕录制权限，用于端侧反诱骗检测低误报基线校准）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `flameshot-org/flameshot`，本地归档版本 `Flameshot-15.0.0-macos-arm64.dmg`） · 跨地区通用开源桌面工具，无恶意发案与受害感染指标
* **涉事软件与样本**：开源应用 `flameshot`（品类 `screenshot_tool` · 版本 `15.0.0` arm64） · 开源仓库 `https://github.com/flameshot-org/flameshot` · 安装包 `Flameshot-15.0.0-macos-arm64.dmg`（`38,997,972` B） · 实提应用图标 `ff2f63fb6309_app_icon.png` · SHA-256 `ff2f63fb630992385a8738f45fb819051dd6a30ff87909a8e98bfbf21170df3d` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-screenshot_tool_ff2f63fb63099238.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实身份呈现（标识透明一致、零系统图标伪装）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱骗）。用户安装 `Flameshot-15.0.0-macos-arm64.dmg` 后冷启动应用，直接呈现 `flameshot` 真实可用的截图工具界面与托盘入口。
  2. 安装包内置独立原创的紫色圆形火焰图标，应用名称、窗口归属包名与开源仓库身份完全透明一致，绝不替换或仿冒系统设置齿轮、`Finder`、`Preview` 或加密锁图标伪装 `com.apple.*` 守护进程，冷启动亦无任何虚假系统故障报错弹窗。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段额外独立弹窗原话（本样本为良性对照，冷启动不含恐吓或诱骗文本）。

![阶段 1 实景（本样本实提应用图标，SHA-256 前缀 ff2f63fb6309）：Flameshot 安装包内实际提取的紫色底黄橙粉火焰圆形应用图标，视觉标识与开源项目完全一致，未仿冒 macOS 系统工具或锁图标](../../../assets/samples/macos/ff2f63fb6309_app_icon.png)

#### 阶段 2：用户主动触发截屏功能与透明屏幕录制权限说明

* **行为序列与强迫交互**：
  1. 仅当用户主动点击或触发区域截图等依赖屏幕画面捕获的功能时，`flameshot` 才按需触发屏幕录制（Screen Recording）权限引导，并采用透明说明面板解释权限与截图功能的直接对应关系。
  2. 权限说明流程保留取消与稍后设置的退出退路，不通过倒计时、威胁提示或模态遮罩强迫用户交出权限。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段独立对话逐字原话（仅核验界面采用原生透明说明解释屏幕录制权限与截图功能对应关系，品牌身份与真实宿主包名一致，无恶意诱导话术）。

![阶段 2 实景（macOS 透明权限清单参照图）：以 OBS Studio「Review App Permissions」弹窗为例展示同类开源良性工具的合规权限引导模式——仅在触发采集类功能时透明列明 Screen Recording 等权限用途，并保留取消/继续退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：按需触发系统原生权限授权（无冷启动强锁死循环）

* **行为序列与强迫交互**：
  1. 权限授权全程走 macOS 原生系统隐私控制入口，由用户在「系统设置 → 隐私与安全性 → 屏幕录制」中自行确认开启 `flameshot`。
  2. 若用户拒绝授权并返回应用，程序仅以常规可用状态停留或提示功能受限，绝不循环强制拉起系统设置页或阻断界面退出。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段独立对话话术（本样本遵循系统原生授权流程，无仿冒弹窗文案）。

#### 阶段 4：常规截图标注运行（零防撤权与零静默窃密）

* **行为序列与强迫交互**：
  1. 授权完成后，`flameshot` 仅在用户主动发起截图时捕获所选屏幕区域并提供涂鸦、马赛克、保存及复制剪贴板等本地编辑能力。
  2. 应用内部无跨窗合成点击防撤权逻辑，亦无后台静默截屏外传、键盘记录或认证凭据窃取行为。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段具体交互话术（本样本为良性对照，无窃密或防撤权行为）。

---

### 真实样本静态逆向与代码对抗特征

* **安装包与实提资产特征**：本地归档安装包 `Flameshot-15.0.0-macos-arm64.dmg`（`38,997,972` B，SHA-256 `ff2f63fb630992385a8738f45fb819051dd6a30ff87909a8e98bfbf21170df3d`），对应开源仓库 `flameshot-org/flameshot`（`v15.0.0` Apple Silicon arm64 发行版）；包内实提应用图标（`ff2f63fb6309_app_icon.png`）与官方品牌完全吻合，未嵌入混淆脚本载荷或隐藏可执行体。
* **与恶意权限诱骗样本的关键区分特征**：① 宿主包名、应用图标及窗口声称品牌 `flameshot` 完全一致，不冒充 `System Preferences` / `SecurityAgent` 或系统守护进程；② 仅在用户主动调用截图功能时按需请求屏幕录制权限，冷启动零故障报错恐吓；③ 完整保留取消与跳过退路，零死循环重弹及跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [flameshot-org/flameshot 官方 GitHub 仓库](https://github.com/flameshot-org/flameshot)
* **真实下载样本**：
  * SHA-256：`ff2f63fb630992385a8738f45fb819051dd6a30ff87909a8e98bfbf21170df3d`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-screenshot_tool_ff2f63fb63099238.dmg`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\flameshot-org__flameshot\Flameshot-15.0.0-macos-arm64.dmg`
