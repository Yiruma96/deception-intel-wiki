# [事件] PromptSpy、Panda Workshop（RATHat）与 Herodotus：AI 自适应点击与拟人输入木马

* **攻击类型**：高危权限诱导（无障碍服务滥用 · 大模型自适应 UI 操控 · 无线调试 ADB 越权 · 拟人输入绕过行为风控）
* **活跃时间与地区**：2025 年 10 月（Herodotus 在意大利、巴西活跃）至 2026 年 11 月（PromptSpy 2026 年 1–2 月首现于香港与阿根廷；BlackCat / Panda Workshop V5–V6 在 2026 年 4–9 月累计部署近 100 套独立 MaaS 实例，覆盖欧洲、拉美与东南亚；威胁猎人 2026 年 11 月归档同类 5 秒无障碍无线调试远控趋势）
* **涉事软件与样本**：
  * **PromptSpy（前身 VNCSpy）**：仿冒 Chase Bank 的 `MorganArg`（Dropper、内嵌载荷 `app-release.apk`、伴生应用 `Android/Phishing.Agent.M`），分发/钓鱼域 `mgardownload[.]com`、`m-mgarg[.]com`，C2 `54.67.2[.]84`。
  * **RATHat（BlackCat / 熊猫工坊 Panda Workshop V5–V6，早期 Fisher）**：加密交易机器人、`StripChat` 与仿冒 `Google Store` 下载页诱饵，代表域 `admin.chunhuating[.]best`、`admin.xiongmaocs[.]pics`、`admin.rathat[.]live`（近半数节点集中于新加坡 AS4907）。
  * **Herodotus（黑产代号 `K1R0` 发布 MaaS）**：伪装意大利 `Banca Sicura`、巴西 `Modulo Seguranca Stone` 及 `Chrome`（包名 `com.cd3.app`，SHA-256 `53ee40353e17d069b7b7783529edda968ad9ae25a0777f6a644b99551b412083`），采用 MQTT 协议与 `*.google-firebase[.]digital` 子域集群（已观测 7 个活跃子域）。
  * **核心滥用权限**：Android 无障碍服务（Accessibility Service）、未知来源应用安装、悬浮窗遮罩及无线调试（Wireless Debugging / UID 2000 ADB Shell）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短信钓鱼、恶意广告与仿冒应用商店引流

* **行为序列与强迫交互**：
  1. **PromptSpy**：借助独立站点与仿冒 Chase Bank 登录页（`MorganArg`）面向阿根廷用户投放，并由同证书伴生应用以“更新”名义引导下载。
  2. **RATHat（Panda Workshop）**：通过短信钓鱼（Smishing）与恶意广告扩散；V6 面板内置仿冒 `"Google Store"` 模板生成伪装下载页，并在后台按固定周期（如每小时）自动重编译、重打包与重签名 APK，经 AWS S3/CloudFront 或宝塔节点自动发布以绕过哈希查杀。
  3. **Herodotus**：依托与 Hook、Octo 共用的侧载分发节点，在意大利伪装银行安全应用 `"Banca Sicura"`，在巴西伪装支付机构安全组件 `"Modulo Seguranca Stone"` 诱导下载。
* **真实诱骗原话 / 界面文案**：

> **【PromptSpy 仿冒银行与更新引导】**
> * `"MorganArg"` / `"Iniciar sesión"`（登录）
>
> **【Herodotus 伪装银行与支付安全模块名称】**
> * `"Banca Sicura"`（意大利语：安全银行）
> * `"Modulo Seguranca Stone"`（葡萄牙语：Stone 安全模块）
>
> **【原文转述话术】**
> * PromptSpy 伴生应用与 Dropper 以西班牙语「更新」名义促使用户下载安装；Panda Workshop V6 通过仿冒 `"Google Store"` 模板自定义应用名称、评分与下载量诱导点击。

#### 阶段 2：侧载 Dropper 绕过受限设置并诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 三个家族均广泛采用“Dropper 释放主载荷”的两段式侧载架构，以规避 Android 13+ 对侧载应用开启无障碍服务的受限设置（Restricted Settings）拦截。
  2. 主载荷启动后直接跳转至系统“无障碍服务”设置页，持续引导受害者手动授权；获权后，PromptSpy 与 Herodotus 均会在前台拉起伪装加载遮罩以掩护后台自动提权。
* **真实诱骗原话 / 界面文案**：

> **【PromptSpy 前台加载遮罩】**
> * `"Loading, please wait"`（正在加载，请稍候）
>
> **【Herodotus 伪装网上银行核验遮罩（原文意大利语英译）】**
> * `"PLEASE WAIT — The online bank is verifying the information you requested. Please wait a few moments... Verifying your credentials..."`（请稍候，网上银行正在核验您请求的信息。请稍等片刻……正在验证您的凭据……）

#### 阶段 3：端内 AI 自适应操控、无线调试越权与防卸载驻留

* **行为序列与强迫交互**：
  1. **PromptSpy（大模型闭环锁定最近任务）**：在前台遮罩掩护下，通过无障碍服务抓取屏幕 UI 节点树并交由预置 Google Gemini 推理下一步手势（点击、长按、滑动等），跨不同厂商 ROM 将应用卡片锁定在“最近任务”列表；当用户试图卸载或关闭无障碍时，针对卸载/停止类按钮叠加透明覆盖层阻断触控，仅重启至安全模式方可移除。
  2. **RATHat / Panda Workshop（AI UI 适配 + 无线调试自配对）**：获得无障碍权限后自动导航进入系统设置开启“无线调试”，读取屏幕配对码完成本机 ADB 自配对（获得 UID 2000 Shell）；遇到陌生定制系统或语言导致静态定位失效时，端侧直接调用 Gemini Flash 模型解析实时 UI 树返回点击坐标。操作员在面板一键触发后，木马将独立原生 Go 后门与 FRP 反向隧道部署至 `/data/local/tmp` 并独立运行，即使卸载原 APK 在设备重启前仍持续存活。威胁猎人 2026 年专题亦指出，此类“5 秒无障碍开启无线调试”已成为手机银行远控盗刷的典型演进方向。
  3. **Herodotus（动态覆盖页下发）**：向 C2 上报已安装应用列表并拉取对应金融机构或加密钱包的钓鱼覆盖模板，伺机在目标应用启动时劫持凭据输入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增面向受害者的诱骗话术（沿用阶段 2 的伪装核验/加载遮罩掩护操作）。

![阶段 3 实景（报告原图）：PromptSpy 反编译代码中的 Gemini 自动化循环与 UI XML 解析入口](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-ae8ed90d2e_14fcb1d9.png)

#### 阶段 4：拟人化慢速击键、AI 短信估值与静默远控盗刷

* **行为序列与强迫交互**：
  1. **PromptSpy**：启用内置 AES 加密 VNC 模块，拦截锁屏 PIN/密码、录制解锁图案视频并实时远控设备操作。
  2. **Panda Workshop（双端 AI 协同与无感录屏）**：面板端调用 Gemini 自动解析已窃取短信中的银行流水与余额，将受害设备按高/中价值分级并配合 Telegram 推送高净值告警；远控阶段优先通过 UID 2000 下的原生测试工具链（`minicap` / `minitouch` 及 `screencap` 回退）绕过 Android `MediaProjection` 授权弹窗与状态栏录屏红点（仅受限于 Android 14+），配合黑屏遮罩与 HTML 注入页实施高价值账户盗刷。
  3. **Herodotus（拟人输入绕过行为风控）**：操作员在控制面板勾选 `"Delayed text"` 发起转账输入时，木马将文本拆分为单字符并注入 **300–3000 毫秒** 随机间隔逐字写入，模拟真人打字节奏以规避银行反欺诈系统的行为生物特征检测；同时保持对受害者不透明、对操作员半透明的遮罩（`opacityOverlay`），阻断受害者察觉异常转账或联系银行。
* **真实诱骗原话 / 界面文案**：沿用阶段 2 的伪装银行信息核验遮罩话术（原文未披露额外新文案）。

---

### 真实样本静态逆向与代码对抗特征

* **生成式 AI 赋能跨 ROM 自动化（ATS 范式回潮）**：PromptSpy 与 RATHat 均采用“无障碍读取 UI 节点树 → 序列化发送至 Gemini → 解析结构化坐标/动作并执行”的设计（RATHat 在面板侧提供「AI UI 适配功能」开关并采用低温度短输出参数），突破了传统自动化转账脚本维护成本高、易因厂商定制 UI 变动而失效的瓶颈。
* **脱离应用权限沙盒的 UID 2000 持久化**：RATHat 借助无障碍自动完成无线调试配对并拉起脱离原 APK 生命周期的原生 Go 服务与 FRP 隧道，实现应用卸载后至重启前的持续控屏与指令桥接。
* **行为对抗与代码复用特征**：Herodotus 在字符输入路径引入随机时间抖动以对抗节奏类风控，并通过原生层解密隐藏字符串，且动态调用了早期银行木马 Brokewell 的部分点击组件（残留 `BRKWL_JAVA` 与 `ACSINSTC_click_elem` 标识）；PromptSpy 与 Panda Workshop 均保留大量简体中文管理端或调试日志痕迹。
* **高阶战术归类**：主要涉及权限提升与持久化（Privilege Escalation / Persistence）、防御规避（Defense Evasion）及凭据窃取与远程控制（Credential Access / Command and Control）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity: PromptSpy Ushers in the Era of Android Threats Using GenAI (2026-02-19)](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai)
  * [安全内参：安卓手机间谍软件正利用生成式 AI 进入一个新阶段 (2026-02-20)](https://www.secrss.com/articles/87938)
  * [Cleafy Labs: From BlackCat to Panda Workshop — Inside the Evolving C2 Panel Behind RATHat (2026-09-28)](https://www.cleafy.com/cleafy-labs/from-blackcat-to-panda-workshop-inside-the-evolving-c2-panel-behind-rathat)
  * [ThreatFabric: New Android Malware Herodotus Mimics Human Behaviour to Evade Detection (2025-10-28)](https://www.threatfabric.com/blogs/new-android-malware-herodotus-mimics-human-behaviour-to-evade-detection)
  * [威胁猎人：2026 威胁研究归档《零恶意代码手机银行盗刷：屏幕共享与无线调试远控研究》(2026-11-30)](https://www.threathunter.cn/research/archive/2026)
