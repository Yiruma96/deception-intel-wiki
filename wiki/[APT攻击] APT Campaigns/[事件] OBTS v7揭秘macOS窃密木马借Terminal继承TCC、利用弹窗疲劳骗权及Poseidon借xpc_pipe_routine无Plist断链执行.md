# [事件] OBTS v7揭秘macOS窃密木马借Terminal继承TCC、利用弹窗疲劳骗权及Poseidon借xpc_pipe_routine无Plist断链执行

* **攻击类型**：macOS 权限绕过与端侧防御规避（高危 TCC 权限继承、弹窗疲劳授权诱导、无 Plist 断链执行与内存级脚本装载）
* **活跃时间与地区**：2024 年 10 月（Objective by the Sea v7 披露）· 全球（重点波及软件开发、金融、设计创意、教育、企业及媒体行业 macOS 终端）；演讲引述 AVTest 数据指出 macOS 恶意软件与 PUA 呈逐年上升趋势，未披露单一受害规模或涉案金额，提及 `Cosmical_setup.dmg`（AMOS 变体）初期在 VirusTotal 仅 4 个通用检出（无 macOS EDR 检出），`KandyKorn` 样本初始 VirusTotal 检出率为 0。
* **涉事软件与样本**：`AMOS` 窃密木马（样本 `Cosmical_setup.dmg`，内含伪装为 `.txt` 的脚本）、`KandyKorn` 入侵载荷（疑似 DPRK Bluenoroff 组织，伪装为区块链套利机器人 Python 应用，二阶段脚本 `testSpeed.py` 与 `FinderTools.py` 经 Google Drive 及 `.xyz` C2 域分发，结合隐藏加载器与反射二进制加载）、`Mythic C2` 框架及 macOS 代理 `Poseidon`（Golang）与 `Apfell`（JXA）；被滥用系统组件含 `Terminal`、`osascript`、`launchd`、`xpcproxy`、`/System/Library/Components/JavaScript.component/Contents/MacOS/JavaScript` 及 `/System/Library/ScriptingAdditions/StandardAdditions.osax/Contents/MacOS/StandardAdditions`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装载体投放与静态防线绕过

* **行为序列与强迫交互**：
  1. 在 `AMOS`（`Cosmical_setup.dmg`）案例中，攻击者通过磁盘镜像投递伪装为普通文本（`.txt`）的脚本载荷，引导用户在脱离常规双击安装路径的情况下手动执行，以规避 macOS 收紧右键放行策略后的 Gatekeeper 校验。
  2. 在 `KandyKorn` 案例中，攻击者在 Discord 公开区块链频道向研发人员投递伪装为套利工具的 Python 应用，并通过 Google Drive 等通用可信云盘及异常顶级域（`.xyz`、`.app`）分段拉取二阶段脚本与加载器，借助非传统二进制形态或签名/混淆手段绕过 YARA 与静态机器学习模型。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Cosmical_setup.dmg` 提示用户将镜像中看似 `.txt` 的脚本文件拖入 `Terminal` 运行，并在随后的 `osascript` 提示框中输入系统密码以赋予其访问权限。
> * `KandyKorn` 攻击者在 Discord 公开区块链频道向目标提供一款区块链套利机器人 Python 应用供其试用。

#### 阶段 2：TCC 权限继承与弹窗疲劳骗权

* **行为序列与强迫交互**：
  1. 载荷切入 `Terminal` 等已预先持有 TCC 隐私授权的宿主进程上下文后，派生子任务即可直接继承既有目录与系统访问权限，全程不产生新增 TCC 授权提示。
  2. 面对仍受限制的敏感资源或提权需求，攻击者利用用户急于使用工具的心理及高频弹窗引发的“弹窗疲劳（Prompt Fatigue）”，借 `osascript` 仿冒/提示流程诱使用户主动放行权限或键入密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：无 Plist XPC 断链提交与内存驻留执行

* **行为序列与强迫交互**：
  1. 高阶载荷（如 `Poseidon`）绕过常规磁盘 `.plist` 持久化落地流程，直接利用 XPC 接口向 `launchd` 提交执行任务，由系统守护进程代为拉起二阶段载荷，从而割裂攻击起点与后续载荷间的传统父子进程树归因链。
  2. 在后渗透阶段，`Poseidon` 与 `Apfell` 将 JXA 侦察脚本（如 `Health Inspector`）直接载入进程内存动态求值，或如 `KandyKorn` 采取反射二进制加载在内存直接映射执行，规避基于磁盘落地文件的监控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：载荷无关的行为规则关联与阻断

* **行为序列与强迫交互**：
  1. 尽管攻击者通过断链与内存加载隐藏进程来源，但其核心系统动作仍会产生不可回避的遥测异常（如 `xpcproxy` 反常调用 `launchd` 并紧随不可信二进制启动、短时连续加载 JXA 运行时库，或脚本进程外联云盘下载载荷）。
  2. 防御端依托 Endpoint Security 与自定义库加载事件进行时序关联，对命中跨阶段行为规则的进程直接执行文件隔离与整棵进程树查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **XPC 无 Plist 断链执行机制**：`Poseidon` 的 `XPC_SUBMIT` 能力通过未公开常规文档的 `xpc_pipe_routine` 函数及 `ROUTINE_SUBMIT` 例程直接经 XPC 通知 `launchd` 启动任意可执行文件。在行为遥测中，该调用链表现为 `launchd` 异常派生 `xpcproxy` 指向自身且进程 PID 与新起二阶段载荷一致，构成稳定的断链检测指纹。
* **内存 JXA 装载的系统库指纹**：`jsimport` 与 `jsimport_call` 机制在内存中通过 `Objc.unwrap` 转换脚本并由 `eval` 求值执行，分别强制触发 `JavaScript.component`（提供 Objective-C 桥接）与 `StandardAdditions.osax`（初始化脚本扩展运行时）先后加载至目标进程空间。
* **端侧载荷无关行为检测核心思路**：
  1. **执行链异常与内存加载规则**：在单进程树短时间窗口内关联 `xpcproxy` 异常自调用启动不可信二进制、JXA 双核心系统库依次加载，以及反射代码加载产生的内存执行特征。
  2. **脚本初始投递外联监控**：拦截 `Python` 等脚本解释器在启动窗口内向云托管服务（如 Google Drive）或高风险顶级域发起下载连接的跨阶段行为。
  3. **行为串联与自动化响应**：结合端侧实时进程树阻断与 SIEM 层行为规则序列化（如 UEBA 首次异常判定、文件信誉核验与大模型辅助多告警链路归并）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TripWires in the Dark - OBTS v7](https://objectivebythesea.org/v7/talks/OBTS_v7_cWilhoit.pdf)
