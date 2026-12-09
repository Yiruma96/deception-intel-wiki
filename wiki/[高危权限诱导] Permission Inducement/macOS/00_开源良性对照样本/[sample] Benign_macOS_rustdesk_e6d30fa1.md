# [sample] 良性对照：macOS 开源远程桌面工具 rustdesk 身份一致与透明权限用途声明实证（e6d30fa1）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 远程桌面客户端保持真实应用标识并在配置中透明声明相机、相册与麦克风权限用途，按需触发系统权限引导，用于端侧反诱骗检测低误报基线校准）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `rustdesk/rustdesk`，本地归档版本 `rustdesk-1.5.3-aarch64.dmg`） · 跨地区通用开源桌面工具，无恶意发案与受害感染指标
* **涉事软件与样本**：开源应用 `rustdesk` / `RustDesk`（品类 `remote_desktop` · 版本 `1.5.3` aarch64） · 开源仓库 `https://github.com/rustdesk/rustdesk` · 安装包 `rustdesk-1.5.3-aarch64.dmg`（`31,464,911` B） · SHA-256 `e6d30fa1633d772c48935907c208ca4e555a856fb2038af3aaa87a327c29360b` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-remote_desktop_e6d30fa1633d772c.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实身份呈现（标识透明一致、零系统伪装）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱骗）。用户安装 `rustdesk-1.5.3-aarch64.dmg` 后冷启动应用，直接进入 `RustDesk` 真实可用的远程桌面连接与会话管理主界面。
  2. 窗口标题、红黄绿原生标题栏、会话标签与宿主包名均明确标识为 `RustDesk`，与实际远程桌面控制业务完全一致，绝不隐藏 Dock 冒充系统服务，冷启动亦无虚假系统故障报错或无退路强跳权限页。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立恐吓或诱骗弹窗文案（本样本为良性对照，冷启动不含故障报错或假系统提示）。

![阶段 1 实景（官方真实界面）：macOS 桌面运行 RustDesk 远程桌面窗口，原生标题栏明确显示「RustDesk」应用身份及远程会话标签页（1/2/3）与工具栏图标，右下角同时展示多端客户端真实交互形态](../../../assets/samples/macos/oss_official_rustdesk_macos_ui.png)

#### 阶段 2：按需触发高危子功能与透明权限用途声明

* **行为序列与强迫交互**：
  1. 仅当用户主动触发扫码连接、图片二维码识别、远程音频传输或屏幕采集等具体功能时，应用才按需发起对应系统权限请求。
  2. 在 `Info.plist` 用途描述字段与权限引导交互中，`rustdesk` 透明列明相机（扫描二维码）、照片图库（从图像获取二维码）及麦克风（远程桌面音频采集）的业务对应关系，并保留取消或稍后设置的退路。
* **真实诱骗原话 / 界面文案**：

> **【本地样本 `Info.plist` 实提权限用途声明字段文案（英语）】**
> * **`NSCameraUsageDescription`**：`"This app needs camera access to scan QR codes"`（直译：“此应用需要访问相机以扫描二维码”）
> * **`NSPhotoLibraryUsageDescription`**：`"This app needs photo library access to get QR codes from image"`（直译：“此应用需要访问照片图库以从图像中获取二维码”）
> * **`NSMicrophoneUsageDescription`**：`"Record the sound from microphone for the purpose of the remote desktop."`（直译：“为实现远程桌面功能从麦克风录制声音。”）

![阶段 2 实景（macOS 透明权限清单参照图）：以 OBS Studio「Review App Permissions」弹窗为例展示同类开源良性工具的合规权限引导模式——仅在需要相关能力时透明列明 Screen Recording 等权限用途及对应「Open ... Preferences」入口，并保留「Continue」非阻塞退路](../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 3：按需跳转系统原生权限控制（无冷启动强锁死循环）

* **行为序列与强迫交互**：
  1. 当用户确认需要启用某项能力时，按需触发 macOS 系统标准权限授权请求或引导进入系统隐私设置面板完成确认。
  2. 若用户拒绝或取消授权，应用仅保留基础可用界面或相应子功能受限提示，绝不通过死循环弹窗或跨窗遮罩强锁死用户操作。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立对话逐字原话（遵循系统标准授权交互，无仿冒弹窗文案）。

#### 阶段 4：常规远程桌面会话运行（零防撤权与零静默窃密）

* **行为序列与强迫交互**：
  1. 授权完成后，`rustdesk` 仅在用户主动发起和维持远程桌面会话时提供画面显示、输入转发或语音传输功能。
  2. 应用内部不包含跨窗合成点击防撤权逻辑，亦无后台静默盗控、绕过 TCC 授权或仿冒系统密码框窃密行为。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段具体交互话术（本样本为良性对照，无窃密或防撤权行为）。

---

### 真实样本静态逆向与代码对抗特征

* **安装包与 `Info.plist` 用途字段（已逐字节核验）**：
  * 本地落盘安装包：`rustdesk-1.5.3-aarch64.dmg`（`31,464,911` B，SHA-256 `e6d30fa1633d772c48935907c208ca4e555a856fb2038af3aaa87a327c29360b`），对应开源仓库 `rustdesk/rustdesk`。
  * 已核验静态权限用途描述键：`NSCameraUsageDescription`、`NSPhotoLibraryUsageDescription`、`NSMicrophoneUsageDescription`，均直白绑定二维码扫描与远程桌面语音功能，未夹带伪造系统组件或欺诈性运维警告话术。
* **与恶意权限诱骗样本的关键区分特征**：① 宿主包名与窗口声称品牌 `rustdesk` 100% 一致，绝不冒充 `System Preferences` / `SecurityAgent`；② 冷启动直入可用远程桌面主界面，零故障错误码恐吓；③ 100% 保留取消/跳过降级通道，零死循环重弹、零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [rustdesk/rustdesk 官方 GitHub 仓库](https://github.com/rustdesk/rustdesk)
* **真实下载样本**：
  * SHA-256：`e6d30fa1633d772c48935907c208ca4e555a856fb2038af3aaa87a327c29360b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-remote_desktop_e6d30fa1633d772c.dmg`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\rustdesk__rustdesk\rustdesk-1.5.3-aarch64.dmg`
