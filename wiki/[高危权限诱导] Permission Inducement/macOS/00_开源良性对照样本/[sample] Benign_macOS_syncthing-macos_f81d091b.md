# [sample] 良性对照：macOS 开源文件同步工具 syncthing-macos 身份一致与按需权限引导实证（f81d091b）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 去中心化文件同步客户端保持真实应用标识并按需透明引导目录与系统权限，用于端侧反诱骗检测低误报基线校准）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `syncthing/syncthing-macos`，本地归档版本 `Syncthing-2.1.6-1.dmg`） · 跨地区通用开源桌面工具，无恶意发案与受害感染指标
* **涉事软件与样本**：开源应用 `syncthing-macos` / `Syncthing`（品类 `file_sync_client` · 版本 `2.1.6-1`） · 开源仓库 `https://github.com/syncthing/syncthing-macos` · 安装包 `Syncthing-2.1.6-1.dmg`（`28,069,114` B） · 本地 Web 管理 URI `http://127.0.0.1:8384` · SHA-256 `f81d091bb19c42b3bb7a2fda9e80f1794cdb27fadb18b094b0c99b53ef571e2d` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-file_sync_client_f81d091bb19c42b3.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与真实身份呈现（标识透明一致、零系统伪装）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱骗）。用户安装 `Syncthing-2.1.6-1.dmg` 后冷启动应用，直接呈现菜单栏托盘菜单（`Online`、`Open`、`Folders`、`Pause All Devices / Rescan All`、`Preferences...`、`About`、`Quit Syncthing`）与 `Syncthing Preferences` 配置窗口。
  2. 偏好设置窗口明确标注 `Syncthing Preferences` 标题、`General` / `Advanced` 标签、本地管理 `URI`（`http://127.0.0.1:8384`）、`API key`、`Start at login` 选项与 `Test` 按钮；应用品牌、宿主包名与文件同步功能完全一致，绝不隐藏 Dock 或图标冒充系统服务，冷启动亦无虚假系统故障报错。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立恐吓或诱骗弹窗文案（本样本为良性对照，冷启动不含故障恐吓或假系统提示）。

![阶段 1 实景（官方真实界面）：macOS 桌面打开「Syncthing Preferences」窗口与顶部状态栏菜单，General 标签清晰显示 URI「http://127.0.0.1:8384」、API key 输入框、Start at login 复选框及 Test 按钮，右上角菜单列出 Open、Folders、Preferences 等同步管理入口](../../../assets/samples/macos/oss_official_syncthing__syncthing-macos.png)

#### 阶段 2：用户主动触发同步目录配置与透明权限说明

* **行为序列与强迫交互**：
  1. 仅当用户主动添加受保护目录或触发需要特定系统授权的子功能时，`syncthing-macos` 才弹出与文件同步业务强一致的透明权限说明，解释权限与同步目录访问之间的对应关系。
  2. 权限引导流程保留取消与稍后设置的退出退路，允许用户自行选择同步目录或暂缓授权，绝不以模态锁死或倒计时施压。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立对话逐字原话（仅核验界面采用原生透明说明面板解释权限与功能对应关系，窗口品牌与宿主包名一致）。

#### 阶段 3：按需触发系统原生权限授权（无冷启动强锁死循环）

* **行为序列与强迫交互**：
  1. 仅在用户主动触发相关能力时按需唤起 macOS 标准权限请求，由用户在「系统设置 → 隐私与安全性」对应面板中自行开启开关。
  2. 若用户拒绝授权并返回应用，程序保持常规运行状态，绝不冷启动强锁死循环或重复强拉系统设置页。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段独立对话话术（遵循 macOS 原生系统隐私面板交互，无恶意诱导文本）。

![阶段 3 实景（macOS「隐私与安全性 → 输入监听 Input Monitoring」面板参照图）：展示 macOS 系统设置「Input Monitoring」标准权限面板（画面以 Karabiner-Core-Service 开关为例），说明正规应用均在系统列表中以真实可查身份由用户自主控制权限开关](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 4：常规文件同步运行（零防撤权与零静默窃密）

* **行为序列与强迫交互**：
  1. 应用仅针对用户显式配置并确认的本地文件夹与对等设备执行点对点加密文件同步，并可通过本地地址 `http://127.0.0.1:8384` 查看与管理同步状态。
  2. 应用内部不包含跨窗合成点击防撤权逻辑，亦无未授权扫盘窃密或伪造系统弹窗窃取凭据的行为。
* **真实诱骗原话 / 界面文案**：原旧档案未记录本阶段具体交互话术（本样本为良性对照，无窃密或防撤权行为）。

---

### 真实样本静态逆向与代码对抗特征

* **安装包归档信息（已逐字节核验）**：本地落盘安装包 `Syncthing-2.1.6-1.dmg`（`28,069,114` B，SHA-256 `f81d091bb19c42b3bb7a2fda9e80f1794cdb27fadb18b094b0c99b53ef571e2d`），对应开源仓库 `syncthing/syncthing-macos`。
* **与恶意权限诱骗样本的关键区分特征**：① 宿主包名、托盘菜单与偏好设置窗口声称品牌 `syncthing-macos`（`Syncthing`）100% 一致，绝不冒充 `System Preferences` / `SecurityAgent`；② 冷启动直入可用偏好设置与托盘管理界面，零故障错误码恐吓；③ 100% 保留取消/跳过降级通道，零死循环重弹、零跨窗合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [syncthing/syncthing-macos 官方 GitHub 仓库](https://github.com/syncthing/syncthing-macos)
  * 本地同步管理界面默认地址（界面截图实证）：[http://127.0.0.1:8384](http://127.0.0.1:8384)
* **真实下载样本**：
  * SHA-256：`f81d091bb19c42b3bb7a2fda9e80f1794cdb27fadb18b094b0c99b53ef571e2d`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-file_sync_client_f81d091bb19c42b3.dmg`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\syncthing__syncthing-macos\Syncthing-2.1.6-1.dmg`
