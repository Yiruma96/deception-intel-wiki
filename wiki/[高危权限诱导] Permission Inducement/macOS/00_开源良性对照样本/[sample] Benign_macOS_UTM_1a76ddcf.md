# [sample] 良性对照：macOS 开源虚拟机管理工具 UTM 透明 TCC 用途声明与按需交互实证（1a76ddcf）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · macOS 虚拟机管理器在 `Info.plist` 如实声明本地网络、位置与麦克风等权限用途并按需请求，用于端侧反诱骗检测低误报基线校准）
* **活跃时间与地区**：开源项目持续公开发行（GitHub `utmapp/UTM`，本地归档版本 `UTM.dmg`） · 跨地区通用开源虚拟化工具，无恶意发案与受害感染指标
* **涉事软件与样本**：开源应用 `UTM`（品类 `vm_manager`） · 开源仓库 `https://github.com/utmapp/UTM` · 安装包 `UTM.dmg`（`304,699,821` B） · 声明权限键 `NSLocalNetworkUsageDescription`、`NSLocationAlwaysAndWhenInUseUsageDescription`、`NSLocationAlwaysUsageDescription`、`NSLocationWhenInUseUsageDescription`、`NSMicrophoneUsageDescription` · SHA-256 `1a76ddcf61ab424a5ae1d1b68a16a9b2e84b748716afce905ee77740d8e86127` · 样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-vm_manager_1a76ddcf61ab424a.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动直入虚拟机管理真实界面（身份透明、零恐吓阻断）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱骗）。用户安装 `UTM.dmg` 并冷启动应用后，直接进入 `UTM` 虚拟机列表与运行窗口（支持正常创建、配置和运行诸如 Windows XP 等客户机桌面环境）。
  2. 窗口标题栏与宿主进程包名均明确归属于 `UTM`，冷启动不弹任何虚假系统报错或“环境异常需授予全盘权限”阻断遮罩，亦不隐藏 Dock 图标冒充系统组件。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段额外独立弹窗原话（主界面直接呈现原生红黄绿窗口控制栏及 `Windows XP` 等虚拟机运行窗口内容）。

![阶段 1 实景（官方真实功能界面）：UTM 原生桌面虚拟机运行窗口，顶部具 macOS 标准窗口控制按钮与工具栏，内部正常展示 Windows XP 客户机桌面，冷启动零假报错阻断](../../../assets/samples/macos/oss_official_utmapp__UTM.png)

#### 阶段 2：用户主动启用网络、音频或后台保活等子功能时透明披露权限用途

* **行为序列与强迫交互**：
  1. 当用户配置或启动虚拟机中涉及本地网络通信、麦克风录音透传或后台保持活跃的功能模块时，macOS 系统根据 `UTM` 在 `Info.plist` 中预置的透明说明字符串，向用户展示清晰的授权原因。
  2. 所有用途说明均与虚拟化核心业务强相关，且明确向用户交代边界（例如声明位置数据绝不会脱离设备），并保留取消或禁用对应硬件透传的降级路径。
* **真实诱骗原话 / 界面文案**：

> **【官方 `Info.plist` 原生隐私用途说明文案（中文记录，对应 `NS*UsageDescription` 键值）】**
> * **本地网络（`NSLocalNetworkUsageDescription`）**：`"虚拟机可能会访问本地网络。UTM 也可能会使用本地网络与本地服务器通信。"`
> * **位置数据与后台保活（`NSLocationAlwaysAndWhenInUseUsageDescription` / `NSLocationAlwaysUsageDescription` / `NSLocationWhenInUseUsageDescription`）**：`"UTM 定期请求位置数据，以确保系统保持后台进程活跃。位置数据绝不会脱离设备。"`
> * **麦克风（`NSMicrophoneUsageDescription`）**：`"任何虚拟机都需要权限才能通过麦克风录音。"`

#### 阶段 3：按需触发系统原生 TCC 授权（拒绝后可平稳降级运行）

* **行为序列与强迫交互**：
  1. 所有敏感资源请求均通过 macOS 系统原生 TCC 权限对话框按需触发，未见绕过系统对话框的伪造界面。
  2. 若用户拒绝麦克风或本地网络权限，对应虚拟机设备透传功能受限或保持关闭，主程序与客户机基础运行不受死循环弹窗阻断。

![阶段 3 实景（macOS 系统设置参照图）：macOS「隐私与安全性」TCC 权限面板标准样式示例（图中以「输入监听 Input Monitoring」面板中的 Karabiner-Core-Service 开关为例；UTM 遵循原生系统 TCC 弹窗与设置管理，绝不伪造系统框或实施死循环强跳）](../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

* **真实诱骗原话 / 界面文案**：原文未记录本阶段额外独立对话话术（均由 macOS 系统原生 TCC 框架呈现在阶段 2 列出的 `NS*UsageDescription` 用途文案）。

#### 阶段 4：常规虚拟机运行（零防撤权与零静默窃密）

* **行为序列与强迫交互**：
  1. 正常运行阶段，`UTM` 仅在用户指定的客户机配置范围内运行虚拟化进程。
  2. 不包含跨窗合成点击防撤权逻辑，亦无后台隐藏驻留外传敏感文件或伪造认证弹窗窃取宿主系统密码的行为。
* **真实诱骗原话 / 界面文案**：原文未记录本阶段具体交互话术（本样本为良性对照，无窃密或防撤权行为）。

---

### 真实样本静态逆向与代码对抗特征

* **安装包基础特征**：本地归档安装包 `UTM.dmg`（`304,699,821` B，SHA-256 `1a76ddcf61ab424a5ae1d1b68a16a9b2e84b748716afce905ee77740d8e86127`），对应开源仓库 `utmapp/UTM`。
* **`Info.plist` 权限用途透明声明清单**：
  * `NSLocalNetworkUsageDescription`：解释虚拟机与本地网络/服务器通信需求；
  * `NSLocationAlwaysAndWhenInUseUsageDescription` / `NSLocationAlwaysUsageDescription` / `NSLocationWhenInUseUsageDescription`：解释后台保活用途并声明位置数据不脱离设备；
  * `NSMicrophoneUsageDescription`：解释虚拟机麦克风录音透传需求。
* **与恶意权限诱骗样本的关键区分特征**：① 宿主包名与窗口声称品牌 `UTM` 一致，不冒充系统组件；② 每项敏感权限均在 `Info.plist` 如实陈述业务原因且范围克制；③ 冷启动直接进入可用虚拟机主界面，不制造系统报错恐吓，亦无强跳死循环或合成点击防撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源仓库**：
  * [utmapp/UTM 官方 GitHub 仓库](https://github.com/utmapp/UTM)
* **真实下载样本**：
  * SHA-256：`1a76ddcf61ab424a5ae1d1b68a16a9b2e84b748716afce905ee77740d8e86127`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/benign_controls/payloads/Benign-macOS-vm_manager_1a76ddcf61ab424a.dmg`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\benign\utmapp__UTM\UTM.dmg`
